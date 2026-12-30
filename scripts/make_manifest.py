"""data/raw/MANIFEST.csv 를 만든다 (파일 크기·행 수·SHA-256·출처·이용 조건)."""
import csv, hashlib
from pathlib import Path
R = Path(__file__).resolve().parent.parent; W = R/"data/raw"
KO = "공공누리 제1유형(출처표시)"; I = {
"nec/nec_assembly_20240410.csv": ("제22대 총선 투표구별 개표결과", "https://www.data.go.kr/data/15025527/fileData.do", KO, "GitHub weidkadf/elected28 사본", "총선 시나리오 출발점"),
"nec/nec_presidential_20250603.csv": ("제21대 대선 투표구별 개표결과", "중앙선거관리위원회 (공공데이터포털)", KO, "GitHub weidkadf/elected28 사본", "사후층화 표 v1"),
"kosis/kosis_age5_dong_2023.csv": ("읍면동·5세별 주민등록인구 2023년 말", "행정안전부 (KOSIS)", "출처표시", "GitHub neff3927-cpu/election-analysis 사본", "선거구 연령 구성"),
"kosis/kosis_age5_dong_2019.csv": ("읍면동·5세별 주민등록인구 2019년 말", "행정안전부 (KOSIS)", "출처표시", "GitHub neff3927-cpu/election-analysis 사본", "2028년 인구 추정"),
"persona/persona_counts.json": ("가상 한국인 1,000,000행 집계", "https://huggingface.co/datasets/nvidia/Nemotron-Personas-Korea", "CC BY 4.0", "scripts/count_personas_browser.js 로 직접 셈", "표 v1, 시나리오, 이점 실험"),
"map/2024_22_Elec_simplify.json": ("제22대 선거구 경계", "https://github.com/OhmyNews/2024_22_elec_map", "자유 이용 (오마이뉴스)", "GitHub", "지도"),
"compiled/dong_to_district2024.csv": ("읍면동과 선거구 대응", "https://github.com/weidkadf/elected28 data/dong_panel.csv", "명시 없음", "필요한 항목만 발췌", "선거구 연령 구성"),
"compiled/district_two_party_2024_2026.csv": ("선거구별 양당 득표 비율", "https://github.com/weidkadf/elected28 data/district_panel.csv", "명시 없음", "필요한 항목만 발췌", "선거구별 흔들림 크기"),
"compiled/nec2020_sigungu_votes.csv": ("제21대 총선 선거구·시군구별 후보 득표", "https://www.data.go.kr/data/15025527/fileData.do", KO, "GitHub weidkadf/elected28 의 투표구별 정리본(data/history_2020/ward_units_2020.json)을 시군구로 합산", "과거 선거 시험"),
"compiled/party_support_202612.csv": ("2026년 12월 정당 지지도 21건", "중앙선거여론조사심의위원회 등록 자료", "명시 없음", "elected28 정리본에서 발췌", "12월 여론 출발점"),
"web/web_values.csv": ("선관위·조사기관·방송사 자료에서 옮긴 값", "행마다 주소를 적음", "수치 인용", "웹 페이지에서 옮김", "투표율, 출구조사, 비례 득표")}
rows = []
for p in sorted(x for x in W.rglob("*") if x.is_file() and x.name not in ("MANIFEST.csv", "README.md")):
    k = str(p.relative_to(W)); b = p.read_bytes()
    m = I.get(k) or ("가상 한국인 두 항목 교차표", "https://github.com/eopchang/nemotron-personas-korea-audit", "CC BY 4.0", "GitHub", "사후층화 표 v0")
    rows.append([f"data/raw/{k}", m[0], m[1], m[2], m[3], m[4], len(b), b.count(b"\n"), "2026-12-30", hashlib.sha256(b).hexdigest()])
with open(W/"MANIFEST.csv", "w", newline="", encoding="utf-8-sig") as f:
    c = csv.writer(f); c.writerow(["파일","내용","출처","이용 조건","받은 경로","쓰인 곳","바이트","줄 수","받은 날","sha256"]); c.writerows(rows)
print(len(rows), sum(r[6] for r in rows)//1024, "KB")
