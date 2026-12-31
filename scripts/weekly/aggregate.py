"""조사별 값 → 주별 평균. 가정은 최소로: 가중치나 추세 모형 없이 평균만 낸다.

1. 주는 월~일, 조사 종료일이 든 주에 넣는다.
2. 같은 주에 같은 기관·같은 방식이 여러 번 조사했으면 먼저 평균한다(= 계열).
3. 계열끼리 똑같은 비중으로 평균한다.
4. 사례수가 50명 미만인 집단은 쓰지 않는다(값은 values.csv에 남긴다). 한국갤럽 보고서가 쓰는 기준과 같다.
5. 전주 대비는 두 주에 모두 있는 계열만으로 계산한다. 조사한 기관이 바뀌어 생긴 차이를 여론 변화로 읽지 않기 위해서다.
오차는 표본오차(95%)만 넣었다. 가중에 따른 증가분과 기관 차이는 들어 있지 않아 실제보다 작다.
"""
import csv, math
from collections import defaultdict
from datetime import date, timedelta
from schema import *

def load(d=DATA):
    def rd(p):
        with open(p, encoding="utf-8-sig") as f: return list(csv.DictReader(f))
    return rd(d/"polls.csv"), rd(d/"values.csv")

def check(P, V):
    """원자료 점검. 문제를 문장 목록으로 돌려준다."""
    e = []; ids = [r["등록번호"] for r in P]
    if len(ids) != len(set(ids)): e.append("등록번호가 겹침")
    seen = set(); tot = defaultdict(float); idset = set(ids)
    for r in P:
        if not r["조사시작"] <= r["조사종료"]: e.append(f"{r['등록번호']}: 조사 기간이 거꾸로")
    for r in V:
        k = (r["등록번호"], r["구분"], r["집단"], r["항목"])
        if k in seen: e.append(f"{k}: 값이 두 번")
        seen.add(k); tot[k[:3]] += float(r["값"])
        if r["등록번호"] not in idset: e.append(f"{k}: 조사 목록에 없음")
        if r["집단"] not in GROUPS.get(r["구분"], []): e.append(f"{k}: 모르는 집단")
        if r["항목"] not in ITEMS: e.append(f"{k}: 모르는 항목")
        if not 0 <= float(r["값"]) <= 100: e.append(f"{k}: 값이 0~100 밖")
        if not int(r["사례수"]) > 0: e.append(f"{k}: 사례수 없음")
    e += [f"{k}: 합이 {v:.1f}%" for k, v in tot.items() if v > 103]
    return e

MIN_N = 50
def week(d):
    d = date.fromisoformat(d); return (d-timedelta(days=d.weekday())).isoformat()

def build(P, V):
    meta = {r["등록번호"]: r for r in P}
    raw = defaultdict(list)          # (방식, 구분, 집단, 주, 계열, 항목) → [(값, n)]
    for r in V:
        if r["구분"] != "전체" and int(r["사례수"]) < MIN_N: continue
        p = meta[r["등록번호"]]; md = mode(p["방식"])
        for m in ("모든 방식", md): raw[m, r["구분"], r["집단"], week(p["조사종료"]), (p["기관"], md), r["항목"]].append((float(r["값"]), int(r["사례수"])))
    S = defaultdict(dict)            # (방식, 구분, 집단, 주, 항목) → {계열: (평균, 분산, n)}
    for (m, k, g, w, s, i), x in raw.items():
        c = len(x); S[m, k, g, w, i][s] = (sum(v for v, _ in x)/c, sum(v*(100-v)/n for v, n in x)/c**2, sum(n for _, n in x))
    first = min(week(r["조사종료"]) for r in P); last = max(week(r["조사종료"]) for r in P)
    weeks = [first]
    while weeks[-1] < last: weeks.append((date.fromisoformat(weeks[-1])+timedelta(days=7)).isoformat())
    def avg(x, keys): c = len(keys); return sum(x[s][0] for s in keys)/c, sum(x[s][1] for s in keys)/c**2
    out = {}
    for (m, k, g, w, i), x in S.items():
        v, var = avg(x, list(x))
        o = {"v": round(v, 2), "e": round(1.96*math.sqrt(var), 2), "n": sum(z[2] for z in x.values()), "c": len(x)}
        j = weeks.index(w); prev = S.get((m, k, g, weeks[j-1], i), {}) if j else {}
        both = [s for s in x if s in prev]
        if both:
            a, va = avg(x, both); b, vb = avg(prev, both)
            o |= {"d": round(a-b, 2), "de": round(1.96*math.sqrt(va+vb), 2), "dc": len(both)}
        out.setdefault(m, {}).setdefault(k, {}).setdefault(g, {}).setdefault(w, {})[i] = o
    return {"weeks": weeks, "data": out}
