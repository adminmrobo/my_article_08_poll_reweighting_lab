"""제23대 총선 시나리오: 20·30대 투표율이 오르고 늘어난 표가 야당으로 가면 254개 선거구와 비례 46석이 어떻게 바뀌나.

입력은 모두 data/ 안에 있다. 출력: results/assembly_scenario.json, results/assembly_districts.csv
계산식 (선거구 i):  늘어난 표 A_i = 선거인수 E_i × (20대 비율 × Δ20 + 30대 비율 × Δ30)
                  야당 표 += λ·A_i,  여당 쪽 표 += (1−λ)·A_i      (λ = 늘어난 표 중 야당 몫)
"""
import collections, csv, json, math
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parent.parent; D = ROOT/"data"; R = ROOT/"results"
rd = lambda p: list(csv.DictReader(open(p, encoding="utf-8-sig")))
logit = lambda p: math.log(p/(1-p)); sig = lambda z: 1/(1+math.exp(-z))
OPP = {"국민의힘", "개혁신당"}; RUL = {"더불어민주당", "조국혁신당", "진보당", "새진보연합"}

# ── 1. 선거구별 2024 결과 ─────────────────────────────
C = collections.OrderedDict()
for r in rd(D/"assembly/nec2024_constituency_votes.csv"):
    c = C.setdefault((r["sido"], r["district"]), dict(E=int(r["electors"]), T=int(r["turnout_votes"]), v=[]))
    c["v"].append([r["party"], r["candidate"], int(r["votes"])])
keys = list(C); n = len(keys); assert n == 254
E = np.array([C[k]["E"] for k in keys], float); T = np.array([C[k]["T"] for k in keys], float)
opp = np.zeros(n); rul = np.zeros(n); third = np.zeros(n); lab = []
for i, k in enumerate(keys):
    v = sorted(C[k]["v"], key=lambda x: -x[2])
    o = next(x for x in v if x[0] in OPP)                                   # 야당 후보 중 득표 1위
    r = next((x for x in v if x[0] in RUL), None)                            # 여당 쪽 후보 중 득표 1위
    if r is None: r = next(x for x in v if x[0] not in OPP)                  # 세종갑(새로운미래)처럼 민주당 후보가 없던 곳
    t = next((x for x in v if x is not o and x is not r), ["", "", 0])
    opp[i], rul[i], third[i] = o[2], r[2], t[2]; lab.append((o[0], r[0], t[0]))
valid = np.array([sum(x[2] for x in C[k]["v"]) for k in keys], float)

# ── 2. 연령 비율: 공식(주민등록) / 가상 한국인 시군구·시도 / 전국 한 값 ─────────
A12 = ["%s_%s" % (s, a) for s in ("남", "여") for a in ("18-29", "30-39", "40-49", "50-59", "60-69", "70+")]
off = collections.defaultdict(lambda: np.zeros(6)); parts = collections.defaultdict(list)
for r in rd(D/"assembly/constituency_age_kosis2023.csv"):
    v = np.array([float(r[a]) for a in A12]).reshape(2, 6).sum(0); k = (r["sido"], r["district"])
    off[k] += v; parts[k].append((r["sigungu_code"], r["sigungu"], v.sum()))
S_off = np.array([off[k]/off[k].sum() for k in keys])                       # 254×6
P12 = ["%s_%s" % (s, a) for s in ("남", "여") for a in ("19-29", "30-39", "40-49", "50-59", "60-69", "70+")]
per = {r["persona_district"]: np.array([float(r[a]) for a in P12]).reshape(2, 6).sum(0) for r in rd(D/"persona/persona_sigungu_sex_age.csv")}
AB = {"서울특별시":"서울","부산광역시":"부산","대구광역시":"대구","인천광역시":"인천","광주광역시":"광주","대전광역시":"대전","울산광역시":"울산","세종특별자치시":"세종","경기도":"경기","강원특별자치도":"강원","충청북도":"충청북","충청남도":"충청남","전북특별자치도":"전북","전라남도":"전라남","경상북도":"경상북","경상남도":"경상남","제주특별자치도":"제주"}
CITY = {"41110":"수원시","41130":"성남시","41170":"안양시","41270":"안산시","41280":"고양시","41460":"용인시","43110":"청주시","44130":"천안시","45110":"전주시","52110":"전주시","47110":"포항시","48120":"창원시"}
def pdist(sido, code, name):
    a = AB[sido]
    if name == "부천시": return [f"{a}-부천시 {g}" for g in ("원미구", "소사구", "오정구")]
    if name == "군위군": return ["대구-군위군"]
    for c in (f"{a}-{name}", f"{a}-{CITY.get(code[:4]+'0','')} {name}"):
        if c in per: return [c]
    if a == "세종": return ["세종-세종시"]
    raise KeyError((sido, code, name))
