"""총선 시나리오 2(40·50대 자영업자의 이탈)와 3(전북·전남의 지지도·투표율 부진).
사용: python scripts/assembly_scenarios23.py  →  results/assembly_scenarios23.json

시나리오 2: 선거구 i 의 40·50대 자영업 투표자 M_i = E_i × (40대 비율 × 40대 투표율 × 40대 자영업 비율 + 50대도 같은 식)
            그중 c 가 여당 쪽 후보를 떠나고, 떠난 사람의 g 는 야당 후보를 찍고 나머지는 투표하지 않는다.
시나리오 3: 고른 지역의 선거구마다 민주당 투표자가 유권자의 t 만큼 투표하지 않고,
            남은 민주당 투표자의 x 가 '국민의힘이 아닌 다른 후보'(2024년 제3 후보)로 옮긴다.
비례: 떠난 표를 민주당·조국혁신당에서 득표 비율대로 뺀다. 시나리오 3에서 옮긴 x 는 민주당에서 조국혁신당으로 간다.
"""
import collections, csv, json, math
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parent.parent; D = ROOT/"data/assembly"
rd = lambda p: list(csv.DictReader(open(p, encoding="utf-8-sig")))
src = (ROOT/"scripts/assembly_scenario.py").read_text(encoding="utf-8").split("RES = {}; WIN = {}")[0]; G = {"__file__": str(ROOT/"scripts/assembly_scenario.py")}; exec(compile(src, "assembly_scenario", "exec"), G)
E, S, keys, lab, third, POLL = (G[k] for k in ("E", "S_off", "keys", "lab", "third", "POLL")); lam = POLL["lambda_poll"]
SIDO = np.array([k[0] for k in keys]); HN = ["전북특별자치도", "전라남도", "광주광역시"]; JB2 = HN[:2]
# ── 1. 40·50대 자영업자 ─────────────────────────────
P23 = {int(k): v for k, v in POLL["kosis2023_age5"].items()}; SE = {r["나이"]: r for r in rd(D/"self_employed_202608.csv")}
num = {a: 1000*(int(SE[a]["고용원이 있는 자영업자(천 명)"])+int(SE[a]["고용원이 없는 자영업자(천 명)"])) for a in ("40대", "50대")}
pop = {"40대": P23[40]+P23[45], "50대": P23[50]+P23[55]}; share = {a: num[a]/pop[a] for a in num}
TV = {(r["집단"], r["항목"]): float(r["값"])/100 for r in rd(ROOT/"data/raw/web/web_values.csv") if r["종류"] == "투표율"}
w4, w5 = (TV[(a, "2024 총선")]*share[a] for a in ("40대", "50대")); M = E*(S[:, 2]*w4+S[:, 3]*w5); SP = G["S_sgg"]      # SP: NVIDIA 가상 한국인을 시군구별로 센 나이 비율
GL = {(r["월"], r["집단"]): r for r in rd(D/"gallup_groups_2026.csv")}
rul_ = lambda m, k: sum(int(GL[(m, k)][p]) for p in ("민주당", "조국혁신당", "진보당")); opp_ = lambda m, k: sum(int(GL[(m, k)][p]) for p in ("국민의힘", "개혁신당"))
OBS = dict(leave=(rul_("2026-04", "자영업")-rul_("2026-12", "자영업"))/100); OBS["to_opp"] = (opp_("2026-12", "자영업")-opp_("2026-04", "자영업"))/100/OBS["leave"]
# 2024년 총선 직전(3월)과 2026년 12월을 견준 자영업자의 실제 변화. 야당 지지도 줄었으면 to_opp 가 음수가 된다
OB24 = dict(leave=(rul_("2024-03", "자영업")-rul_("2026-12", "자영업"))/100); OB24["to_opp"] = (opp_("2026-12", "자영업")-opp_("2024-03", "자영업"))/100/OB24["leave"]
# ── 2. 한 번에 계산하는 함수 ─────────────────────────
PRH = {r["시도"]: (int(r["더불어민주연합"]), int(r["조국혁신당"])) for r in rd(D/"nec2024_pr_honam.csv")}
def state(s, d=(0, 0), l=lam, c=0., g=1., t=0., x=0., reg=JB2, noise=0, ages=None):
    Q, M_ = (S, M) if ages is None else (ages, E*(ages[:, 2]*w4+ages[:, 3]*w5))
    r, o = G["shift"](s, noise); A = E*(Q[:, 0]*d[0]+Q[:, 1]*d[1]); r = r+(1-l)*A; o = o+l*A; th = third.copy()
    m = np.minimum(M_*c, r); r = r-m; o = o+g*m
    on = np.isin(SIDO, reg); b = np.where(on, np.minimum(t*E, r), 0); r = r-b; mv = np.where(on, x*r, 0); r = r-mv; th = th+mv
    w = np.where((o > r) & (o > th), 1, np.where(r > th, 0, 2)); return w, r, o, th, m, b, mv, A
