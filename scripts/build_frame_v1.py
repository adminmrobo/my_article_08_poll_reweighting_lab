"""사후층화 표 v1: 가상 한국인 원자료 100만 행 집계 + 선관위 2025 대선 시도별 개표 원본 + 선관위 연령대별 투표율.

v0과 달라진 곳
  1) 표 6개를 이어 붙인 근사 → 원자료에서 바로 센 연령6×성2×시도17×학력4 인원
  2) 기사에서 옮긴 시도별 득표·투표율 → 공공데이터포털 투표구별 개표 원본을 합산한 값 (17개 시도 전부)
  3) 모든 나이에 같은 투표율 → 선관위 표본조사 연령대별·성별 투표율
사용: python scripts/build_frame_v1.py      (필요 자료가 모두 data/ 안에 있음)
"""
import csv, json
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parent.parent; D = ROOT/"data"
AGE = ["19-29","30-39","40-49","50-59","60-69","70+"]; SEX = ["남자","여자"]; EDU = ["중졸 이하","고졸","전문대졸","대졸 이상"]
AB = {"서울특별시":"서울","부산광역시":"부산","대구광역시":"대구","인천광역시":"인천","광주광역시":"광주","대전광역시":"대전","울산광역시":"울산","세종특별자치시":"세종","경기도":"경기","강원특별자치도":"강원","충청북도":"충청북","충청남도":"충청남","전북특별자치도":"전북","전라남도":"전라남","경상북도":"경상북","경상남도":"경상남","제주특별자치도":"제주"}
rd = lambda p: list(csv.DictReader(open(p, encoding="utf-8-sig")))
nec = {AB[r["sido"]]: {k: int(v) for k, v in r.items() if k != "sido"} for r in rd(D/"nec_pres2025_sido.csv")}
old = json.loads((D/"frame_v0_checks.json").read_text(encoding="utf-8"))
v0 = rd(D/"frame_v0_age_sex_prov_edu.csv"); PROV = list(dict.fromkeys(r["province"] for r in v0))
F = np.zeros((6, 2, 17, 4)); F0 = F.copy()
ix = lambda r: (AGE.index(r["age_grp"]), SEX.index(r["sex"]), PROV.index(r["province"]), EDU.index(r["edu4"]))
for r in rd(D/"persona/persona_sido_sex_age_edu.csv"): F[ix(r)] = float(r["n"])
for r in v0: F0[ix(r)] = float(r["share"])
assert F.sum() == 1_000_000; F /= F.sum(); F3 = F.sum(3)
# 연령대별 투표율: 5세 구간은 주민등록 인구로 가중 (2023년)
K = json.loads((D/"assembly/polls_2026_12.json").read_text(encoding="utf-8"))["kosis2023_age5"]
wm = lambda L: sum(t*K[k] for t, k in L)/sum(K[k] for _, k in L)
tA = np.array([wm([(75.1, "20"), (74.0, "25")]), wm([(74.9, "30"), (75.1, "35")]), 76.4, 81.8, 87.3,
               (87.8*(K["70"]+K["75"])+65.8*sum(K[str(a)] for a in (80, 85, 90, 95, 100)))/sum(K[str(a)] for a in range(70, 105, 5))])/100
tS = np.array([.786, .803]); V = ["이재명","김문수","이준석","기타","기권"]
TA = np.zeros((17, 5))
for p, n in enumerate(PROV):
    z = nec[n]; c = np.array([z["lee_jm"], z["kim_ms"], z["lee_js"], z["kwon_yg"]+z["song_jh"]], float); t = z["turnout_votes"]/z["electors"]; w = F3[:, :, p].sum()
    TA[p, :4] = w*t*c/c.sum(); TA[p, 4] = w*(1-t)
nat_t = TA[:, :4].sum(); tot = TA[:, :4].sum(0)/nat_t
# 연령×성 투표율: 두 공식 값에 맞춘 뒤 전국 투표율로 맞춤
AS = F3.sum(2); tas = np.tile(tA[:, None], (1, 2))
for _ in range(200):
    tas *= (tA*AS.sum(1)/(tas*AS).sum(1))[:, None]; tas *= (tS*AS.sum(0)/(tas*AS).sum(0))[None]
tas *= nat_t/(tas*AS).sum()
ex = {(r["age_grp"], r["sex"]): r for r in csv.DictReader(open(D/"kep_exitpoll_2025_age_sex.csv", encoding="utf-8"))}
XA = ["20대","30대","40대","50대","60대","70대 이상"]; X = np.zeros((6, 2, 4))
for a in range(6):
    for s, sx in enumerate(("남", "여")):
        r = ex[(XA[a], sx)]; e = np.array([float(r["lee_jm"]), float(r["kim_ms"]), float(r["lee_js"])])/100; X[a, s] = [*e, max(0, 1-e.sum())]
imp = lambda t: (X*(AS*t)[:, :, None]).sum((0, 1))/(AS*t).sum()
gap_u, gap_a = 100*(imp(np.ones((6, 2)))-tot), 100*(imp(tas)-tot)
TB = np.zeros((6, 2, 5)); TB[:, :, :4] = X/X.sum(2, keepdims=True)*(AS*tas)[:, :, None]; TB[:, :, 4] = AS*(1-tas)
for _ in range(300):
    TB[:, :, :4] *= (TA[:, :4].sum(0)/TB[:, :, :4].sum((0, 1)))[None, None]; TB[:, :, :4] *= ((AS*tas)/TB[:, :, :4].sum(2))[:, :, None]