S_sgg = np.zeros((n, 6)); S_sido = np.zeros((n, 6)); sido = collections.defaultdict(lambda: np.zeros(6))
for k, v in per.items(): sido[k.split("-")[0]] += v
for i, k in enumerate(keys):
    for code, name, w in parts[k]:
        v = sum(per[x] for x in pdist(k[0], code, name)); S_sgg[i] += w*v/v.sum()
    S_sgg[i] /= S_sgg[i].sum(); S_sido[i] = sido[AB[k[0]]]/sido[AB[k[0]]].sum()
nat = sum(per.values()); S_nat = np.tile(nat/nat.sum(), (n, 1))

# ── 3. 출발점 두 가지 ─────────────────────────────
POLL = json.loads((D/"assembly/polls_2026_12.json").read_text(encoding="utf-8"))
b24 = rul.sum()/(rul.sum()+opp.sum())
def swing(p): return logit((p["민주"]+p["조국"]+p["진보"])/(p["민주"]+p["조국"]+p["진보"]+p["국힘"]+p["개혁"])) - logit(b24)
sw = {k: swing(POLL["national_mean"][k]) for k in ("all", "CATI", "ARS")}
def shift(s, noise=0):
    two = rul+opp; p = 1/(1+np.exp(-(np.log(np.maximum(rul, 1)/np.maximum(opp, 1))+s+noise))); return two*p, two*(1-p)

# ── 4. 시나리오 계산 ─────────────────────────────
def run(S, d20, d30, lam, r0=None, o0=None):
    A = E*(S[:, 0]*d20+S[:, 1]*d30); r = (rul if r0 is None else r0)+(1-lam)*A; o = (opp if o0 is None else o0)+lam*A
    return r, o, A
def winner(r, o): return np.where((o > r) & (o > third), 1, np.where(r > third, 0, 2))   # 1 야당 후보, 0 여당 쪽 후보, 2 제3
def party_seats(w):
    c = collections.Counter()
    for i in range(n): c[lab[i][[1, 0, 2][w[i]]]] += 1
    return dict(c)
# 비례
PR24 = {"국민의힘": 10395264, "민주당": 7567459, "조국혁신당": 6874278, "개혁신당": 1025775, "자유통일당": 642433, "녹색정의당": 609313, "새로운미래": 483827}
PRV = round(10395264/0.3667)                                                   # 유효투표 총수(득표율 36.67%에서 역산)
EX = POLL["exit2024_pr_2030"]                                                 # 2024 출구조사 비례, 20·30대 남녀
def mixw(a): return sum(EX[g][a]*w for g, w in (("20남", .2478), ("20여", .2322), ("30남", .27), ("30여", .25)))
oR = mixw("개혁")/(mixw("개혁")+mixw("국미")); rJ = mixw("조국")/(mixw("조국")+mixw("민련"))
def pr_alloc(v, tot, thr, dist1=1, seats=46):
    s = {p: x/tot for p, x in v.items() if x/tot >= thr}; q = sum(s.values()); s = {p: x/q for p, x in s.items()}
    link = {p: max(0, round((300*x-(dist1 if p == "개혁신당" else 0))/2)) for p, x in s.items()}   # 준연동(위성정당 가정: 두 큰 정당의 비례 정당은 지역구 0)
    L = sum(link.values()); raw = {p: seats*x/L for p, x in link.items()} if L >= seats else {p: link[p]+(seats-L)*s[p] for p in s}
    out = {p: int(x) for p, x in raw.items()}
    for p in sorted(raw, key=lambda p: -(raw[p]-out[p]))[:seats-sum(out.values())]: out[p] += 1
    return out
def pr(Atot, lam, s=0.0, thr=0.0):
    v = dict(PR24); d = v["민주당"]+v["조국혁신당"]; c = v["국민의힘"]+v["개혁신당"]
    if s:
        p = sig(math.log(d/c)+s); two = d+c
        for a in ("민주당", "조국혁신당"): v[a] *= two*p/d
        for a in ("국민의힘", "개혁신당"): v[a] *= two*(1-p)/c
    v["개혁신당"] += Atot*lam*oR; v["국민의힘"] += Atot*lam*(1-oR); v["조국혁신당"] += Atot*(1-lam)*rJ; v["민주당"] += Atot*(1-lam)*(1-rJ)
    tot = PRV+Atot
    return pr_alloc(v, tot, thr), {p: round(100*x/tot, 2) for p, x in v.items()}
