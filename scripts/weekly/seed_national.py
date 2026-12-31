"""저장소에 있던 2026년 12월 전국 값 21건을 주간 자료 형식으로 옮긴다 (한 번만 실행).
지역·성별·연령 값은 이 표에 없다. 이미 있는 등록번호는 건드리지 않는다."""
import csv
from schema import *
def read(p): return list(csv.DictReader(open(p, encoding="utf-8-sig"))) if p.exists() else []
def write(p, cols, rows):
    with open(p, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, cols); w.writeheader(); w.writerows(rows)
P, V = read(DATA/"polls.csv"), read(DATA/"values.csv"); have = {r["등록번호"] for r in P}
for r in read(ROOT/"data/raw/compiled/party_support_202612.csv"):
    if r["등록번호"] in have: continue
    P.append({k: r.get(k, "") for k in POLL_COLS} | {"출처": "data/raw/compiled/party_support_202612.csv (여심위 등록값 발췌본, 원문 대조 전)"})
    V += [{"등록번호": r["등록번호"], "구분": "전체", "집단": "전체", "사례수": r["표본"], "항목": k, "값": r[k]} for k in ITEMS if r[k]]
P.sort(key=lambda r: (r["조사종료"], r["등록번호"]))
write(DATA/"polls.csv", POLL_COLS, P); write(DATA/"values.csv", VAL_COLS, V); print(len(P), "건", len(V), "값")