G = np.repeat(F3[:, :, :, None], 5, 3)/5
for _ in range(1500):
    G *= (F3/G.sum(3))[..., None]; G *= (TA/G.sum((0, 1)))[None, None]; G *= (TB/G.sum(2))[:, :, None, :]
def w(name, head, rows):
    with open(D/name, "w", newline="", encoding="utf-8-sig") as f: c = csv.writer(f); c.writerow(head); c.writerows(rows)
w("frame_v1_age_sex_prov_edu.csv", ["age_grp","sex","province","edu4","share"], [[AGE[a], SEX[s], PROV[p], EDU[e], f"{F[a,s,p,e]:.8f}"] for a in range(6) for s in range(2) for p in range(17) for e in range(4)])
w("frame_v1_with_pastvote.csv", ["age_grp","sex","province","pastvote","share"], [[AGE[a], SEX[s], PROV[p], V[v], f"{G[a,s,p,v]:.8f}"] for a in range(6) for s in range(2) for p in range(17) for v in range(5)])
vt = G[..., :4].sum(); cells = []
for a in range(6):
    for s in range(2):
        g = G[a, s]; q = g[:, :4].sum(); r = ex[(XA[a], ("남", "여")[s])]
        cells.append(dict(age=AGE[a], sex=SEX[s], turnout=round(100*tas[a, s], 1), **{f"frame_{k}": round(100*g[:, i].sum()/q, 1) for i, k in enumerate(("lee_jm", "kim_ms", "lee_js"))}, **{f"exit_{k}": float(r[k]) for k in ("lee_jm", "kim_ms", "lee_js")}))
rows = []
for n in PROV:
    z = nec[n]; c = z["lee_jm"]+z["kim_ms"]+z["lee_js"]+z["kwon_yg"]+z["song_jh"]; rows.append(dict(prov=n, lee_jm=round(100*z["lee_jm"]/c, 2), kim_ms=round(100*z["kim_ms"]/c, 2), lee_js=round(100*z["lee_js"]/c, 2), turnout=round(100*z["turnout_votes"]/z["electors"], 2)))
old_src = {}; ns = {}; exec(compile((ROOT/"scripts/region_2025.py").read_text(encoding="utf-8"), "r", "exec"), ns)
o = {r["prov"]: r for r in ns["table"]()}
dv = [(n["prov"], k, round(o[n["prov"]][k]-n[k], 2)) for n in rows for k in ("lee_jm", "kim_ms", "lee_js", "turnout")]
i3 = np.abs(F-F0)
checks = dict(version="v1", built="2026-12-30", persona_rows=1000000, cells=816, cells_empty=int((F == 0).sum()), cells_under_30=int((F*1e6 < 29.5).sum()),
  v0_ipf_vs_raw=dict(total_variation_pct=round(50*i3.sum(), 2), max_cell_persons=int(round(1e6*i3.max())), median_rel_err_pct=round(100*float(np.median(i3[F > 3e-5]/F[F > 3e-5])), 1)),
  gap_uniform_turnout={V[i]: round(float(gap_u[i]), 2) for i in range(3)}, gap_age_turnout={V[i]: round(float(gap_a[i]), 2) for i in range(3)},
  v0_region_err=dict(max=max(dv, key=lambda x: abs(x[2])), mean_abs={k: round(float(np.mean([abs(x[2]) for x in dv if x[1] == k])), 2) for k in ("lee_jm", "kim_ms", "lee_js", "turnout")}),
  national_shares_reproduced={V[i]: round(100*float(G[..., i].sum()/vt), 2) for i in range(4)}, national_official={V[i]: round(100*sum((z["lee_jm"], z["kim_ms"], z["lee_js"], z["kwon_yg"]+z["song_jh"])[i] for z in nec.values())/sum(z["lee_jm"]+z["kim_ms"]+z["lee_js"]+z["kwon_yg"]+z["song_jh"] for z in nec.values()), 2) for i in range(4)},
  turnout_frame=round(100*float(vt), 2), fit_abs_err=dict(시도=float(np.abs(G.sum((0, 1))-TA).max()), 연령성별=float(np.abs(G.sum(2)-TB).max()), 인구=float(np.abs(G.sum(3)-F3).max())),
  age_sex=cells, region=rows, v0_region_diff=dv,
  assumptions=["연령·성별 득표는 출구조사(표본 추정치)를 시도 개표 합계에 맞도록 조정한 값입니다.", "연령대별 투표율은 선관위 표본조사(전체 선거인의 약 10%) 값이고, 나이와 성별을 함께 나눈 값은 두 표에 맞춰 계산했습니다.", "시도마다 나이별 투표율 차이가 같다고 보았습니다. 시도별 전체 투표율은 개표 원본과 같습니다.", "가상 한국인 자료는 19세부터라 18세 유권자가 빠져 있습니다.", "학력은 지난 투표와 연결하지 않았습니다. 학력별 득표 자료가 들어오면 이어 붙일 수 있습니다."])
(D/"frame_v1_checks.json").write_text(json.dumps(checks, ensure_ascii=False, indent=1), encoding="utf-8")
print({k: v for k, v in checks.items() if k not in ("age_sex", "region", "v0_region_diff", "assumptions")}); print(tA.round(4), tas.round(3))