assert pr(0, 1, thr=.03)[0] == {"국민의힘": 18, "민주당": 14, "조국혁신당": 12, "개혁신당": 2}, pr(0, 1, thr=.03)

DELTA = {"없음": (0, 0), "2020년 총선 수준": (.063, .020), "+10%p": (.10, .10), "2025년 대선 수준": (.221, .199)}
LAM = {"전부 야당": 1.0, "여론조사 비율": POLL["lambda_poll"]}
STARTS = {"2024년 득표": 0.0, "2026년 12월 여론": sw["all"], "12월 여론·전화면접만": sw["CATI"], "12월 여론·ARS만": sw["ARS"]}
SIG = .227; rng = np.random.default_rng(20261230); Z = rng.normal(0, SIG, (4000, n))
def scen(s, d, lam, S=S_off, mc=True):
    r0, o0 = shift(s); r, o, A = run(S, *d, lam, r0, o0); w = winner(r, o); ps = party_seats(w); p, sh = pr(A.sum(), lam, s)
    out = dict(added=int(A.sum()), turnout=round(100*(T.sum()+A.sum())/E.sum(), 1), district=ps, pr=p, pr_share=sh, flips=int((w != winner(rul, opp)).sum()))
    tot = collections.Counter(ps); tot["민주당"] = tot.pop("더불어민주당", 0)
    for a, b in p.items(): tot[a] += b
    out["total"] = dict(tot)
    if mc:
        X = []
        for z in Z:
            rr, oo = shift(s, z); rr, oo, _ = run(S, *d, lam, rr, oo); ww = winner(rr, oo)
            X.append(((ww == 1).sum(), (ww == 0).sum()))
        X = np.array(X); out["opp_p10_50_90"] = [int(x) for x in np.percentile(X[:, 0], (10, 50, 90))]; out["rul_p10_50_90"] = [int(x) for x in np.percentile(X[:, 1], (10, 50, 90))]
    return out, w
RES = {}; WIN = {}
for a, s in STARTS.items():
    for b, d in DELTA.items():
        for c, l in LAM.items():
            if b == "없음" and c != "전부 야당": continue
            RES[f"{a}|{b}|{c}"], WIN[(a, b, c)] = scen(s, d, l, mc=a in ("2024년 득표", "2026년 12월 여론"))
# 같은 시나리오를 가상 한국인(시군구) 연령 구성으로 계산
PER = {f"{a}|{b}|{c}": scen(s, d, l, S=S_sgg, mc=False)[0] for a, s in STARTS.items() for b, d in DELTA.items() for c, l in LAM.items() if not (b == "없음" and c != "전부 야당")}
# 투표율 상승 폭 곡선(20·30대 같은 폭)
CUR = {}
for a in ("2024년 득표", "2026년 12월 여론"):
    for c, l in LAM.items():
        r0, o0 = shift(STARTS[a]); L = []
        for x in range(0, 31):
            r, o, A = run(S_off, x/100, x/100, l, r0, o0); w = winner(r, o); p = pr(A.sum(), l, STARTS[a])[0]; ps = party_seats(w)
            L.append([x, int((w == 1).sum()), int((w == 0).sum()), ps.get("더불어민주당", 0), ps.get("국민의힘", 0), p.get("민주당", 0), p.get("국민의힘", 0), p.get("조국혁신당", 0), p.get("개혁신당", 0)])
        CUR[f"{a}|{c}"] = L

# ── 5. 가상 한국인이 주는 이점: 선거구 20·30대 비율을 얼마나 맞히나 ─────────
y = S_off[:, :2].sum(1); ben = {}
for nm, S in (("전국 한 값", S_nat), ("가상 한국인 시도(17)", S_sido), ("가상 한국인 시군구(252)", S_sgg)):
    e = S[:, :2].sum(1)-y; dist = {}
    for c, l in LAM.items():
        for b in ("+10%p", "2025년 대선 수준"):
            w1 = WIN[("2024년 득표", b, c)]; r, o, A1 = run(S, *DELTA[b], l); w2 = winner(r, o); _, _, A0 = run(S_off, *DELTA[b], l)
            dist[f"{b}|{c}"] = dict(mismatch=int((w1 != w2).sum()), added_vote_mae=int(np.abs(A1-A0).mean()))
    ben[nm] = dict(mae_pp=round(100*np.abs(e).mean(), 2), max_pp=round(100*np.abs(e).max(), 1), rmse_pp=round(100*math.sqrt((e**2).mean()), 2),
                   corr=None if S is S_nat else round(float(np.corrcoef(S[:, :2].sum(1), y)[0, 1]), 3), effect=dist)
