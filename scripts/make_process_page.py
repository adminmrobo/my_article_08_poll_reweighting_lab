"""연구 절차 흐름도(움직이는 페이지) process.html 을 만든다. 숫자는 결과 파일에서 읽는다. 사용: python scripts/make_process_page.py"""
import csv, json
from page_common import ROOT, CSS, FONT
J = json.loads((ROOT/"results/assembly_scenario.json").read_text(encoding="utf-8")); C = json.loads((ROOT/"data/frame_v1_checks.json").read_text(encoding="utf-8")); E = json.loads((ROOT/"results/persona_benefit_edu.json").read_text(encoding="utf-8"))
M = list(csv.DictReader(open(ROOT/"data/raw/MANIFEST.csv", encoding="utf-8-sig")))
R = J["results"]; d = lambda k: (R[k]["district"]["더불어민주당"], R[k]["district"]["국민의힘"]); B = J["persona_benefit"]; e = E["edu_effect"]["0.3"]["mae"]
gu, ga = C["gap_uniform_turnout"]["이재명"], C["gap_age_turnout"]["이재명"]; z = d("2024년 득표|없음|전부 야당"); t = d("2024년 득표|+10%p|전부 야당"); p = d("2026년 12월 여론|없음|전부 야당")
mxd = max(abs(R[k]["district"]["국민의힘"]-J["results_persona"][k]["district"]["국민의힘"]) for k in R if not k.startswith("12월"))
K = json.loads((ROOT/"results/assembly_scenarios23.json").read_text(encoding="utf-8")); g2, gp = "2024년 득표", "2026년 12월 여론"; dm = lambda T, s, k: T[s][k]["opp_mean"]-T[s]["기준"]["opp_mean"]
s2a, s2b = (round(dm(K["scenario2"], s, "10% 이탈")) for s in (g2, gp)); s24 = round(dm(K["scenario2"], g2, "2024년 3월→2026년 12월")); lost = sum(10-K["scenario3"][g2]["지지 이탈 20%"]["honam"][q]["더불어민주당"] for q in ("전북특별자치도", "전라남도")); pgap = max(abs(K["compare"][s][k]["opp_mean"]-K["compare_persona"][s][k]["opp_mean"]) for s in (g2, gp) for k in "123")
a4, a2 = B["전국 한 값"]["mae_pp"], B["가상 한국인 시군구(252)"]["mae_pp"]
# id, 행, 열, 종류(data/work/judge/out), 제목, 카드 글, 설명, 파일
N = [
("src",1,2,"data","자료 모으기",f"원본 파일 {len(M)}개","선관위 개표 원본 두 벌, 주민등록 인구, NVIDIA 가상 한국인, 12월 여론조사, 선거구 지도를 모았습니다. 파일마다 출처와 해시를 적어 두었습니다.",["data/raw/MANIFEST.csv","data/raw/README.md"]),
("rev",2,1,"work","가상 독자 점검","독자 6명을 가정한 자체 점검","예전 페이지를 입문자, 실무자, 교수, 기자, 개발자, 60대 독자가 읽는다고 가정하고 고칠 곳을 찾았습니다. 실제 독자에게 물은 조사가 아니며, 아래의 가상 한국인과도 다른 것입니다.",["docs/persona_review_frame_v1.md"]),
("cnt",2,2,"work","가상 한국인 세기","1,000,000명을 한 명씩","나이, 성별, 사는 시군구, 학력이 같은 사람끼리 묶어 몇 명인지 셌습니다. 누구를 찍을지 묻지는 않았습니다.",["scripts/count_personas_browser.js","data/raw/persona/persona_counts.json"]),
("age",2,3,"work","선거구 연령 구하기","읍면동을 254곳으로","읍면동별 주민등록 인구를 선거구에 붙여 20·30대 비율을 구했습니다. 가장 낮은 곳은 %s%%, 가장 높은 곳은 %s%%입니다." % tuple(B["official_range_pp"]),["scripts/prep_constituency_age.py","data/assembly/constituency_age_kosis2023.csv"]),
("frm",3,1,"work","사후층화 표 v1","나이·성별·시도·학력","센 사람 수에 2025년 대선 개표 원본과 나이별 투표율을 맞춰 새 표를 만들었습니다.",["scripts/build_frame_v1.py","data/frame_v1_with_pastvote.csv"]),
("ben",3,2,"work","가상 한국인의 이점 재기",f"오차 {a4:.2f} → {a2:.2f}%p",f"선거구 20·30대 비율을 전국 평균 하나로 볼 때보다 오차가 {a4:.2f}%p에서 {a2:.2f}%p로 줄었습니다. 학력까지 맞춘 모의 조사의 오차는 {e[1]:.2f}%p에서 {e[3]:.2f}%p로 줄었습니다.",["scripts/persona_benefit_edu.py","results/persona_benefit_edu.json"]),
("bas",3,3,"work","출발점 두 가지","2024년 득표 / 12월 여론","하나는 2024년 총선 득표 그대로이고, 다른 하나는 2026년 12월 여론조사 21건의 변화를 더한 것입니다.",["data/assembly/nec2024_constituency_votes.csv","data/assembly/polls_2026_12.json"]),
("q1",4,1,"judge","나이별 투표율이 원인일까?",f"아니오: {gu:.1f} → {ga:.1f}%p",f"출구조사를 인구에 곱한 값은 실제 개표와 {gu:.1f}%p 차이가 났습니다. 예전에는 나이별 투표율 때문이라고 추측했는데, 실제 투표율을 넣어도 {ga:.1f}%p로 줄지 않았습니다.",["data/frame_v1_checks.json"]),
("q2",4,3,"judge","2024년 의석이 그대로 나올까?",f"예: 민주 {z[0]}, 국힘 {z[1]}","아무것도 바꾸지 않고 계산하면 실제 결과가 나와야 합니다. 지역구 당선자 수와 예전 규칙의 비례 의석 18 : 14 : 12 : 2가 모두 맞았습니다.",["scripts/assembly_scenario.py"]),
("fix",5,1,"work","틀린 추측 고치기","출구조사 자체 오차 2.3%p","예전 주장을 거두고, 확인된 원인인 출구조사 자체의 오차를 설명에 넣었습니다.",["frame_v0.html"]),
("add",5,3,"work","늘어난 표 더하기","유권자 × 비율 × 상승 폭","선거구마다 유권자 수에 20·30대 비율과 투표율 상승 폭을 곱해 늘어난 표를 구하고, 야당과 여당에 나눠 더했습니다.",["scripts/assembly_scenario.py"]),
("sea",6,3,"work","의석 계산하기",f"+10%p면 {t[0]} : {t[1]}",f"지역구 254석과 비례 46석을 다시 셌습니다. 2024년 득표에서 20·30대 투표율이 10%p 오르고 늘어난 표가 전부 야당으로 가면 민주 {t[0]}, 국힘 {t[1]}입니다. 12월 여론에서 출발하면 투표율이 그대로여도 {p[0]} : {p[1]}입니다.",["results/assembly_districts.csv","results/assembly_scenario.json"]),
("chk",7,2,"judge","다시 계산해도 같을까?","예: 두 계산이 일치",f"페이지 속 계산과 Python 계산을 대조해 모두 같았습니다. 같은 방법을 두 번 계산해 본 것이라 방법 자체가 옳다는 뜻은 아닙니다. 주민등록 인구 대신 가상 한국인을 써도 지역구 의석 차이는 최대 {mxd}석이었습니다. 원본에서 다시 만든 자료도 저장된 것과 같았습니다.",["scripts/verify_data.py"]),
("cf",7,3,"judge","과거 선거도 맞힐까?","확실하지 않음",f"같은 계산을 2024년 총선과 2025년 대선에 써 보았습니다. 투표율을 넣어도 확실히 더 잘 맞지는 않았습니다. 그래서 투표율, 마음의 변화, 다른 세대의 맞대응을 하나씩 바꿔 비교한 결과를 함께 실었습니다.",["scripts/assembly_counterfactual.py","results/assembly_counterfactual.json"]),
("src2",8,2,"judge","출처 원문과 같을까?","예: 1곳은 원문 못 찾음","기사로 옮겨 적은 수치를 선관위, 조사기관, 방송사 자료와 대조했습니다. 고칠 값은 없었습니다. 2024년 비례대표 출구조사는 방송사 원문을 찾지 못해 기사 출처로 남겼습니다.",["data/raw/web/web_values.csv","docs/persona_review_assembly_2028.md"]),
("hyp",8,3,"judge","20·30대 여론이 바뀌었나?","아직 답할 수 없음","한국갤럽 11월과 12월 자료를 견주었습니다. 20·30대 여성의 여당 지지가 줄어든 듯하지만, 여러 집단을 함께 비교한 점을 반영하면 우연일 가능성을 지울 수 없었습니다. 확인된 결과가 아니라 가설로만 실었습니다.",["data/assembly/gallup_monthly_party_2026.csv"]),
("s2",9,1,"work","시나리오 2 계산하기","40·50대 자영업자의 이탈",f"40·50대 자영업자 수에 나이별 투표율을 곱해 투표자를 구했습니다. 그중 10%가 여당에서 야당으로 옮긴다고 놓으면 야당 지역구가 {s2a}~{s2b}석 늘어납니다. 10%는 가정한 크기입니다.",["scripts/assembly_scenarios23.py","data/assembly/self_employed_202608.csv","data/assembly/gallup_groups_2026.csv"]),
("s3",9,2,"work","시나리오 3 계산하기","전북·전남의 여당 부진",f"민주당 투표자가 기권하거나 국민의힘이 아닌 다른 후보로 옮긴다고 놓았습니다. 20%가 옮겨도 당선 정당이 바뀌는 곳은 20곳 가운데 {lost}곳입니다. 2026년 지방선거 결과도 함께 살폈습니다.",["scripts/assembly_scenarios23.py","data/assembly/honam_2026_governor.csv","data/assembly/honam_2026_mayor.csv"]),
("q3",10,1,"judge","자영업자가 정말 떠났을까?","2024년과 견주면 뚜렷하지 않음",f"한국갤럽에서 자영업자의 민주당 지지는 2026년 4월 이후 크게 내려갔지만, 2024년 총선 직전과는 비슷했습니다. 총선 직전부터의 변화만 넣으면 야당은 {s24}석쯤만 늘어납니다. 40·50대 자영업자만 따로 센 자료는 찾지 못했습니다.",["data/assembly/gallup_groups_2026.csv","results/assembly_scenarios23.json"]),
("q4",10,2,"judge","가상 한국인으로도 같을까?",f"예: 많아야 {pgap:.1f}석 차이","선거구의 나이 구성을 NVIDIA 가상 한국인으로 바꾸어 다시 계산했습니다. 결과가 비슷한 것은 가상 한국인을 공식 통계에 맞추어 만들었기 때문입니다. 내용을 전하는 데는 도움이 되지만, 예측의 정확도를 높이는 효과는 기대하기 어렵습니다.",["results/assembly_scenarios23.json","data/persona/persona_examples.csv"]),
("rv2",11,2,"work","가상 독자 다시 점검","11가지를 고침","세 시나리오를 넣은 페이지를 독자 6명이 읽는다고 가정하고 다시 점검했습니다. 가정한 크기를 여론조사에서 본 값처럼 적은 곳과, 자영업자의 표가 더 무거운 것처럼 읽히는 결론을 고쳤습니다. 실제 독자에게 물은 조사는 아닙니다.",["docs/persona_review_scenarios3.md"]),
("pub",12,2,"out","공개하기","페이지·코드·자료 모두","결과 페이지 두 개와 코드, 원본 자료를 저장소에 올렸습니다. 여론조사나 당선 예측이 아니라 조건을 정한 계산이라는 안내를 맨 위에 두었습니다. 확실하지 않다고 나온 확인 세 가지도 숨기지 않고 결론에 적었습니다.",["frame_v0.html","assembly_2028.html"])]
G = [("src","rev"),("src","cnt"),("src","age"),("rev","frm"),("cnt","frm"),("cnt","ben"),("age","ben"),("age","bas"),("frm","q1"),("bas","q2"),("q1","fix"),("q2","add"),("add","sea"),("fix","chk"),("ben","chk"),("sea","chk"),("sea","cf"),("chk","src2"),("cf","hyp"),("src2","s2"),("src2","s3"),("s2","q3"),("s2","q4"),("s3","q4"),("q3","rv2"),("q4","rv2"),("hyp","rv2"),("rv2","pub")]
LAB = {"q1>fix": "아니오", "q2>add": "예", "chk>src2": "예", "src2>s3": "예", "q4>rv2": "예", "hyp>rv2": "한계로 적음"}
KIND = {"data": "자료", "work": "작업", "judge": "확인", "out": "공개"}
cards = "".join(f'<button class="nd {k}" id="n-{i}" data-i="{j}" style="grid-row:{r};grid-column:{c}"><small>{j+1}. {KIND[k]}</small><b>{ti}</b><span>{su}</span></button>' for j, (i, r, c, k, ti, su, de, fi) in enumerate(N))
SRC = {"weidkadf/elected28": "elected28 정리 자료 (GitHub)", "OhmyNews": "오마이뉴스 선거구 지도 (GitHub)", "data.go.kr": "중앙선거관리위원회 (공공데이터포털)", "huggingface.co": "NVIDIA (Hugging Face)"}
def srcname(u): return next((v for k, v in SRC.items() if k in u), u.split("/")[2])
nolic = sum(m["이용 조건"] == "명시 없음" for m in M)
raw = "".join(f'<tr><td><a href="{m["파일"]}">{m["내용"]}</a></td><td>{m["출처"] if not m["출처"].startswith("http") else "<a href=%s>%s</a>" % (chr(34)+m["출처"].split(" ")[0]+chr(34), srcname(m["출처"]))}</td><td>{m["이용 조건"]}</td><td class="n">{int(m["바이트"])/1024:,.0f}KB</td></tr>' for m in M if "audit_v0" not in m["파일"])
html = f"""<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><title>연구 절차 흐름도</title>
<meta name="description" content="사후층화 표 v1과 총선 시나리오를 만든 {len(N)}단계 연구 절차를 움직이는 흐름도로 보여 준다">{FONT}<style>{CSS}
.stage{{position:relative;margin-top:14px}}.gr{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:44px 34px;position:relative}}#ed{{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;overflow:visible}}
.nd{{position:relative;z-index:1;text-align:left;background:#fff;border:2px solid var(--rule);border-radius:12px;padding:11px 15px;color:var(--text);min-height:96px;display:block;width:100%;transition:border-color .35s,background .35s}}.nd small{{display:block;color:var(--muted);font-size:13.5px}}.nd b{{display:block;font-size:17px;line-height:1.35;word-break:keep-all}}.nd span{{display:block;font-size:15px;margin-top:2px;word-break:keep-all}}
.nd.on{{border-color:#0b7a4b}}.nd.data.on,.nd.out.on{{background:#1b2230;border-color:#1b2230;color:#fff}}.nd.data.on small,.nd.out.on small{{color:#c9d0db}}.nd.judge{{border-style:dashed;border-radius:30px;padding-left:22px}}.nd.judge.on{{background:#fff8e8;border-color:#9a5b00}}.nd.cur{{box-shadow:0 0 0 4px #f0a020}}
.cap{{position:sticky;bottom:0;z-index:3;background:#fff;border:1px solid var(--rule);border-radius:12px;padding:12px 16px;margin-top:18px;box-shadow:0 -6px 18px rgba(27,34,48,.09)}}.cap p{{margin:.2em 0;min-height:3.5em}}.cap .f{{font-size:14px}}.cap .f a{{margin-right:12px;overflow-wrap:anywhere}}.ctr{{display:flex;flex-wrap:wrap;gap:8px;align-items:center}}.ctr input{{flex:1 1 140px;accent-color:#1b2230;min-width:100px}}
@media(max-width:720px){{.gr{{grid-template-columns:1fr;gap:26px;padding:0 6px}}.nd{{grid-row:auto!important;grid-column:1!important;min-height:0}}.cap p{{font-size:15px;line-height:1.6;min-height:6.4em}}}}
body.cap-mode header p,body.cap-mode header .links,body.cap-mode .ctr,body.cap-mode .cap .f,body.cap-mode .after,body.cap-mode footer{{display:none}}body.cap-mode .cap{{position:static}}body.cap-mode *{{transition:none!important}}
</style></head><body><header><div class="wrap"><div class="byline">여론조사 보정 연구실</div><h1>연구는 이런 순서로 진행했습니다</h1><p class="byline">글 · 안상선 ((주)M-Robo 대표) · AI 보조 제작 · 2026-12-30 (2026-12-31 고침)</p>
<p>사후층화 표를 고치고 총선 시나리오 세 가지를 계산하기까지의 {len(N)}단계입니다. 재생을 누르면 한 단계씩 나아가고, 상자를 누르면 그 단계로 바로 갑니다. 점선 상자는 계산이 맞는지 멈춰 서서 확인한 곳입니다. 답이 "아니오"나 "확실하지 않음"인 곳도 그대로 적었습니다.</p>
<div class="links"><a href="frame_v0.html">사후층화 표</a><a href="assembly_2028.html">총선 시나리오</a><a href="docs/process_flow.gif">움직이는 그림(GIF)</a><a href="docs/process_flow.mp4">영상(MP4)</a></div></div></header>
<section><div class="wrap"><div class="stage"><div class="gr" id="gr"><svg id="ed" aria-hidden="true"></svg>{cards}</div></div>
<div class="cap"><b id="ct"></b><p id="cd" aria-live="polite"></p><div class="f" id="cf"></div><div class="ctr"><button class="chip" id="play">멈춤</button><button class="chip" id="prev">이전</button><button class="chip" id="next">다음</button><input type="range" id="rg" min="0" max="{len(N)-1}" step="1" value="0" aria-label="단계"></div></div></div></section>
<section class="after"><div class="wrap"><h2>쓴 자료는 모두 저장소에 있습니다</h2><p>원본 파일과 가공한 파일을 함께 두었습니다. <code>python scripts/verify_data.py</code>를 실행하면 원본에서 가공 자료를 다시 만들어 저장된 값과 같은지 확인합니다.</p>
<div class="tw"><table><thead><tr><th>자료</th><th>출처</th><th>이용 조건</th><th class="n">크기</th></tr></thead><tbody>{raw}</tbody></table></div>
<p>NVIDIA 원자료는 약 2GB로 저장소에 넣기에 너무 커서, 100만 행을 센 집계표와 그때 쓴 코드를 넣었습니다. 이해를 돕기 위해 차례대로 그렸지만 실제로는 함께 진행한 단계도 있고, 14번부터 21번까지는 처음 공개한 뒤에 더한 확인과 작업입니다. 휴대전화에서는 갈라지는 길을 번호 순서대로 한 줄로 보여 줍니다.</p><p>이용 조건이 "명시 없음"인 자료가 {nolic}건 있습니다. 다시 쓰려면 원래 만든 곳에 먼저 확인하세요.</p></div></section>
<script>var N={json.dumps([[n[0], n[4], n[6], n[7]] for n in N], ensure_ascii=False)},G={json.dumps(G)},LB={json.dumps(LAB, ensure_ascii=False)};
"""+r"""
(function(){'use strict';var fol=false,$=function(i){return document.getElementById(i)},NS='http://www.w3.org/2000/svg',cur=0,play=!matchMedia('(prefers-reduced-motion:reduce)').matches&&innerWidth>720,t0=0,DUR=3800,MOVE=900,E=[],ix={};N.forEach(function(n,i){ix[n[0]]=i});
function mk(t,a){var e=document.createElementNS(NS,t);for(var k in a)e.setAttribute(k,a[k]);return e}
function lay(){var s=$('ed'),b=$('gr').getBoundingClientRect(),nar=innerWidth<=720;s.innerHTML='';s.setAttribute('viewBox','0 0 '+b.width+' '+b.height);var L=nar?N.slice(1).map(function(n,i){return[N[i][0],n[0]]}):G;
 E=L.map(function(g){var a=$('n-'+g[0]).getBoundingClientRect(),c=$('n-'+g[1]).getBoundingClientRect(),same=Math.abs(a.left-c.left)<4,ax=a.left-b.left+a.width/2,ay=a.bottom-b.top,cx=c.left-b.left+c.width/2,cy=c.top-b.top-7,my=cy-15,d;
  if(!same){cx+=(ax<cx?-1:1)*Math.min(46,c.width*.2);if(g[0]!=='src')ax+=(cx>ax?1:-1)*Math.min(46,a.width*.2);d='M'+ax+' '+ay+'V'+my+'H'+cx+'V'+cy}else d='M'+ax+' '+ay+'V'+cy;
  var o={a:ix[g[0]],b:ix[g[1]]};o.bg=mk('path',{d:d,fill:'none',stroke:'#d5dbe5','stroke-width':2.5});o.p=mk('path',{d:d,fill:'none',stroke:'#0b7a4b','stroke-width':3.5,'stroke-linejoin':'round'});o.h=mk('path',{d:'M'+(cx-6)+' '+(cy-2)+'L'+(cx+6)+' '+(cy-2)+'L'+cx+' '+(cy+7)+'Z',fill:'#d5dbe5'});o.c=mk('circle',{r:7,fill:'#f0a020',stroke:'#fff','stroke-width':2});
  s.appendChild(o.bg);s.appendChild(o.p);s.appendChild(o.h);s.appendChild(o.c);o.n=o.p.getTotalLength();o.p.style.strokeDasharray=o.n;var l=LB[g[0]+'>'+g[1]];if(l){var x=mk('text',{x:ax+10,y:ay+(cy-ay)/2+6,'font-size':15,'font-weight':700,fill:'#9a5b00'});x.textContent=l;s.appendChild(x);o.t=x}return o})}
function paint(q){N.forEach(function(n,i){var e=$('n-'+n[0]),arrive=i<cur||(i===cur&&(q>=1||cur===0));e.className=e.className.replace(/ (on|cur)/g,'')+(arrive?' on':'')+(i===cur?' cur':'')});
 E.forEach(function(o){var k=o.b<cur?1:o.b===cur?q:0;o.p.style.strokeDashoffset=o.n*(1-k);o.p.style.opacity=k>0?1:0;o.h.setAttribute('fill',k>=1?'#0b7a4b':'#d5dbe5');if(o.t)o.t.style.opacity=k>0?1:0;var mv=o.b===cur&&q<1&&cur>0;o.c.style.display=mv?'':'none';if(mv){var p=o.p.getPointAtLength(o.n*k);o.c.setAttribute('cx',p.x);o.c.setAttribute('cy',p.y)}})}
function text(){var n=N[cur];$('ct').textContent=(cur+1)+'. '+n[1];$('cd').textContent=n[2];$('cf').innerHTML=n[3].map(function(f){return'<a href="'+f+'">'+f+'</a>'}).join('');$('rg').value=cur}
function go(i,now){cur=(i+N.length)%N.length;t0=now==null?performance.now():now;text();if(fol&&innerWidth<=720){var r=$('n-'+N[cur][0]).getBoundingClientRect();scrollBy({top:r.top-innerHeight*.22,behavior:'smooth'})}fol=play}
function btn(){$('play').textContent=play?'멈춤':'재생'}
var ease=function(x){return x<.5?2*x*x:1-Math.pow(-2*x+2,2)/2},man=false;
function tick(now){if(!man){var el=now-t0;if(play&&el>DUR&&!(cur===N.length-1&&el<DUR*1.6))go(cur+1,now),el=0;paint(matchMedia('(prefers-reduced-motion:reduce)').matches?1:ease(Math.min(1,Math.max(0,el/MOVE))))}requestAnimationFrame(tick)}
window.__seek=function(i,q){man=true;cur=i;text();paint(ease(q))};
N.forEach(function(n,i){$('n-'+n[0]).addEventListener('click',function(){play=false;btn();fol=true;go(i)})});$('play').addEventListener('click',function(){play=!play;fol=true;btn();if(play&&cur===N.length-1)go(0);else t0=performance.now()});$('prev').addEventListener('click',function(){play=false;btn();fol=true;go(cur-1)});$('next').addEventListener('click',function(){play=false;btn();fol=true;go(cur+1)});$('rg').addEventListener('input',function(){play=false;btn();fol=true;go(+this.value)});
new ResizeObserver(lay).observe($('gr'));if(document.fonts)document.fonts.ready.then(lay);lay();btn();go(0);requestAnimationFrame(tick)})();
</script></body></html>"""
(ROOT/"process.html").write_text(html, encoding="utf-8"); print("process.html", len(html.encode())//1024, "KB")