def pr(s, z, l, g, x, reg):
    _, _, _, _, m, b, _, A = z; v = dict(G["PR24"]); dj, cj = v["민주당"]+v["조국혁신당"], v["국민의힘"]+v["개혁신당"]; f = 1.
    if s:
        p = G["sig"](math.log(dj/cj)+s); f = (dj+cj)*p/dj; q = (dj+cj)*(1-p)/cj
        for a in ("민주당", "조국혁신당"): v[a] *= f
        for a in ("국민의힘", "개혁신당"): v[a] *= q
    A = A.sum(); oR, rJ = G["oR"], G["rJ"]; v["개혁신당"] += A*l*oR; v["국민의힘"] += A*l*(1-oR); v["조국혁신당"] += A*(1-l)*rJ; v["민주당"] += A*(1-l)*(1-rJ)
    L = m.sum(); k = v["민주당"]/(v["민주당"]+v["조국혁신당"]); v["민주당"] -= L*k; v["조국혁신당"] -= L*(1-k); k = v["국민의힘"]/(v["국민의힘"]+v["개혁신당"]); v["국민의힘"] += g*L*k; v["개혁신당"] += g*L*(1-k)
    tot = G["PRV"]+A-(1-g)*L
    for a in reg:
        B = b[SIDO == a].sum(); h, j = PRH[a][0]*f, PRH[a][1]*f; k = h/(h+j); v["민주당"] -= B*k; v["조국혁신당"] -= B*(1-k); tot -= B; y = x*(h-B*k); v["민주당"] -= y; v["조국혁신당"] += y
    return G["pr_alloc"](v, tot, 0.0)
def seats(w):
    c = collections.Counter()
    for i in range(len(w)): c[lab[i][[1, 0, 2][w[i]]] or "다른 후보"] += 1
    return dict(c)
ST = {"2024년 득표": 0., "2026년 12월 여론": G["sw"]["all"]}
def case(s, mc=True, **k):
    z = state(s, **k); w = z[0]; out = dict(district=seats(w), pr=pr(s, z, k.get("l", lam), k.get("g", 1.), k.get("x", 0.), k.get("reg", JB2)), moved=int((z[4]+z[5]+z[6]+z[7]).sum()), flips=int((w != state(s)[0]).sum()))
    if mc:
        X = np.array([[(q == 1).sum(), (q == 0).sum()] for q in (state(s, noise=n, **k)[0] for n in G["Z"])])
        out.update(opp_mean=round(float(X[:, 0].mean()), 1), opp_p10_90=[int(a) for a in np.percentile(X[:, 0], (10, 90))], rul_mean=round(float(X[:, 1].mean()), 1))
    return out
