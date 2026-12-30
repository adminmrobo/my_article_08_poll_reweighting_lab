"""사후층화 표 v1 결과로 frame_v0.html(주소는 그대로 둠)을 만든다. 사용: python scripts/make_frame_page.py
끝나면 python kg/reapply.py 로 지식 색인을 다시 붙인다. v0 페이지를 만들던 코드는 old/ 에 있다."""
import csv, json
from page_common import ROOT, CSS, FONT, benefit_html
D = ROOT/"data"; C = json.loads((D/"frame_v1_checks.json").read_text(encoding="utf-8"))
rd = lambda p: list(csv.DictReader(open(D/p, encoding="utf-8-sig")))
pv = [[r["age_grp"], r["sex"], r["province"], r["pastvote"], round(float(r["share"]), 7)] for r in rd("frame_v1_with_pastvote.csv")]
edu = {}
for r in rd("frame_v1_age_sex_prov_edu.csv"): edu.setdefault(r["age_grp"], {}).setdefault(r["edu4"], 0); edu[r["age_grp"]][r["edu4"]] += float(r["share"])
E4 = ["중졸 이하", "고졸", "전문대졸", "대졸 이상"]; tot = {a: sum(v.values()) for a, v in edu.items()}
NM = {"충청북": "충북", "충청남": "충남", "전라남": "전남", "경상북": "경북", "경상남": "경남"}; nm = lambda p: NM.get(p, p)
gu, ga = C["gap_uniform_turnout"], C["gap_age_turnout"]; off = C["national_official"]; ov = C["v0_region_err"]; ip = C["v0_ipf_vs_raw"]
y, o70 = 100*tot["19-29"], 100*tot["70+"]
dv = {}
for p, k, x in C["v0_region_diff"]: dv.setdefault(p, {})[k] = x
sg = lambda x: ("+" if x > 0 else "−" if x < 0 else "")+f"{abs(x):.1f}"
reg = "".join(f'<tr><td>{nm(r["prov"])}</td>'+"".join(f'<td class="n">{r[k]:.1f}%</td><td class="n small">{sg(dv[r["prov"]][k])}</td>' for k in ("lee_jm", "kim_ms", "lee_js", "turnout"))+"</tr>" for r in C["region"])
edur = "".join(f'<tr><td>{a.replace("70+","70세 이상") if a=="70+" else a+"세"}</td>'+"".join(f'<td class="n">{100*edu[a][e]/tot[a]:.1f}%</td>' for e in E4)+"</tr>" for a in edu)
mp, mk, mx = ov["max"]
html = f"""<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8">{(ROOT/'scripts/frame_i18n_head.html').read_text(encoding='utf-8')}
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>사후층화 표 v1</title>
<meta name="description" content="가상 한국인 100만 명을 직접 세고 2025년 대선 개표 원본에 맞춘 나이·성별·시도·학력·지난 투표 표. 여론조사 보정 연구용">
<meta name="citation_title" content="사후층화 표 v1 — 가상 한국인과 2025년 대선 지난 투표"><meta name="citation_author" content="안상선"><meta name="citation_publication_date" content="2026/12/30">
{FONT}<style>{CSS}
.dot{{display:grid;grid-template-columns:104px 1fr 54px;gap:2px 10px;align-items:center;font-size:14.5px;max-width:820px}}.dot .tr{{position:relative;height:28px;border-bottom:1px solid var(--rule)}}.dot .tr s{{position:absolute;top:13px;height:2px;background:#8a93a5}}.dot .tr i{{position:absolute;top:8px;width:12px;height:12px;margin-left:-6px;border-radius:50%}}.dot .tr i.e{{background:#fff;border:2.5px solid #5a6478}}.dot .tr i.f{{background:#0b7a4b}}
</style></head><body>
<header><div class="wrap">
<img class="cover" src="images/cover_frame.webp" srcset="images/cover_frame_800.webp 800w, images/cover_frame.webp 1600w" sizes="(max-width:1040px) 100vw, 968px" width="1600" height="686" alt="벽 한 면을 채운 서랍장에 꼬마 인형이 하나씩 들어 있고, 네 연구원이 인형을 분류하고 세며 권역 지도와 대조하는 표지">
<div class="byline">여론조사 보정 연구실</div><h1>사후층화 표 v1</h1>
<p class="byline">글 · 안상선 ((주)M-Robo 대표) · AI 보조 제작 · 첫 판 2026-10-29 · 고친 판 2026-12-30</p>
<p>여론조사 응답자 구성을 실제 유권자 구성으로 되돌릴 때 쓰는 표입니다. 나이·성별·시도·학력마다 사람이 몇 명 있는지, 그들이 2025년 대선에서 누구를 찍었는지를 담았습니다.</p>
<div class="scope"><b>쓰임의 범위.</b> 보정 방법을 연구하기 위한 표입니다. 지난 투표 숫자는 개표 결과와 출구조사로 추정한 값이므로, 여론조사 결과처럼 인용하거나 공표하지 말아 주세요.</div>
<div class="three"><ol><li><b>더 정확해졌습니다.</b> 가상 한국인 100만 명을 직접 세었고, 17개 시도의 득표와 투표율을 모두 선관위 개표 원본으로 바꿨습니다.</li>
<li><b>예전 판의 추측 하나가 틀렸습니다.</b> 출구조사와 개표 결과가 {gu['이재명']:.1f}%p 어긋나는 원인을 나이별 투표율 차이로 보았는데, 실제 투표율을 넣어도 {ga['이재명']:.1f}%p로 줄지 않았습니다.</li>
<li><b>다음 선거에 써 보았습니다.</b> 20·30대 투표율이 오를 때 254개 선거구가 어떻게 바뀌는지 <a href="assembly_2028.html">총선 시나리오</a>로 이어집니다.</li></ol></div>
<div class="links"><a href="assembly_2028.html">총선 시나리오</a><a href="process.html">연구 절차 흐름도</a><a href="X1_poll_reweighting.html">여론조사 보정 해설</a><a href="data/frame_v1_with_pastvote.csv">지난 투표 표 CSV</a><a href="data/frame_v1_age_sex_prov_edu.csv">학력 표 CSV</a><a href="data/frame_v1_checks.json">검증 JSON</a></div>
</div></header>

<section id="use"><div class="wrap"><h2>이 표로 무엇을 하나</h2>
<p>1,000명에게 전화를 걸었더니 20대가 100명, 70세 이상이 250명 답했다고 합시다. 이 표를 보면 실제로는 1,000명 가운데 20대가 {y*10:.0f}명, 70세 이상이 {o70*10:.0f}명이어야 합니다.</p>
<div class="ex"><p>20대 한 사람의 답은 {y*10:.0f} ÷ 100 = <b>{y/10:.2f}명 몫</b>으로 칩니다.</p><p>70세 이상 한 사람의 답은 {o70*10:.0f} ÷ 250 = <b>{o70/25:.2f}명 몫</b>으로 칩니다.</p></div>
<p>모자란 집단의 답은 무겁게, 넘친 집단의 답은 가볍게 세는 것입니다. 조사를 마친 뒤에 집단(층)별로 무게를 맞춘다고 해서 <b>사후층화</b>라고 부릅니다. 나이 말고 성별, 사는 곳, 학력, 지난 투표까지 맞추려면 그만큼 자세한 표가 필요합니다.</p>
</div></section>

<section id="gap"><div class="wrap"><h2>출구조사를 인구에 곱하면 {ga['이재명']:.1f}%p가 남습니다</h2>
<p>출구조사의 나이·성별 득표를 인구 구성에 곱하면 이재명 후보는 {off['이재명']+ga['이재명']:.1f}%가 나옵니다. 실제 개표 결과는 {off['이재명']:.1f}%였습니다.</p>
<div class="tw"><table><thead><tr><th>계산 방법</th><th class="n">이재명</th><th class="n">김문수</th><th class="n">이준석</th></tr></thead><tbody>
<tr><td>모든 나이의 투표율이 같다고 놓음</td>{"".join(f'<td class="n">{sg(gu[k])}%p</td>' for k in gu)}</tr><tr><td>선관위의 나이별·성별 투표율을 넣음</td>{"".join(f'<td class="n">{sg(ga[k])}%p</td>' for k in ga)}</tr></tbody></table></div>
<p>예전 판에서는 나이별 투표율 차이가 원인일 가능성이 크다고 적었습니다. 확인해 보니 그렇지 않았습니다. 2025년 대선은 20대 74.5%, 60대 87.3%로 나이별 차이가 비교적 작았고, 투표율이 가장 낮은 80세 이상이 노년층의 몫을 도로 줄였기 때문입니다.</p>
<p>더 큰 몫은 출구조사 자체의 오차입니다. 방송3사 출구조사는 이재명 후보를 51.7%로 예측해 실제보다 2.3%p 높았습니다. 나머지 {ga['이재명']-2.28:.1f}%p는 출구조사가 쓴 나이 구성과 이 표의 구성이 달라 생긴 것으로 보이며, 출구조사 원자료가 있어야 확인할 수 있습니다. 그래서 v1도 이 차이를 모든 집단에 비례하도록 나눠 개표 결과에 맞췄습니다.</p>
<div class="chips" id="cand" role="group" aria-label="후보 고르기"></div><div class="legend"><span><i style="background:#fff;border:2.5px solid #5a6478;border-radius:50%"></i>출구조사</span><span><i style="background:#0b7a4b;border-radius:50%"></i>v1 표 (개표 결과에 맞춘 뒤)</span></div><div class="dot" id="dot"></div>
</div></section>

<section id="explore"><div class="wrap"><h2>시도별로 들여다보기</h2>
<p>시도를 고르면 나이·성별 집단마다 유권자 비율과 지난 투표 구성이 나옵니다. 막대는 투표하지 않은 사람까지 포함한 유권자 전체입니다.</p>
<label>시도 <select id="prov"></select></label><div class="legend" id="lg"></div><div class="tw"><table id="cell"></table></div></div></section>

<section id="region"><div class="wrap"><h2>17개 시도 기준값이 모두 개표 원본입니다</h2>
<p>예전 판은 기사에 나온 득표와 출구조사를 섞어 썼습니다. 공공데이터포털에 올라온 투표구별 개표 결과를 시도로 합산해 모두 바꿨습니다. 가장 크게 틀렸던 값은 {nm(mp)}의 김문수 후보 득표로, {abs(mx):.1f}%p 높게 잡혀 있었습니다.</p>
<div class="tw"><table><caption>회색 숫자는 예전 판이 이 값과 얼마나 달랐는지(%p)입니다.</caption><thead><tr><th>시도</th><th class="n" colspan="2">이재명</th><th class="n" colspan="2">김문수</th><th class="n" colspan="2">이준석</th><th class="n" colspan="2">투표율</th></tr></thead><tbody>{reg}</tbody></table></div></div></section>

<section id="edu"><div class="wrap"><h2>나이별 학력 구성</h2><p>학력은 가상 한국인 자료에서 온 항목입니다. 20대는 {100*edu['19-29']['대졸 이상']/tot['19-29']:.0f}%, 30대는 {100*edu['30-39']['대졸 이상']/tot['30-39']:.0f}%가 대졸 이상이고 70세 이상은 {100*edu['70+']['대졸 이상']/tot['70+']:.0f}%입니다. 시도에 따른 학력 차이는 이 자료에 약하게만 들어 있다는 감사 결과가 있어, 시도별 학력 값은 조심해서 써야 합니다.</p>
<div class="tw"><table><thead><tr><th>나이</th>{"".join(f'<th class="n">{e}</th>' for e in E4)}</tr></thead><tbody>{edur}</tbody></table></div></div></section>
{benefit_html()}
<section id="assume"><div class="wrap"><h2>가정과 바뀐 내역</h2><h3>v1이 놓은 가정</h3><ul>{"".join(f"<li>{a}</li>" for a in C["assumptions"])}</ul>
<h3>v0에서 바뀐 것</h3><div class="tw"><table><thead><tr><th>항목</th><th>v0 (10월)</th><th>v1 (12월)</th></tr></thead><tbody>
<tr><td>인구 구성</td><td>두 항목씩 묶은 표 6장을 이어 붙인 근사</td><td>원자료 1,000,000행을 직접 셈. v0은 100명 중 약 {ip['total_variation_pct']:.0f}명이 다른 집단에 들어가 있었음</td></tr>
<tr><td>시도별 득표·투표율</td><td>기사와 출구조사로 채움. 투표율 7곳은 전국값</td><td>선관위 개표 원본 17곳</td></tr>
<tr><td>나이별 투표율</td><td>모두 같다고 가정</td><td>선관위 표본조사 값</td></tr>
<tr><td>전국 득표 재현</td><td>이재명 49.64%, 김문수 40.90%</td><td>이재명 {C['national_shares_reproduced']['이재명']:.2f}%, 김문수 {C['national_shares_reproduced']['김문수']:.2f}% (실제 {off['이재명']:.2f}%, {off['김문수']:.2f}%)</td></tr></tbody></table></div>
<p>전국 득표가 실제와 0.05%p쯤 다른 것은 시도별 인구 비율을 선거인수가 아니라 가상 한국인 수로 잡았기 때문입니다. v0 자료는 <a href="data/frame_v0_with_pastvote.csv">그대로 남겨</a> 두었고, 해설 페이지 X1의 모의실험은 아직 v0 표를 씁니다.</p>
<h3>더 좋아질 수 있는 곳</h3><ul><li>18세 유권자를 주민등록 인구로 더하기</li><li>출구조사 원자료의 나이 구성을 받아 {ga['이재명']:.1f}%p 차이를 나눠 설명하기</li><li>학력별 득표 자료를 찾아 학력과 지난 투표를 잇기</li></ul>
<p class="small">이 페이지는 여섯 가지 독자 입장에서 점검한 뒤 고쳤습니다. <a href="docs/persona_review_frame_v1.md">페르소나 검사 기록</a></p></div></section>
<!-- lab-kg:body --><!-- /lab-kg:body -->
<footer><div class="wrap"><h3>자료와 출처</h3><ul>
<li><a href="https://huggingface.co/datasets/nvidia/Nemotron-Personas-Korea">NVIDIA Nemotron-Personas-Korea</a> (CC BY 4.0), 원자료 집계 2026-12-30</li><li>Kim, Chang-Eop (2026), <a href="https://github.com/eopchang/nemotron-personas-korea-audit">nemotron-personas-korea-audit</a> (CC BY 4.0)</li>
<li>2025년 대선 개표: 중앙선거관리위원회 대통령선거 개표결과(공공데이터포털)</li><li>나이별·성별 투표율: <a href="https://www.index.go.kr/unity/potal/eNara/sub/showStblGams3.do?stts_cd=426801&amp;idx_cd=4268&amp;freq=U&amp;period=N">국가지표체계</a>, 중앙선거관리위원회 <a href="https://www.nec.go.kr/site/nec/ex/bbs/View.do?cbIdx=1090&amp;bcIdx=297614">제21대 대통령선거 투표율 분석</a></li>
<li>나이·성별 출구조사(방송3사): <a href="https://news.sbs.co.kr/news/endPage.do?news_id=N1008124974">SBS 2025-06-03</a>, 출구조사와 개표 결과의 차이: <a href="https://www.khan.co.kr/article/202506041825001">경향신문 2025-06-04</a></li></ul>
<p>다시 만들기: <code>python scripts/build_frame_v1.py</code> → <code>python scripts/make_frame_page.py</code> → <code>python kg/reapply.py</code></p></div></footer>
<script>var PV={json.dumps(pv, ensure_ascii=False, separators=(",", ":"))},AS={json.dumps(C["age_sex"], ensure_ascii=False, separators=(",", ":"))};
"""+r"""
(function(){var $=function(i){return document.getElementById(i)},V=['이재명','김문수','이준석','기타','기권'],CO=['#2166c2','#cf3a3a','#e07b1f','#6d7688','#c9d0db'],AG=['19-29','30-39','40-49','50-59','60-69','70+'],K=[['이재명','lee_jm'],['김문수','kim_ms'],['이준석','lee_js']],NM={'충청북':'충북','충청남':'충남','전라남':'전남','경상북':'경북','경상남':'경남'},pc=function(x){return(x*100).toFixed(1)+'%'};
function dot(j){var k=K[j][1],hi=j===2?40:80;$('cand').querySelectorAll('button').forEach(function(b,i){b.setAttribute('aria-pressed',String(i===j))});$('dot').innerHTML=AS.map(function(e){var a=e['exit_'+k],f=e['frame_'+k],d=f-a;return'<div>'+e.age+' '+e.sex+'</div><div class="tr" role="img" aria-label="출구조사 '+a+'%, 표 '+f+'%"><s style="left:'+Math.min(a,f)/hi*100+'%;width:'+Math.abs(d)/hi*100+'%"></s><i class="e" style="left:'+a/hi*100+'%"></i><i class="f" style="left:'+f/hi*100+'%"></i></div><div style="text-align:right">'+f.toFixed(1)+'%</div>'}).join('')+'<div></div><div style="display:flex;justify-content:space-between" class="small"><span>0%</span><span>'+hi/2+'%</span><span>'+hi+'%</span></div><div></div>'}
K.forEach(function(k,j){var b=document.createElement('button');b.className='chip';b.textContent=k[0];b.addEventListener('click',function(){dot(j)});$('cand').appendChild(b)});dot(0);
var P={};PV.forEach(function(r){P[r[2]]=(P[r[2]]||0)+r[4]});Object.keys(P).sort(function(a,b){return P[b]-P[a]}).forEach(function(p){var o=document.createElement('option');o.value=p;o.textContent=(NM[p]||p)+' ('+pc(P[p])+')';$('prov').appendChild(o)});
$('lg').innerHTML=V.map(function(v,i){return'<span><i style="background:'+CO[i]+'"></i>'+(v==='기권'?'투표 안 함':v)+'</span>'}).join('');
function tb(){var p=$('prov').value,c={};PV.forEach(function(r){if(r[2]===p)(c[r[0]+'|'+r[1]]=c[r[0]+'|'+r[1]]||{})[r[3]]=r[4]});var h='<thead><tr><th>집단</th><th class="n">시도 안 비율</th><th>지난 투표 구성</th><th class="n">이재명</th><th class="n">김문수</th><th class="n">이준석</th><th class="n">투표 안 함</th></tr></thead><tbody>';
AG.forEach(function(a){['남자','여자'].forEach(function(s){var x=c[a+'|'+s],t=V.reduce(function(z,v){return z+x[v]},0);h+='<tr><td style="white-space:nowrap">'+a+' '+s+'</td><td class="n">'+pc(t/P[p])+'</td><td><div class="bar">'+V.map(function(v,i){return'<i style="width:'+x[v]/t*100+'%;background:'+CO[i]+'"></i>'}).join('')+'</div></td>'+[0,1,2,4].map(function(i){return'<td class="n">'+pc(x[V[i]]/t)+'</td>'}).join('')+'</tr>'})});$('cell').innerHTML=h+'</tbody>'}
$('prov').addEventListener('change',tb);tb()})();
</script></body></html>"""
(ROOT/"frame_v0.html").write_text(html, encoding="utf-8"); print("frame_v0.html", len(html.encode())//1024, "KB")
