"""총선 시나리오 입력 자료를 원자료에서 만든다 (한 번만 실행. 결과는 data/assembly, data/persona 에 저장되어 있음).

사용: python scripts/prep_assembly_inputs.py <nec_2024.csv> <nec_presidential_2025.csv> <cons_age.json> <persona_counts.json>
  nec_2024.csv      공공데이터포털 15025527 「국회의원선거 개표결과」 2024-04-10 (CP949, 126,901행)
  nec_presidential  공공데이터포털 「대통령선거 개표결과」 2025-06-03 (UTF-8, 투표구별)
  cons_age.json     행정안전부 주민등록 5세별 인구(KOSIS, 읍면동, 2023년)를 제22대 선거구 구역에 붙여 합산한 값
  persona_counts    Nemotron-Personas-Korea 원자료 1,000,000행을 시군구×성×연령6 / 시도×성×연령6×학력4로 센 값
"""
import collections, csv, json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent; A = ROOT/"data/assembly"; P = ROOT/"data/persona"
nec, pres, cage, pc = sys.argv[1:5]
AGE = ["18-29","30-39","40-49","50-59","60-69","70+"]; AGE19 = ["19-29"]+AGE[1:]
EDU = ["중졸 이하","고졸","전문대졸","대졸 이상"]
SP = {"선거인수","투표수","무효 투표수","기권자수","무효투표수","기권수"}
def w(p, head, rows):
    with open(p, "w", newline="", encoding="utf-8-sig") as f:
        c = csv.writer(f); c.writerow(head); c.writerows(rows)
# 1) 선거구별 후보 득표
t = collections.OrderedDict()
for r in list(csv.reader(open(nec, encoding="cp949")))[1:]:
    k = (r[0], r[1]); t.setdefault(k, collections.OrderedDict())
    n = r[4].strip(); t[k][n] = t[k].get(n, 0) + int(r[5].replace(",", "") or 0)
rows = []
for (sd, d), v in t.items():
    for n, x in v.items():
        if n in SP: continue
        party, _, cand = n.partition(" "); rows.append([sd, d, party, cand, x, v["선거인수"], v["투표수"]])
w(A/"nec2024_constituency_votes.csv", ["sido","district","party","candidate","votes","electors","turnout_votes"], rows)
print("선거구", len(t), "선거인", sum(v["선거인수"] for v in t.values()), "투표", sum(v["투표수"] for v in t.values()))
# 2) 대선 시도별
t2 = collections.defaultdict(collections.Counter)
for r in list(csv.reader(open(pres, encoding="utf-8-sig")))[1:]:
    t2[r[0]][r[4].strip()] += int(r[5].replace(",", "") or 0)
keys = ["선거인수","투표수","더불어민주당 이재명","국민의힘 김문수","개혁신당 이준석","민주노동당 권영국","무소속 송진호"]
w(ROOT/"data/nec_pres2025_sido.csv", ["sido","electors","turnout_votes","lee_jm","kim_ms","lee_js","kwon_yg","song_jh"], [[s]+[v[k] for k in keys] for s, v in t2.items()])
print("대선", {k: sum(v[k] for v in t2.values()) for k in keys})
# 3) 선거구 연령(공식) + 시군구 구성
J = json.load(open(cage, encoding="utf-8")); rows = []
for sd, d, parts in J["cons"]:
    for code, v in parts.items(): rows.append([sd, d, code, J["names"].get(code, "")]+v)
h = [f"{s}_{a}" for s in ("남","여") for a in AGE]
w(A/"constituency_age_kosis2023.csv", ["sido","district","sigungu_code","sigungu"]+h, rows)
# 4) 가상 한국인 집계
D = json.load(open(pc, encoding="utf-8")); h = [f"{s}_{a}" for s in ("남","여") for a in AGE19]
w(P/"persona_sigungu_sex_age.csv", ["persona_district"]+h, [[k]+v for k, v in sorted(D["A"].items())])
w(P/"persona_sido_sex_age_edu.csv", ["province","sex","age_grp","edu4","n"],
  [[p, s, a, e, v[(si*6+ai)*4+ei]] for p, v in sorted(D["B"].items()) for si, s in enumerate(("남자","여자")) for ai, a in enumerate(AGE19) for ei, e in enumerate(EDU)])
print("가상 한국인", sum(map(sum, D["A"].values())), len(D["A"]))
