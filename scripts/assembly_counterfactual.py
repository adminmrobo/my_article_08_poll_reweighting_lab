"""총선 시나리오의 타당성 점검: (1) 과거 선거로 시험, (2) 반사실 비교(경로를 하나씩 켜고 끄기).
사용: python scripts/assembly_counterfactual.py  →  results/assembly_counterfactual.json, data/assembly/backtest_groups.csv

과거 시험: 시군구와 선거구가 겹치는 곳끼리 묶은 지역마다, 앞 선거 득표에 '늘거나 준 20·30대 표'를 얹고
전국 평균이 뒤 선거와 같아지도록 한 번에 옮긴(로짓) 뒤 지역별 오차를 잰다. 전국 평균은 뒤 선거에서 가져오므로
시험하는 것은 '지역별 차이'를 맞히는 힘이다. 연령 구성은 세 선거 모두 2023년 말 인구를 쓴다.
"""
import collections, csv, json, re
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parent.parent; D = ROOT/"data"
rd = lambda p: list(csv.DictReader(open(p, encoding="utf-8-sig")))
SD = {"강원도": "강원특별자치도", "전라북도": "전북특별자치도"}; nz = lambda s: re.sub(r"\s", "", s)
# ── 1. 지역 묶기 ─────────────────────────────
par = {}
def find(x):
    par.setdefault(x, x)
    while par[x] != x: x = par[x]
    return x
def union(a, b): par[find(a)] = find(b)
def sgg(s, g):
    s, g = SD.get(s, s), nz(g)
    if g == "군위군": s = "대구광역시"
    if s == "전남광주통합특별시": s = "광주광역시" if g in ("동구", "서구", "남구", "북구", "광산구") else "전라남도"
    if s == "인천광역시": g = {"제물포구": "중구", "영종구": "중구", "검단구": "서구"}.get(g, g)
    if g[:3] in ("화성시", "부천시"): g = g[:3]
    return ("시군구", s, g)
def dist(s, d):
    return ("선거구", SD.get(s, s), nz(d))
for r in rd(D/"raw/compiled/dong_to_district2024.csv"):
    k = sgg(r["sido"], r["sigungu"]); union(k, dist(k[1], r["district_2024"]))
R_ = {"더불어민주당", "조국혁신당", "진보당", "새진보연합", "정의당", "녹색정의당", "민중당", "민주노동당", "새로운미래"}; O_ = {"국민의힘", "개혁신당", "미래통합당"}
bloc = lambda p: "여" if p in R_ else "야" if p in O_ else "기타"
V = collections.defaultdict(lambda: collections.defaultdict(collections.Counter))
def total(y, rows, key):
    seen = set()
    for r in rows:
        k = key(r); c = find(k[0]); V[c][y][bloc(r["party"])] += int(r["votes"])
        if k not in seen: seen.add(k); V[c][y]["선거인"] += int(r["electors"]); V[c][y]["투표"] += int(r["turnout_votes"])
total(2020, rd(D/"raw/compiled/nec2020_sigungu_votes.csv"), lambda r: (sgg(r["sido"], r["sigungu"]), r["district"]))
total(2024, rd(D/"assembly/nec2024_constituency_votes.csv"), lambda r: (dist(r["sido"], r["district"]), ""))
for r in rd(D/"raw/nec/nec_presidential_20250603.csv"):
    c = V[find(sgg(r["시도명"], r["구시군명"]))][2025]; k = r["후보자"].strip(); v = int((r["득표수"] or "0").replace(",", ""))
    if k in ("선거인수", "투표수"): c[k[:-1]] += v
    elif k not in ("무효", "기권자수"): c[bloc(k.split()[0])] += v
AG = ["18-29", "30-39", "40-49", "50-59", "60-69", "70+"]; age = collections.defaultdict(lambda: np.zeros(6))
for r in rd(D/"assembly/constituency_age_kosis2023.csv"): age[find(dist(r["sido"], r["district"]))] += [float(r["남_"+a])+float(r["여_"+a]) for a in AG]
C = sorted(V, key=str); assert all(len(V[c]) == 3 and c in age for c in C), "묶음이 맞지 않음"
g = lambda y, k: np.array([V[c][y][k] for c in C], float); S = np.array([age[c]/age[c].sum() for c in C]); W = g(2024, "선거인"); young = S[:, 0]+S[:, 1]
members = collections.defaultdict(list)
for x in par: members[find(x)].append(x)
with open(D/"assembly/backtest_groups.csv", "w", newline="", encoding="utf-8-sig") as f:
    o = csv.writer(f); o.writerow(["시도", "묶인 시군구", "20대 이하 비율", "30대 비율"]+[f"{y} {k}" for y in (2020, 2024, 2025) for k in ("선거인", "투표", "여", "야", "기타")])
    for i, c in enumerate(C): o.writerow([c[1], "·".join(sorted(m[2] for m in members[c] if m[0] == "시군구")), round(S[i, 0], 4), round(S[i, 1], 4)]+[V[c][y][k] for y in (2020, 2024, 2025) for k in ("선거인", "투표", "여", "야", "기타")])