split = np.array([len({kk for kk in keys if kk[0] == k[0] and {p[0] for p in parts[kk]} & {p[0] for p in parts[k]}}) > 1 for k in keys])
e = np.abs(S_sgg[:, :2].sum(1)-y); ben["가상 한국인 시군구(252)"]["mae_whole_pp"] = round(100*e[~split].mean(), 2); ben["가상 한국인 시군구(252)"]["mae_split_pp"] = round(100*e[split].mean(), 2); ben["n_split"] = int(split.sum())
ben["official_range_pp"] = [round(100*y.min(), 1), round(100*y.max(), 1)]; ben["official_mean_pp"] = round(100*y.mean(), 1)

# ── 6. 2028년 4월 인구로 옮기기 ─────────────────────
# 주민등록 인구는 2023년 12월 31일 기준이라 선거일까지 4.28년이 흐른다. 2019년 말 → 2023년 말(4년)에 각 나이대가
# 얼마나 남았는지(사망·이동 포함, 전국 비율)를 구해 선거구마다 똑같이 적용한다.
G5 = list(range(10, 105, 5)); P23 = {int(k): v for k, v in POLL["kosis2023_age5"].items()}; P19 = {int(k): v for k, v in POLL["kosis2019_age5"].items()}
keep = {g: P23[g]/(.8*P19[g-5]+.2*P19[g]) for g in range(15, 105, 5)}; yr = 4.28
def to2028(v):                                             # v: {5세 구간: 인구}
    w = yr/5; return {g: keep[g]**(yr/4)*(w*v[g-5]+(1-w)*v[g]) for g in range(15, 105, 5)}
def grp(v): return np.array([.4*v[15]+v[20]+v[25], v[30]+v[35], sum(v[g] for g in range(40, 105, 5))])
A5 = {(r["sido"], r["district"]): {g: float(r[f"{g}-{g+4}" if g < 100 else "100+"]) for g in G5} for r in rd(D/"assembly/constituency_age5_2023.csv")}
g23 = np.array([grp(A5[k]) for k in keys]); g28 = np.array([grp(to2028(A5[k])) for k in keys])
S28 = np.zeros((n, 6)); S28[:, 0] = g28[:, 0]/g23.sum(1); S28[:, 1] = g28[:, 1]/g23.sum(1)      # 분모를 2023년 성인으로 두어 E와 바로 곱한다
P28 = {f"{a}|{b}|{c}": scen(s, d, l, S=S28, mc=False)[0] for a, s in STARTS.items() for b, d in DELTA.items() for c, l in LAM.items() if not (b == "없음" and c != "전부 야당")}
dem = dict(base="2023-12-31", share2030_2023=round(100*float(g23[:, :2].sum()/g23.sum()), 1), share2030_2028=round(100*float(g28[:, :2].sum()/g28.sum()), 1), adults_change_pct=round(100*float(g28.sum()/g23.sum()-1), 1),
           added_change_pct={k: round(100*(P28[k]["added"]/RES[k]["added"]-1), 1) for k in RES if RES[k]["added"] and k.startswith("2024") and "전부" in k})

def major(S, l=1.0):
    for x in range(0, 31):
        if party_seats(winner(*run(S, x/100, x/100, l)[:2])).get("국민의힘", 0) >= 128: return x
dem["majority_rise"] = dict(pop2023=major(S_off), pop2028=major(S28))
# ── 6-2. 20대 남녀 가운데 누가 더 나오느냐 ─────────────────
sx = collections.defaultdict(lambda: np.zeros(3))
for r in rd(D/"assembly/constituency_age_kosis2023.csv"): sx[(r["sido"], r["district"])] += np.array([float(r["남_18-29"]), float(r["여_18-29"]), sum(float(r[a]) for a in A12)])
SX = np.array([sx[k][:2]/sx[k][2] for k in keys]); YS = POLL["young_sex"]; lm, lf = (YS[k][1]/sum(YS[k]) for k in ("20남", "20여")); GEN = {}
for a in ("2024년 득표", "2026년 12월 여론"):
    r0, o0 = shift(STARTS[a])
    for up in (.10, .20):
        for nm, m, w_ in (("20대 남성만", up, 0), ("20대 여성만", 0, up), ("남녀 똑같이", up, up)):
            Am, Af = E*SX[:, 0]*m, E*SX[:, 1]*w_; w = winner(r0+(1-lm)*Am+(1-lf)*Af, o0+lm*Am+lf*Af); ps = party_seats(w)
            GEN[f"{a}|{int(up*100)}|{nm}"] = dict(added=int((Am+Af).sum()), net_opp=int(((2*lm-1)*Am+(2*lf-1)*Af).sum()), dem=ps.get("더불어민주당", 0), ppp=ps.get("국민의힘", 0))