Q2 = {"기준": dict(), "5% 이탈": dict(c=.05), "10% 이탈": dict(c=.10), "20% 이탈": dict(c=.20), "10% 기권": dict(c=.10, g=0.), "갤럽 4월→12월만큼": dict(c=OBS["leave"], g=OBS["to_opp"]), "2024년 3월→2026년 12월": dict(c=OB24["leave"], g=OB24["to_opp"]), "되돌아옴": dict(c=-OBS["leave"], g=OBS["to_opp"])}
R2 = {a: {n: case(s, **k) for n, k in Q2.items()} for a, s in ST.items()}
# ── 3. 전북·전남 ─────────────────────────────
gl = lambda m: int(GL[(m, "호남")]["민주당"]); HD = (gl("2026-04")-gl("2026-11"))/gl("2026-04")
Q3 = {"기준": dict(), "투표율 −5%p": dict(t=.05), "투표율 −10%p": dict(t=.10), "지지 이탈 10%": dict(x=.10), "지지 이탈 20%": dict(x=.20), "지지 이탈 30%": dict(x=.30), "투표율 −10%p + 이탈 20%": dict(t=.10, x=.20)}
R3 = {a: {n: {**case(s, **k), "honam": {q: dict(collections.Counter((lab[i][[1, 0, 2][w[i]]] or "다른 후보") if w[i] != 2 else "다른 후보" for i in np.where(SIDO == q)[0])) for w in [state(s, **{**k, "reg": HN})[0]] for q in HN}, "pr_with_gwangju": case(s, mc=False, **{**k, "reg": HN})["pr"]} for n, k in Q3.items()} for a, s in ST.items()}
need = []
for i in np.where(np.isin(SIDO, HN))[0]:
    r, o, th = G["rul"][i], G["opp"][i], third[i]; tot = sum(x[2] for x in G["C"][keys[i]]["v"])
    need.append(dict(sido=keys[i][0], district=keys[i][1], dem=round(100*r/tot, 1), ppp=round(100*o/tot, 1), third_party=lab[i][2], third=round(100*th/tot, 1), leave_to_lose=round(100*(r-max(th, 0))/(2*r), 1), turnout=round(100*G["T"][i]/E[i], 1), stay_home_to_lose=round(100*(r-max(th, o))/E[i], 1)))
need.sort(key=lambda z: z["leave_to_lose"])
T24 = {q: round(100*G["T"][SIDO == q].sum()/E[SIDO == q].sum(), 1) for q in HN}; T24["전국"] = round(100*G["T"].sum()/E.sum(), 1)
H26 = rd(D/"honam_2026_governor.csv"); T26 = {r["시도"]: round(100*int(r["투표수"])/int(r["선거인수"]), 1) for r in H26 if r["2024 선거구"] == "합계"}
# ── 4. 세 시나리오 나란히 ─────────────────────────
QA = {"기준": dict(), "1": dict(d=(.10, .10)), "2": dict(c=.10), "3": dict(t=.10, x=.20), "모두": dict(d=(.10, .10), c=.10, t=.10, x=.20)}
RA = {a: {n: case(s, **k) for n, k in QA.items()} for a, s in ST.items()}
RP = {a: {n: case(s, **{**k, "ages": SP}) for n, k in QA.items() if n in "123"} for a, s in ST.items()}      # 같은 조건, 나이 비율만 가상 한국인
for a, s in ST.items():
    for n in RP[a]: RP[a][n]["winner_diff"] = int((state(s, **QA[n])[0] != state(s, **{**QA[n], "ages": SP})[0]).sum())
per_err = dict(age2030=round(100*float(np.abs(SP[:, :2].sum(1)-S[:, :2].sum(1)).mean()), 2), age4050=round(100*float(np.abs(SP[:, 2:4].sum(1)-S[:, 2:4].sum(1)).mean()), 2))
out = dict(version="2026-12-31", kind="조건부 시나리오 계산. 여론조사도 당선 예측도 아님", lam=lam, self_employed=dict(number=num, share={a: round(100*v, 1) for a, v in share.items()}, voters=int(M.sum()), w40=w4, w50=w5), observed_self_employed=dict(leave=round(OBS["leave"], 4), to_opp=round(OBS["to_opp"], 4)), observed_since_2024=dict(leave=round(OB24["leave"], 4), to_opp=round(OB24["to_opp"], 4)), honam_drop_apr_nov=round(100*HD, 1),
           pr_honam=PRH, self_employed_voters=[round(float(a), 3) for a in M], scenario2=R2, scenario3=R3, compare=RA, compare_persona=RP, persona_share_mae_pp=per_err, honam_districts=need, turnout2024=T24, turnout2026=T26)
(ROOT/"results/assembly_scenarios23.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
if __name__ == "__main__":
    print(out["self_employed"], out["observed_self_employed"], HD, T24, T26)
    for nm, R in (("2", R2), ("3", R3), ("비교", RA)):
        for a in R:
            for n, v in R[a].items(): print(nm, a[:5], n, v["moved"], v["district"], v["pr"], v["opp_mean"], v["opp_p10_90"], v["rul_mean"], v.get("honam", ""))
    for z in need[:14]: print(z)
