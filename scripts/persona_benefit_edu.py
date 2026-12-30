"""가상 한국인의 '나이×학력' 결합 정보가 여론조사 보정에 주는 이득을 재는 모의실험.

정답을 아는 가상 세계: 인구 구성 = 가상 한국인 원자료(연령6×성2×권역4×학력4). 후보 A 지지율은 나이·성별(2025 출구조사 모양) + 학력 효과 b,
응답 확률은 학력이 높을수록 큼(가정). 표본 1,000명 조사를 600번 반복해 정답과의 차이를 잰다.
가중 방법: ① 가중 없음 ② 나이×성별+권역 ③ ②+학력 비율 하나(전체) ④ ②+나이별 학력(가상 한국인이 주는 정보)
마지막 줄은 가상 한국인의 학력 구성이 실제와 다를 때(대졸 이상을 5%p 많게 잡음) ④가 얼마나 나빠지는지 본다."""
import csv, json
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parent.parent
AGE = ["19-29","30-39","40-49","50-59","60-69","70+"]; EDU = ["중졸 이하","고졸","전문대졸","대졸 이상"]
REG = {**{k: 0 for k in ("서울","경기","인천")}, **{k: 1 for k in ("부산","대구","울산","경상북","경상남")}, **{k: 2 for k in ("광주","전북","전라남")}}
F = np.zeros((6, 2, 4, 4))
for r in csv.DictReader(open(ROOT/"data/persona/persona_sido_sex_age_edu.csv", encoding="utf-8-sig")):
    F[AGE.index(r["age_grp"]), 0 if r["sex"] == "남자" else 1, REG.get(r["province"], 3), EDU.index(r["edu4"])] += float(r["n"])
F /= F.sum(); ex = np.array([[24.0, 58.1], [37.9, 57.3], [72.8, 72.6], [71.5, 68.1], [48.6, 47.5], [31.3, 36.2]])/100
RESP = np.array([.6, .85, 1.05, 1.5]); EI = np.array([-1.5, -.5, .5, 1.5]); rng = np.random.default_rng(7); N = 1000; REP = 600
def tilt(F, d):
    G = F.copy(); up = G[..., 3].sum(); G[..., 3] *= (up+d)/up; G[..., :3] *= ((F.sum(3)-G[..., 3])/F[..., :3].sum(3))[..., None]; return G
def rake(cnt, margins, it=60):
    w = np.ones_like(cnt)
    for _ in range(it):
        for ax, t in margins:
            m = (w*cnt).sum(ax, keepdims=True); w = w*np.where(m > 0, t/np.where(m > 0, m, 1), 1)
    return w
def run(b, truth, frame):
    p = 1/(1+np.exp(-(np.log(ex/(1-ex))[:, :, None, None]+b*EI))); T = (truth*p).sum(); q = (truth*RESP); q = (q/q.sum()).ravel(); E = [[] for _ in range(4)]
    mAS = ((2, 3), frame.sum((2, 3), keepdims=True)); mR = ((0, 1, 3), frame.sum((0, 1, 3), keepdims=True)); mE = ((0, 1, 2), frame.sum((0, 1, 2), keepdims=True)); mAE = ((1, 2), frame.sum((1, 2), keepdims=True))
    for _ in range(REP):
        c = rng.multinomial(N, q).reshape(truth.shape).astype(float); y = rng.binomial(c.astype(int), p)
        for i, M in enumerate(([], [mAS, mR], [mAS, mR, mE], [mAS, mR, mAE])):
            w = rake(c, M) if M else np.ones_like(c); E[i].append((w*y).sum()/(w*c).sum()-T)
    E = 100*np.array(E); return dict(truth=round(100*T, 1), bias=[round(float(x), 2) for x in E.mean(1)], mae=[round(float(x), 2) for x in np.abs(E).mean(1)])
out = dict(methods=["가중 없음", "나이·성별·권역", "+ 학력 비율(전체)", "+ 나이별 학력(가상 한국인)"], response_by_edu=dict(zip(EDU, RESP.tolist())), n=N, reps=REP, edu_effect={}, wrong_frame={})
for b in (0, .15, .3, .45): out["edu_effect"][str(b)] = run(b, F, F)
for d in (.05, .10): out["wrong_frame"][str(d)] = run(.3, F, tilt(F, d))
(ROOT/"results/persona_benefit_edu.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(out, ensure_ascii=False, indent=1))
