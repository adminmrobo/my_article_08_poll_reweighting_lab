"""data/weekly/{polls,values}.csv, checks.json → weekly_check.html (결과표에서 옮긴 값을 원문과 견주는 표)"""
import html, json, sys
from aggregate import load
from schema import *
sys.path.insert(0, str(ROOT/"scripts"))
from page_common import CSS, FONT
P, V = load(); C = json.loads((DATA/"checks.json").read_text(encoding="utf-8")); E = html.escape
val = {}; n = {}
for r in V: val[r["등록번호"], r["집단"], r["항목"]] = r["값"]; n[r["등록번호"], r["집단"]] = int(r["사례수"])
cols = ["민주당", "국민의힘", "조국혁신당", "진보당", "개혁신당", "기타정당", "지지정당없음", "모름/무응답"]; S = []
for p in sorted((p for p in P if p["등록번호"] in C), key=lambda p: (p["조사종료"], p["등록번호"]), reverse=True):
    i = p["등록번호"]; c = C[i]; d = 0 if "갤럽" in p["기관"] else 1; f = lambda v: f"{float(v):.{d}f}"
    rows = ""
    for k, gs in GROUPS.items():
        for g in gs:
            if (i, g, "민주당") not in val: continue
            w = p["표본"] if k == "전체" else c["가중사례수"].get(g, "")
            rows += f'<tr{" class=t" if k == "전체" else ""}><td>{E("전국" if k == "전체" else g)}{" (50명 미만, 화면에 쓰지 않음)" if n[i, g] < 50 else ""}</td><td class=n>{n[i, g]:,}</td><td class=n>{w}</td>'+"".join(f'<td class=n>{f(val[i, g, x]) if (i, g, x) in val else "–"}</td>' for x in cols)+"</tr>"
    z = c["재현차이"]
    S.append(f'''<section><div class="wrap"><h2>{E(p["기관"])} · {p["조사시작"]}~{p["조사종료"][5:]}</h2>
<p class="small">여심위 등록번호 <b>{i}</b> · {E(p["방식"])} · 표본 {int(p["표본"]):,}명 · 올린 파일: {E(c["파일"])}</p>
<p>✓ 전국 값 6개가 여심위 주요 데이터와 같습니다.<br>✓ 집단 값을 다시 평균하면 전체 값과 가장 많이 어긋난 곳이 지역 {z["지역"]}, 성별 {z["성별"]}, 연령대 {z["연령"]}%p입니다(허용 {c["허용"]}%p).</p>
<details{" open" if not S else ""}><summary>옮긴 값 보기</summary><div class="tw"><table><tr><th>집단</th><th class=n>응답</th><th class=n>가중 뒤</th>{"".join(f"<th class=n>{x}</th>" for x in cols)}</tr>{rows}</table></div></details></div></section>''')
(ROOT/"weekly_check.html").write_text(f'''<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>주간 여론조사 수치 확인표</title>{FONT}
<style>{CSS}.wrap{{max-width:1120px}}section{{padding-block:26px}}tr.t td{{font-weight:700}}summary{{cursor:pointer;color:var(--info)}}</style></head><body>
<header><div class="wrap"><div class="byline">여론조사 보정 연구실</div><h1>주간 여론조사 수치 확인표</h1>
<p>결과표 PDF에서 자동으로 옮긴 값을 조사별로 모두 보여 줍니다. 지금 {len(S)}건입니다.</p>
<p><b>읽는 법.</b> 여심위 <a href="https://www.nesdc.go.kr/portal/bbs/B0000005/list.do?menuNo=200467">여론조사결과 보기</a>에서 등록번호로 원문을 찾아 같은 줄을 견주면 됩니다. 단위는 %입니다. "응답"은 실제로 답한 사람 수, "가중 뒤"는 인구 비율에 맞춘 뒤의 수입니다. 기타정당은 표에 따로 실린 작은 정당을 더한 값입니다. 자동 검산은 전국 값이 다르거나 빠진 집단이 있거나 값이 크게 밀린 경우를 잡습니다. 40대와 50대처럼 응답자 수가 비슷한 두 줄이 서로 바뀐 경우와 원문 자체의 오류는 놓칠 수 있으니, 처음 보는 표는 몇 줄을 직접 견주어 주세요.</p>
<div class="links"><a href="weekly.html">주간 추이 지도</a><a href="data/weekly/values.csv">전체 값 CSV</a></div></div></header>{"".join(S)}
<footer><div class="wrap">글 · 안상선 ((주)M-Robo 대표) · AI 보조 제작</div></footer></body></html>''', encoding="utf-8")
print("weekly_check.html", len(S), "건")