nat = {y: dict(turnout=round(100*g(y, "투표").sum()/g(y, "선거인").sum(), 2), opp=round(100*g(y, "야").sum()/(g(y, "야").sum()+g(y, "여").sum()), 2)) for y in (2020, 2024, 2025)}
# ── 2. 과거 선거로 시험 ─────────────────────────────
J = json.loads((ROOT/"results/assembly_scenario.json").read_text(encoding="utf-8")); lam = J["lambda_"]["여론조사 비율"]
TV = {(r["항목"], r["구분"]): float(r["값"]) for r in rd(D/"assembly/turnout_young.csv")}
sig = lambda z: 1/(1+np.exp(-z))
def errs(o, r, y, w):
    z = np.log(o/r); lo, hi = -5., 5.
    for _ in range(60):
        m = (lo+hi)/2; lo, hi = (m, hi) if np.average(sig(z+m), weights=w) < np.average(y, weights=w) else (lo, m)
    return y-sig(z+m)
rmse = lambda e, w: 100*np.sqrt(np.average(e**2, weights=w))
def wls(x, y, w):
    X = np.column_stack([np.ones(len(y)), x]); A = np.linalg.inv((X*w[:, None]).T@X); b = A@((X*w[:, None]).T@y); e = y-X@b
    M = X*(w*e)[:, None]; return float(b[1]), float(np.sqrt((A@(M.T@M)@A)[1, 1]))
rng = np.random.default_rng(20261230); BT = {}
for a, b in ((2020, 2024), (2024, 2025)):
    d = [(TV[(str(b), k)]-TV[(str(a), k)])/100 for k in ("20대", "30대")]
    ok = (g(a, "야") > 0) & (g(b, "야") > 0) & (g(a, "기타")/g(a, "투표") < .15) & (g(b, "기타")/g(b, "투표") < .15)
    o, r, w = g(a, "야")[ok], g(a, "여")[ok], W[ok]; y = (g(b, "야")/(g(b, "야")+g(b, "여")))[ok]; add = g(a, "선거인")[ok]*(S[ok, 0]*d[0]+S[ok, 1]*d[1])
    e0 = errs(o, r, y, w); el = {l: errs(o+l*add, r+(1-l)*add, y, w) for l in (.5, .55, .6, lam, .7, .8, .9, 1.)}
    n = ok.sum(); bs = []
    for _ in range(4000):
        i = rng.integers(0, n, n); bs.append(rmse(el[lam][i], w[i])-rmse(e0[i], w[i]))
    sl = wls(young[ok], e0, w)
    BT[f"{a}→{b}"] = dict(n=int(n), delta=[round(100*x, 1) for x in d], uniform=round(rmse(e0, w), 2), with_youth={f"{l:.2f}": round(rmse(e, w), 2) for l, e in el.items()}, diff=round(rmse(el[lam], w)-rmse(e0, w), 2), diff_ci95=[round(float(x), 2) for x in np.percentile(bs, (2.5, 97.5))], young_slope=[round(x, 3) for x in sl])
# ── 3. 반사실 비교: 경로를 하나씩 켜고 끄기 ─────────────────
src = (ROOT/"scripts/assembly_scenario.py").read_text(encoding="utf-8").split("RES = {}; WIN = {}")[0]; G = {"__file__": str(ROOT/"scripts/assembly_scenario.py")}; exec(compile(src, "assembly_scenario", "exec"), G)
E_, S_, T3 = G["E"], G["S_off"], G["third"]
T24 = (TV[("2024", "20대")]/100, TV[("2024", "30대")]/100); BACK = (.03, .30)      # 40·50대 +3%p, 그 가운데 야당 30% (가정)
def seats(s, d=(0, 0), l=lam, conv=0., back=0.):
    A = E_*(S_[:, 0]*d[0]+S_[:, 1]*d[1]); M = E_*(S_[:, 0]*T24[0]+S_[:, 1]*T24[1])*conv; B = E_*(S_[:, 2]+S_[:, 3])*back
    x = []
    for z in G["Z"]:
        r, o = G["shift"](s, z); m = np.minimum(M, r); x.append((G["winner"](r-m+(1-l)*A+(1-BACK[1])*B, o+m+l*A+BACK[1]*B) == 1).sum())
    return dict(mean=round(float(np.mean(x)), 1), p10=int(np.percentile(x, 10)), p90=int(np.percentile(x, 90)))
shock = {}
for nm, a, b in (("2017", "2012", "2017"), ("2025", "2022", "2025")):
    t = TV[(b, "전체")]-TV[(a, "전체")]; shock[nm] = [round(TV[(b, k)]-TV[(a, k)]-t, 1) for k in ("20대", "30대")]
s17, s25 = (tuple(x/100 for x in shock[k]) for k in ("2017", "2025"))
CF = {}
for nm, s in (("2024년 득표", 0.), ("2026년 12월 여론", G["sw"]["all"])):
    CF[nm] = {"base": seats(s), "shock2025": seats(s, s25), "shock2017": seats(s, s17), "shock2017_all": seats(s, s17, 1.), "shock2017_back": seats(s, s17, back=BACK[0]), "conv5": seats(s, conv=.05), "conv2": seats(s, conv=.02), "shock2017_conv5": seats(s, s17, conv=.05)}
out = dict(version="2026-12-30", groups=len(C), national=nat, lam=lam, backtest=BT, shock_pp=shock, back=BACK, counterfactual=CF)
(ROOT/"results/assembly_counterfactual.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(out, ensure_ascii=False, indent=1))