# ── 7. 선거구 표 ─────────────────────────────
rows = []; JD = []
for i, k in enumerate(keys):
    s30 = S_off[i, :2].sum(); m = rul[i]-opp[i]; need = lambda l: (100*m/(E[i]*s30*(2*l-1)) if l > .5 else None)
    b = shift(sw["all"]); mb = b[0][i]-b[1][i]
    f = [int(WIN[("2024년 득표", d, c)][i]) for d in list(DELTA)[1:] for c in LAM]; f2 = [int(WIN[("2026년 12월 여론", "없음", "전부 야당")][i])]+[int(WIN[("2026년 12월 여론", d, c)][i]) for d in list(DELTA)[1:] for c in LAM]
    rows.append([*k, lab[i][1], int(rul[i]), lab[i][0], int(opp[i]), lab[i][2], int(third[i]), int(E[i]), round(100*T[i]/E[i], 1), round(100*S_off[i, 0], 1), round(100*S_off[i, 1], 1), round(100*S_sgg[i, :2].sum(), 1),
                 round(need(1.0), 1), round(need(LAM["여론조사 비율"]), 1), round(100*mb/(E[i]*s30), 1)]+f+f2)
    JD.append([k[0], k[1], lab[i][1], int(rul[i]), lab[i][0], int(opp[i]), lab[i][2], int(third[i]), int(E[i]), round(float(S_off[i, 0]), 6), round(float(S_off[i, 1]), 6), int(T[i]), round(float(S_sgg[i, 0]), 6), round(float(S_sgg[i, 1]), 6), round(float(S28[i, 0]), 6), round(float(S28[i, 1]), 6)])
with open(R/"assembly_districts.csv", "w", newline="", encoding="utf-8-sig") as fo:
    w = csv.writer(fo); h = [f"{d}·{c}" for d in list(DELTA)[1:] for c in LAM]
    w.writerow(["시도","선거구","여당 쪽 후보 정당","여당 쪽 득표","야당 후보 정당","야당 득표","제3 정당","제3 득표","선거인수","2024 투표율","18-29세 비율(공식)","30대 비율(공식)","20·30대 비율(가상 한국인)","2024 기준 뒤집히는 상승 폭 %p(전부 야당)","같음(여론조사 비율)","12월 여론 기준 뒤집히는 상승 폭 %p(전부 야당)"]+["2024 출발 "+x for x in h]+["12월 여론 출발 상승 없음"]+["12월 여론 출발 "+x for x in h]); w.writerows(rows)
out = dict(version="assembly v1 (2026-12-30)", kind="조건부 시나리오 계산. 여론조사도 당선 예측도 아님", lambda_=LAM, delta=DELTA, swing_logit={k: round(v, 10) for k, v in sw.items()}, two_bloc_2024=round(100*b24, 2),
           sigma_district=SIG, pr_split=dict(opp_reform=round(oR, 3), ruling_jk=round(rJ, 3)), pr2024=PR24, pr_valid=PRV, polls=POLL, results=RES, results_persona=PER, results_pop2028=P28, gender20=dict(opp_share_m=round(lm, 3), opp_share_f=round(lf, 3), rows=GEN), curve=CUR, persona_benefit=ben, demography=dem, districts=JD,
           pr_with_threshold={k: pr(RES[k]["added"], LAM[k.split("|")[2]], STARTS[k.split("|")[0]], .03)[0] for k in RES})
R.joinpath("assembly_scenario.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
for k, v in RES.items(): print(k, v["turnout"], v["added"], v["district"], v["pr"], "뒤집힘", v["flips"], v.get("opp_p10_50_90"), v.get("rul_p10_50_90"))
print(json.dumps(ben, ensure_ascii=False, indent=1)); print(dem, GEN, sw, round(b24, 4), oR, rJ)
