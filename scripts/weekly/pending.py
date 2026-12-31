"""결과표를 아직 올리지 않은 한국갤럽·리얼미터 조사를 보여 준다. 사이트에 접속하지 않고 이미 받은 여심위 주요 데이터만 본다.

  python scripts/weekly/pending.py [최근 몇 주, 기본 4]
"""
import sys
from datetime import date, timedelta
from aggregate import load, week
from schema import mode
P, V = load(); have = {r["등록번호"] for r in V if r["구분"] == "지역"}; n = int(sys.argv[1]) if len(sys.argv) > 1 else 4
last = max(week(p["조사종료"]) for p in P); w0 = (date.fromisoformat(last)-timedelta(weeks=n-1)).isoformat()
for w in sorted({week(p["조사종료"]) for p in P if week(p["조사종료"]) >= w0}):
    print(w, "주")
    for who in ("한국갤럽", "리얼미터"):
        R = [p for p in P if who in p["기관"] and week(p["조사종료"]) == w]
        print("  "+who+":", "; ".join(f"{p['등록번호']} ({p['의뢰']}, {p['조사시작']}~{p['조사종료']}, {mode(p['방식'])}) "+("넣음" if p["등록번호"] in have else "필요") for p in R) or "이 주에 등록된 정당 지지도 조사 없음")
