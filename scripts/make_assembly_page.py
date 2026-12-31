"""results/assembly_scenario.json 으로 assembly_2028.html 을 만든다. 사용: python scripts/make_assembly_page.py"""
import csv, json
from pathlib import Path
from statistics import NormalDist
from page_common import ROOT, CSS, FONT, benefit_html
import assembly_sections23 as A23
J = json.loads((ROOT/"results/assembly_scenario.json").read_text(encoding="utf-8")); R = J["results"]; Q = J["results_persona"]; P = J["polls"]; lam = J["lambda_"]["여론조사 비율"]
G24, GP = "2024년 득표", "2026년 12월 여론"; DN = ["2020년 총선 수준", "+10%p", "2025년 대선 수준"]; ALL, POL = "전부 야당", "여론조사 비율"
g = lambda s, d, l=ALL: R[f"{s}|{d}|{l}"]; dem = lambda x: x["district"].get("더불어민주당", 0); ppp = lambda x: x["district"].get("국민의힘", 0)
cur = J["curve"][f"{G24}|{ALL}"]; x_major = next(c[0] for c in cur if c[4] >= 128); x_tot = next(c[0] for c in cur if c[4]+c[6] >= 151); x_dem = next(c[0] for c in cur if c[3]+c[5] < 151)
LB = {"없음": "그대로 (67.0%)", DN[0]: "20대 +6.3%p, 30대 +2.0%p", DN[1]: "20대·30대 모두 +10%p", DN[2]: "20대 +22.1%p, 30대 +19.9%p"}
def rowset(s):
    h = ""
    for d in ["없음"]+DN:
        for l in ([ALL] if d == "없음" else [ALL, POL]):
            x = g(s, d, l); o, r = x["opp_p10_50_90"], x["rul_p10_50_90"]; t = x["total"]
            h += f'<tr><td>{"상승 없음" if d=="없음" else d}<br><span class="small">{LB[d]}</span></td><td>{"" if d=="없음" else ("전부 야당" if l==ALL else f"{lam*100:.0f}%만 야당")}</td><td class="n">{x["added"]/1e4:,.0f}만</td><td class="n"><b>{dem(x)}</b> : <b>{ppp(x)}</b></td><td class="n">{dem(Q[f"{s}|{d}|{l}"])} : {ppp(Q[f"{s}|{d}|{l}"])}</td><td class="n">{r[0]}~{r[2]} : {o[0]}~{o[2]}</td><td class="n">{x["pr"].get("민주당",0)} : {x["pr"].get("국민의힘",0)}</td><td class="n">{t.get("민주당",0)} : {t.get("국민의힘",0)}</td></tr>'
    return h
TH = '<thead><tr><th>20·30대 투표율</th><th>늘어난 표의 행방</th><th class="n">늘어난 표</th><th class="n">지역구 254석<br>민주 : 국힘</th><th class="n">가상 한국인<br>연령 구성으로</th><th class="n">지역 오차를 넣은 범위<br>여당 쪽 : 야당</th><th class="n">비례 46석<br>민주 : 국힘</th><th class="n">합계 300석<br>민주 : 국힘</th></tr></thead>'
PN = ["국민의힘", "민주당", "조국혁신당", "개혁신당", "자유통일당", "녹색정의당", "새로운미래"]
def prrows():
    h = ""
    for s in (G24, GP):
        for d in ["없음"]+DN:
            x = g(s, d); o = J["pr_with_threshold"][f"{s}|{d}|{ALL}"]
            h += f'<tr><td>{"2024년 득표" if s==G24 else "12월 여론"}</td><td>{"상승 없음" if d=="없음" else d}</td>'+"".join(f'<td class="n">{x["pr"].get(p,0)}</td>' for p in PN)+f'<td class="n">{o.get("국민의힘",0)} : {o.get("민주당",0)} : {o.get("조국혁신당",0)} : {o.get("개혁신당",0)}</td></tr>'
    return h
mxd = max(abs(ppp(R[k])-ppp(Q[k])) for k in R if not k.startswith("12월"))
DS = J["districts"]; i = next(k for k, d in enumerate(DS) if d[1] == "광진구을"); d = DS[i]; inc = d[8]*(d[9]+d[10])*.10
gap = d[3]-d[5]; need = 100*gap/(d[8]*(d[9]+d[10]))
npoll = len(P["national_polls"]); m = P["national_mean"]
pollrows = "".join(f'<tr><td>{x[0]}</td><td>{x[2][5:]}~{x[3][5:]}</td><td>{x[4]}</td><td class="n">{x[5]:,}</td><td class="n">{x[6]}</td><td class="n">{x[7]}</td><td class="n">{x[8]}</td><td class="n">{x[9]}</td><td class="n">{x[11]}</td><td class="n">{x[12]}</td></tr>' for x in sorted(P["national_polls"], key=lambda x: x[3], reverse=True))
ypoll = "".join(f'<tr><td>{k}</td>'+"".join(f'<td class="n">{v[a][0]} : {v[a][1]}</td>' for a in ("20대", "30대"))+f'<td class="n">{100*sum(v[a][1]/(sum(v[a])) for a in v)/2:.0f}%</td></tr>' for k, v in P["young"].items())
H = J["results_pop2028"]; DG = J["demography"]; GD = J["gender20"]; PC = lambda k: f'{dem(R[k])} : {ppp(R[k])}</td><td class="n">{dem(H[k])} : {ppp(H[k])}'
poprows = "".join(f'<tr><td>{x if x!="없음" else "상승 없음"}</td><td class="n">{PC(f"{G24}|{x}|{ALL}")}</td><td class="n">{PC(f"{GP}|{x}|{ALL}")}</td></tr>' for x in DN)
gr = lambda s, u, k: GD["rows"][f"{s}|{u}|{k}"]
genrows = "".join(f'<tr><td>{k}</td><td class="n">{gr(G24,20,k)["added"]/1e4:.0f}만</td><td class="n">{"야당" if gr(G24,20,k)["net_opp"]>0 else "여당"} +{abs(gr(G24,20,k)["net_opp"])/1e4:.1f}만</td><td class="n">{gr(G24,20,k)["dem"]} : {gr(G24,20,k)["ppp"]}</td><td class="n">{gr(GP,20,k)["dem"]} : {gr(GP,20,k)["ppp"]}</td></tr>' for k in ("20대 남성만", "20대 여성만", "남녀 똑같이"))
K = json.loads((ROOT/"results/assembly_counterfactual.json").read_text(encoding="utf-8")); CF = K["counterfactual"]; BT = K["backtest"]; SH = K["shock_pp"]; b1, b2 = BT["2020→2024"], BT["2024→2025"]; L67 = f"{K['lam']:.2f}"
CR_ = [("base","아무 일도 없음","비교 기준"),("shock2025","투표율: 2025년만큼 오름",f"20대 +{SH['2025'][0]}%p, 30대 +{SH['2025'][1]}%p"),("shock2017","투표율: 2017년만큼 오름",f"20대 +{SH['2017'][0]}%p, 30대 +{SH['2017'][1]}%p"),("shock2017_back","2017년만큼 + 다른 세대의 맞대응",f"40·50대도 +{K['back'][0]*100:.0f}%p, 그중 야당 {K['back'][1]*100:.0f}%로 가정"),("conv2","마음의 변화 2%","투표율은 그대로, 이미 투표하던 20·30대의 2%가 여당에서 야당으로"),("conv5","마음의 변화 5%","같은 방식으로 5%"),("shock2017_conv5","2017년만큼 + 마음의 변화 5%","두 경로가 함께")]
def cfrow(k, n, d):
    h = f'<tr><td>{n}<br><span class="small">{d}</span></td>'
    for s in (G24, GP):
        x, b = CF[s][k], CF[s]["base"]; dv = round(x["mean"]-b["mean"]); h += f'<td class="n"><b>{x["mean"]:.0f}</b><br><span class="small">{x["p10"]}~{x["p90"]}</span></td><td class="n">{"기준" if k=="base" else ("+%d" % dv if dv > 0 else "거의 0" if dv == 0 else dv)}<span class="cfb"><i style="width:{max(0,min(100,100*(x["mean"]-b["mean"])/16)):.0f}%"></i></span></td>'
    return h+"</tr>"
cfrows = "".join(cfrow(*x) for x in CR_); cp = CF[GP]
GM = list(csv.DictReader(open(ROOT/"data/assembly/gallup_monthly_party_2026.csv", encoding="utf-8"))); GN = list(dict.fromkeys(r["집단"] for r in GM)); GK = {(r["집단"], r["월"]): r for r in GM}
def gmrow(k):
    a, b = GK[(k, "11월")], GK[(k, "12월")]; n, m = int(a["사례수"]), int(b["사례수"]); h = ""
    for c in ("민주당", "국민의힘", "무당층"):
        p, q = int(a[c])/100, int(b[c])/100; e = 1.96*(p*(1-p)/n+q*(1-q)/m)**.5; t = f"{a[c]} → {b[c]}"
        h += f'<td class="n">{"<b>"+t+"</b>" if abs(q-p) > e else t}<br><span class="small">{100*(q-p):+.0f} (±{100*e:.0f})</span></td>'
    return f'<tr><td>{k}<br><span class="small">{n}명, {m}명</span></td>{h}</tr>'
gmrows = "".join(gmrow(k) for k in GN)
# 여러 칸을 한꺼번에 볼 때의 기준(본페로니): 칸 수만큼 유의수준을 나눈다
GZ = []
for k in GN:
    a, b = GK[(k, "11월")], GK[(k, "12월")]
    for c in ("민주당", "국민의힘", "무당층"):
        p, q = int(a[c])/100, int(b[c])/100; s = (p*(1-p)/int(a["사례수"])+q*(1-q)/int(b["사례수"]))**.5; GZ.append((abs(q-p)/s, s, k, c))
zb = NormalDist().inv_cdf(1-.025/len(GZ)); n1 = sum(z > 1.96 for z, *_ in GZ); n2 = sum(z > zb for z, *_ in GZ); sf = next(s for _, s, k, c in GZ if (k, c) == ("여성 18~29세", "민주당"))
W1, W2 = (sum(int(GK[(k, m)]["사례수"]) for k in ("여성 18~29세", "여성 30대")) for m in ("11월", "12월")); pw = 196*(.35*.65/W1+.25*.75/W2)**.5  # 두 집단 모두 35 → 25
assert all((GK[(k, "11월")]["민주당"], GK[(k, "12월")]["민주당"]) == ("35", "25") for k in ("여성 18~29세", "여성 30대"))
assert n2 == 0 and n1 == 4, "가설 점검 문장을 다시 쓸 것"
# 사람 수로 견주기: 마음을 바꾼 2%와 2017년만큼 더 투표한 사람
TY = {r["구분"]: float(r["값"])/100 for r in csv.DictReader(open(ROOT/"data/assembly/turnout_young.csv", encoding="utf-8-sig")) if str(r["항목"]) == "2024"}
nconv = .02*sum(x[8]*(x[9]*TY["20대"]+x[10]*TY["30대"]) for x in DS)/1e4; nshock = sum(x[8]*(x[9]*SH["2017"][0]+x[10]*SH["2017"][1]) for x in DS)/1e6
maps = json.loads((ROOT/"data/assembly/map_paths.json").read_text())
CR = R[f"12월 여론·전화면접만|없음|{ALL}"]; AR = R[f"12월 여론·ARS만|없음|{ALL}"]
dv10 = [(lambda q: sum(q)/2)([g(s, DN[1])["opp_p10_50_90"][1]-g(s, "없음")["opp_p10_50_90"][1] for s in (G24, GP)])]
data = dict(se=A23.K["self_employed_voters"], ph=A23.K["pr_honam"], D=DS, M=maps, S=J["swing_logit"], lam=lam, sp=J["pr_split"], pr=J["pr2024"], prv=J["pr_valid"], b24=J["two_bloc_2024"])
html = f"""<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>다음 총선 의석을 움직일 세 가지 시나리오</title>
<meta name="description" content="2024년 총선 개표 원본에서 출발해, 20·30대 투표율 상승, 40·50대 자영업자의 이탈, 전북·전남의 여당 부진이 254개 선거구와 비례 46석을 어떻게 바꾸는지 계산한 조건부 시나리오">
<meta name="citation_title" content="다음 총선 의석을 움직일 세 가지 시나리오"><meta name="citation_author" content="안상선"><meta name="citation_publication_date" content="2026/12/30">
{FONT}<style>{CSS}
.lab{{background:var(--panel);border:1px solid var(--rule);border-radius:14px;padding:18px}}.ctl{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:16px 24px;margin-top:14px}}.ctl label{{display:block;font-size:14.5px;font-weight:500}}.ctl output{{float:right;font-variant-numeric:tabular-nums}}.ctl input{{width:100%;accent-color:#1b2230;height:28px}}
{A23.CSS23}
.toc{{margin:.4em 0;padding-left:1.2em}}.toc li{{margin:4px 0}}details>summary{{cursor:pointer}}
.seat{{position:relative;margin:26px 0 8px}}.seat .bar{{height:38px}}.seat .bar i{{font-style:normal;color:#fff;font-size:14px;font-weight:700;display:flex;align-items:center;justify-content:center;overflow:hidden;transition:width .2s}}.seat .mid{{position:absolute;left:50.33%;top:-18px;bottom:-4px;border-left:2px dashed #1b2230;font-size:12.5px;padding-left:5px;line-height:1.1}}
.maps{{display:grid;grid-template-columns:1.05fr 1fr;gap:16px;align-items:start;margin-top:14px}}.maps figure{{margin:0}}.maps figcaption{{font-size:14px;color:var(--muted)}}.maps svg{{width:100%;height:auto;display:block}}.maps path{{stroke:#fff;stroke-width:.7;cursor:pointer}}.maps path.fl{{stroke:#1b2230;stroke-width:1.5}}.maps path.sel{{stroke:#f0a020;stroke-width:3.5}}
#info{{min-height:86px;margin-top:10px;background:#fff;border:1px solid var(--rule);border-radius:10px;padding:10px 14px;font-size:15px}}.sum{{font-size:17px;margin:.8em 0 0}}.tools{{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:10px 0}}
@media(max-width:760px){{.ctl{{grid-template-columns:1fr}}.maps{{grid-template-columns:1fr}}}}
.cfb{{display:block;height:7px;background:#fff;border-radius:4px;margin-top:5px;min-width:56px;overflow:hidden}}.cfb i{{display:block;height:100%;background:#cf3a3a}}@media(max-width:640px){{.cfb{{display:none}}table.nar{{font-size:13.5px}}.cft tr{{display:grid;grid-template-columns:repeat(4,1fr)}}.cft td:first-child,.cft th[rowspan]{{grid-column:1/-1;width:auto!important;border-bottom:0;padding-bottom:0!important}}.cft th[colspan]{{grid-column:span 2}}.nar th,.nar td{{padding:7px 4px}}.nar caption{{white-space:normal}}.nar td:first-child{{width:38%}}.nar .small{{font-size:12.5px}}}}
</style></head><body>
<header><div class="wrap"><div class="byline">여론조사 보정 연구실</div>
<h1>다음 총선 의석을 움직일 세 가지 시나리오</h1>
<p class="byline">글 · 안상선 ((주)M-Robo 대표) · AI 보조 제작 · 2026-12-30 (2026-12-31 고침)</p>
<p>다음 국회의원 선거(2028년 4월 예정)에서 의석을 움직일 만한 변화 세 가지를 따로 계산했습니다. 20·30대가 더 투표하는 경우, 40·50대 자영업자가 여당을 떠나는 경우, 민주당의 텃밭인 전북·전남에서 여당의 지지와 투표가 부진한 경우입니다. 254개 선거구마다 2024년 개표 결과 위에 달라진 표를 얹었습니다. 지금 여당은 더불어민주당이고, 야당으로는 국민의힘과 개혁신당을 셉니다.</p>
<div class="scope"><b>읽기 전에.</b> "만약 이렇다면"을 계산한 결과입니다. 여론조사가 아니고 당선 예측도 아닙니다. 왜 그런 변화가 생기는지, 정말 생길지를 밝힌 연구도 아닙니다. 2028년의 후보, 선거구 경계, 여론은 아직 정해지지 않았습니다.</div>
<div class="three"><ol>
<li><b>시나리오 1. 20·30대가 더 투표한다.</b> 투표율이 10%p 오르고 늘어난 약 137만 표의 {lam*100:.0f}%가 야당으로 가면 야당 지역구가 {round(A23.CM[G24]["1"]["opp_mean"]-A23.CM[G24]["기준"]["opp_mean"])}~{round(A23.CM[GP]["1"]["opp_mean"]-A23.CM[GP]["기준"]["opp_mean"])}석 늘어납니다. 전부 야당으로 가는 가장 큰 경우에는 {dv10[0]:.0f}석쯤입니다. <a href="#result">자세히</a></li>
<li><b>시나리오 2. 40·50대 자영업자가 떠난다.</b> 이들 투표자의 10%, 약 {A23.S2[G24]["10% 이탈"]["moved"]/1e4:.0f}만 명만 야당으로 옮겨도 야당 지역구가 {round(A23.S2[G24]["10% 이탈"]["opp_mean"]-A23.S2[G24]["기준"]["opp_mean"])}~{round(A23.S2[GP]["10% 이탈"]["opp_mean"]-A23.S2[GP]["기준"]["opp_mean"])}석 늘어납니다. 새로 투표하는 표보다 마음을 바꾼 표가 의석을 더 움직이기 때문입니다. 다만 2024년 총선 직전과 견주면 자영업자의 여당 지지는 아직 크게 줄지 않았습니다. <a href="#s2">자세히</a></li>
<li><b>시나리오 3. 전북·전남에서 여당이 부진하다.</b> 민주당 투표자의 20%가 떠나도 20곳 가운데 1곳만 바뀌고, 그 의석은 국민의힘이 아니라 다른 후보에게 갑니다. 강한 무소속 후보가 나올 때가 더 큰 변수입니다. <a href="#s3">자세히</a></li>
<li><b>비례대표는 어느 경우에나 거의 움직이지 않습니다.</b> 전국 득표율로 나누기 때문입니다. 20·30대 투표율이 2025년 대선만큼 올라도 국민의힘이 {g(G24,"없음")["pr"]["국민의힘"]}석에서 {g(G24,DN[2])["pr"]["국민의힘"]}석이 되는 정도입니다.</li></ol></div>
<details><summary>이 페이지의 차례</summary><ul class="toc"><li><a href="#three">세 시나리오를 나란히</a></li><li><a href="#two">실제 자료와 NVIDIA 가상 한국인</a></li><li><a href="#lab">직접 움직여 보기</a></li><li>시나리오 1: <a href="#result">20·30대가 더 투표한다면</a> · <a href="#cf">하나씩 켜고 끄기</a> · <a href="#bt">과거 선거로 시험</a> · <a href="#who">누가 더 나오나</a> · <a href="#hyp">여론은 바뀌었나</a></li><li>시나리오 2: <a href="#s2">40·50대 자영업자</a></li><li>시나리오 3: <a href="#s3">전북·전남</a></li><li>공통: <a href="#how">계산 따라가기</a> · <a href="#district">선거구별 결과</a> · <a href="#pr">비례대표</a> · <a href="#persona">가상 한국인</a> · <a href="#limit">어디까지 믿을 수 있나</a></li></ul></details>
<div class="links"><a href="results/assembly_districts.csv">시나리오 1 선거구별 CSV</a><a href="results/assembly_scenario.json">시나리오 1 결과 JSON</a><a href="results/assembly_scenarios23.json">시나리오 2·3 결과 JSON</a><a href="frame_v0.html">사후층화 표</a><a href="process.html">연구 절차 흐름도</a><a href="X1_poll_reweighting.html">여론조사 보정 해설</a></div>
</div></header>
{A23.compare_html(nconv, CF[G24]["conv2"]["mean"]-CF[G24]["base"]["mean"], CF[GP]["conv2"]["mean"]-CF[GP]["base"]["mean"])}
{A23.two_html()}
<section id="lab"><div class="wrap"><h2>직접 움직여 보기</h2>
<p>시나리오와 출발점을 고르고 막대를 움직이면 의석과 지도가 바로 바뀝니다. 고른 시나리오만 계산에 들어갑니다. 지도의 색은 이긴 정당이고 막대 아래 색 설명과 같습니다. 검은 테두리는 2024년과 당선 정당이 달라진 선거구입니다.</p>
<div class="lab"><div class="chips" role="group" aria-label="시나리오"><button class="chip" data-c="1" aria-pressed="true">1. 20·30대 투표</button><button class="chip" data-c="2" aria-pressed="false">2. 40·50대 자영업자</button><button class="chip" data-c="3" aria-pressed="false">3. 전북·전남</button><button class="chip" data-c="0" aria-pressed="false">셋 모두</button></div>
<div class="chips" role="group" aria-label="출발점"><button class="chip" data-s="0" aria-pressed="true">2024년 득표에서 출발</button><button class="chip" data-s="1" aria-pressed="false">2026년 12월 여론에서 출발</button></div>
<div id="p1"><div class="chips" role="group" aria-label="투표율 상승 예시"><button class="chip" data-p="0,0">상승 없음</button><button class="chip" data-p="6.3,2">2020년 총선 수준</button><button class="chip" data-p="10,10">+10%p</button><button class="chip" data-p="22.1,19.9">2025년 대선 수준</button></div>
<div class="chips" role="group" aria-label="연령 구성 자료"><button class="chip" data-g="0" aria-pressed="true">주민등록 인구 (2023년 말)</button><button class="chip" data-g="1" aria-pressed="false">NVIDIA 가상 한국인</button><button class="chip" data-g="2" aria-pressed="false">2028년 4월 추정 인구</button></div>
<div class="ctl"><label>20대 이하 투표율 상승<output id="o20"></output><input type="range" id="d20" min="0" max="30" step="0.1" value="10"></label><label>30대 투표율 상승<output id="o30"></output><input type="range" id="d30" min="0" max="30" step="0.1" value="10"></label><label>늘어난 표 중 야당 몫<output id="ol"></output><input type="range" id="lam" min="50" max="100" step="1" value="{lam*100:.0f}"></label></div></div>
<div class="ctl" id="p2" hidden><label>여당을 떠나는 40·50대 자영업 투표자<output id="oc"></output><input type="range" id="cc" min="0" max="40" step="1" value="10"></label><label>떠난 사람 중 야당으로 가는 몫 (나머지는 기권)<output id="oe"></output><input type="range" id="ce" min="0" max="100" step="5" value="100"></label></div>
<div class="ctl" id="p3" hidden><label>민주당 투표자의 기권 (유권자 가운데)<output id="ot"></output><input type="range" id="ct" min="0" max="20" step="1" value="10"></label><label>남은 민주당 투표자 중 다른 후보로 옮기는 몫<output id="ox"></output><input type="range" id="cx" min="0" max="50" step="1" value="20"></label><label><input type="checkbox" id="gj" style="width:auto;height:auto"> 광주 8곳도 넣기</label></div>
<p class="sum" id="sum" aria-live="polite"></p>
<div class="seat"><div class="mid">과반 151</div><div class="bar" id="seat"></div></div><div class="legend" id="leg"></div>
<div class="maps"><figure><svg id="m1" viewBox="0 0 900 950" role="img" aria-label="전국 254개 선거구 지도"></svg><figcaption>전국. 진할수록 표 차이가 큽니다.</figcaption></figure><figure><svg id="m2" viewBox="205 64 258 250" role="img" aria-label="수도권 선거구 확대 지도"></svg><figcaption>수도권 확대</figcaption><div id="info">지도에서 선거구를 누르면 표 계산이 나옵니다.</div></figure></div></div>
</div></section>

<section id="result"><div class="wrap"><span class="sn">시나리오 1</span><h2>20·30대가 더 투표한다면</h2>
<div class="scope"><b>이 절의 결론.</b> 투표율보다 어느 여론에서 출발하느냐가 의석을 더 바꿉니다. 2024년 득표에서 출발하면 투표율이 10%p 오르고 늘어난 표가 전부 야당으로 가도 지역구 1당은 민주당입니다({dem(g(G24,DN[1]))} : {ppp(g(G24,DN[1]))}). 12월 여론에서 출발하면 투표율이 오르기 전부터 국민의힘이 앞섭니다({dem(g(GP,"없음"))} : {ppp(g(GP,"없음"))}).</div>
<p>2026년 12월 대학가 시국선언이 이어지면서, 20·30대가 더 투표하면 의석이 어떻게 바뀌느냐는 물음에서 시작한 계산입니다. 늘어난 표는 그 선거구의 야당 1위 후보에게 더했습니다.</p>
<p>투표율 상승 폭은 실제 있었던 값으로 잡았습니다. 2024년 총선에서 20대는 52.4%, 30대는 55.1%가 투표했습니다. 2020년 총선에서는 20대 58.7%, 30대 57.1%였고, 2025년 대선에서는 두 연령대 모두 75% 안팎이었습니다.</p>
<p>늘어난 표의 행방은 두 가지로 놓았습니다. "전부 야당"은 가장 크게 잡은 경우이고, "{lam*100:.0f}%만 야당"은 12월 여론조사 세 건에서 20·30대가 민주당과 국민의힘을 고른 비율입니다. 더 투표한 20·30대 가운데 여당을 찍는 사람도 있으므로, 두 번째가 현실에서 일어나기 더 쉬운 경우입니다.</p>
<div class="tw"><table><caption>2024년 득표에서 출발 (투표율만 바뀔 때)</caption>{TH}<tbody>{rowset(G24)}</tbody></table></div>
<div class="tw"><table><caption>2026년 12월 여론에서 출발 (지지 이동까지 겹칠 때)</caption>{TH}<tbody>{rowset(GP)}</tbody></table></div>
<p class="how">읽는 법: 두 표 모두 위에서 아래로 갈수록 투표율이 더 오르는 경우입니다. "161 : 90"은 민주당 161석, 국민의힘 90석이라는 뜻입니다. "지역 오차를 넣은 범위"는 다른 열과 달리 여당 쪽 전체와 야당 전체를 셉니다.</p>
<p>선거구의 연령 구성은 두 자료로 각각 계산했습니다. 주민등록 인구를 본값으로 두고, NVIDIA 가상 한국인을 시군구별로 센 값을 옆에 적었습니다. 두 계산의 지역구 의석은 최대 {mxd}석 차이였습니다. 가상 한국인을 공식 통계에 맞추어 만들었으니 비슷하게 나온 것이며, 결과가 더 정확해졌다는 뜻은 아닙니다.</p>
<p>2024년 득표에서 출발해 {lam*100:.0f}%만 야당으로 가면, 투표율이 2025년 대선만큼 올라도 민주당이 {dem(g(G24,DN[2],POL))} : {ppp(g(G24,DN[2],POL))}로 앞섭니다. 반대로 12월 여론에서 출발하면 투표율이 그대로여도 이미 {ppp(g(GP,"없음"))-ppp(g(G24,"없음"))}석이 국민의힘으로 넘어갑니다. 이 차이는 2024년 4월 총선 뒤 2년 8개월 동안 모든 세대의 지지가 바뀐 몫입니다. <b>시국선언의 효과로 읽으면 안 됩니다.</b></p>
<p>다만 12월 여론이라는 출발점은 조사 방식에 따라 크게 흔들립니다. 투표율 상승이 없을 때, 전화면접 조사만 쓰면 {dem(CR)} : {ppp(CR)}로 민주당이 앞서고 자동응답(ARS) 조사만 쓰면 {dem(AR)} : {ppp(AR)}로 국민의힘이 크게 앞섭니다.</p>
<p class="small">"지역 오차를 넣은 범위"는 선거구마다 후보와 지역 사정으로 생기는 흔들림을 4,000번 섞어 가운데 80%를 적은 것입니다. 여당 쪽에는 진보당 등을, 야당에는 개혁신당을 포함합니다. 2024년에는 민주당이 근소하게 이긴 곳이 많아, 흔들림을 넣으면 가운데 값이 국민의힘 쪽으로 옮겨 갑니다. 전국 여론이 통째로 바뀌는 불확실성은 들어 있지 않습니다.</p>
</div></section>

{A23.s2_html()}
{A23.s3_html()}
<section id="cf"><div class="wrap"><span class="sn">시나리오 1 더 따져 보기</span><h2>무엇이 의석을 움직이나 — 하나씩 켜고 끄기</h2>
<div class="scope"><b>이 절의 결론.</b> 한 사람이 의석에 주는 힘은 새로 투표할 때보다 마음을 바꿀 때 더 큽니다. 몇 명이 그렇게 할지는 가정한 값이므로, 표의 의석을 예측으로 옮겨 쓰면 안 됩니다.</div>
<p><a href="#result">시나리오 1의 표</a>는 투표율 한 가지만 바꾼 결과입니다. 실제로 사회가 크게 흔들리면 세 가지가 함께 움직일 수 있습니다. 20·30대가 더 투표하고, 이미 투표하던 사람이 마음을 바꾸고, 다른 세대도 맞서 더 투표합니다. 다른 조건은 그대로 두고 하나씩만 바꿔, 일어나지 않았을 때와 비교했습니다. 이런 비교를 반사실 분석이라고 합니다.</p>
<p>투표율이 오르는 폭도 다시 잡았습니다. 총선과 대선은 원래 투표율이 다르므로 대선끼리 비교하고, 전체 투표율이 오른 만큼을 뺐습니다. 탄핵 뒤인 2017년에는 20대가 {SH['2017'][0]}%p, 계엄 뒤인 2025년에는 {SH['2025'][0]}%p 더 올랐습니다. 앞에서 쓴 "2025년 대선 수준"의 22%p는 대부분 총선과 대선의 차이입니다.</p>
<div class="tw"><table class="nar cft"><caption>야당 지역구 의석 (254석 가운데, 늘어난 표의 {K['lam']*100:.0f}%가 야당일 때)</caption><thead><tr><th rowspan="2">바꾼 조건</th><th class="n" colspan="2">2024년 득표에서 출발</th><th class="n" colspan="2">12월 여론에서 출발</th></tr><tr><th class="n">의석</th><th class="n">변화</th><th class="n">의석</th><th class="n">변화</th></tr></thead><tbody>{cfrows}</tbody></table></div>
<p class="how">읽는 법: "변화"는 첫 줄(아무 일도 없음)과 견준 의석 차이입니다. 출발점이 달라도 변화 폭은 비슷합니다.</p>
<p>12월 여론에서 출발하면, 2017년만큼 투표율이 올라도 야당은 약 {cp['shock2017']['mean']-cp['base']['mean']:.0f}석 늘어납니다. 40·50대가 3%p 더 나오면 그 효과는 거의 사라집니다. 반면 이미 투표하던 20·30대의 5%만 마음을 바꿔도 약 {cp['conv5']['mean']-cp['base']['mean']:.0f}석이 움직입니다. 새로 나온 표는 여당과 야당으로 나뉘어 서로 지우지만, 마음을 바꾼 표는 한쪽에서 빠지고 다른 쪽에 더해져 차이를 두 배로 바꾸기 때문입니다.</p>
<p>사람 수로 견주면 더 분명합니다. 마음을 바꾼 2%는 전국에서 약 {nconv:.0f}만 명이고, 2017년만큼 투표율이 오를 때 새로 나오는 사람은 약 {nshock:.0f}만 명입니다. 사람 수는 {nshock/nconv:.0f}분의 1쯤인데 움직이는 의석은 비슷하거나 조금 많습니다({cp["conv2"]["mean"]-cp["base"]["mean"]:.0f}석과 {cp["shock2017"]["mean"]-cp["base"]["mean"]:.0f}석, 12월 여론에서 출발할 때).</p>
<p class="small">의석은 선거구별 흔들림을 4,000번 섞은 평균이고 작은 글씨는 가운데 80% 범위입니다. 그래서 흔들림을 넣지 않은 시나리오 1의 표와 몇 석 다릅니다. 마음의 변화 2%·5%와 맞대응 3%p는 크기를 비교하려고 정한 가정이며 관측한 값이 아닙니다.</p>
</div></section>

<section id="bt"><div class="wrap"><span class="sn">시나리오 1 더 따져 보기</span><h2>과거 선거를 맞힐 수 있었나</h2>
<div class="scope"><b>이 절의 결론.</b> 확실하지 않습니다. 20·30대 투표율을 넣어도 과거 선거의 지역별 결과를 더 잘 맞힌다고 말할 근거가 부족합니다.</div>
<p>같은 계산을 이미 끝난 선거에 써 보았습니다. 앞 선거의 지역별 득표에서 출발해 뒤 선거의 지역별 야당 득표율을 맞히는 시험입니다. 전국 득표율은 정답을 알려 주고, 지역마다 다른 정도를 맞히는지만 보았습니다. 시군구와 선거구가 겹치는 곳끼리 묶은 {K['groups']}곳 가운데 무소속 등이 많이 얻은 곳을 뺀 결과입니다.</p>
<p class="small">읽는 법: 오차 {b1['uniform']:.2f}은 지역마다 예측한 야당 득표율이 실제와 대략 {b1['uniform']:.0f}%p쯤 달랐다는 뜻입니다. "95% 범위"는 지역을 4,000번 다시 뽑아 계산했을 때 차이가 대부분 들어가는 폭입니다. 이 폭에 0이 들어 있으면 나아졌다고도 나빠졌다고도 말하기 어렵습니다.</p>
<div class="tw"><table class="nar"><caption>지역별 야당 득표율을 맞힌 오차 (%p, 작을수록 좋음)</caption><thead><tr><th>시험</th><th class="n">전국 변화만</th><th class="n">20·30대<br>투표율까지</th><th class="n">차이<br>(95% 범위)</th></tr></thead><tbody>
<tr><td>2020년 총선 → 2024년 총선<br><span class="small">20대 투표율 {b1['delta'][0]}%p, 30대 {b1['delta'][1]}%p · {b1['n']}곳</span></td><td class="n">{b1['uniform']:.2f}</td><td class="n">{b1['with_youth'][L67]:.2f}</td><td class="n">{b1['diff']:+.2f}<br><span class="small">{b1['diff_ci95'][0]:+.2f} ~ {b1['diff_ci95'][1]:+.2f}</span></td></tr>
<tr><td>2024년 총선 → 2025년 대선<br><span class="small">20대 투표율 +{b2['delta'][0]}%p, 30대 +{b2['delta'][1]}%p · {b2['n']}곳</span></td><td class="n">{b2['uniform']:.2f}</td><td class="n">{b2['with_youth'][L67]:.2f}</td><td class="n">{b2['diff']:+.2f}<br><span class="small">{b2['diff_ci95'][0]:+.2f} ~ {b2['diff_ci95'][1]:+.2f}</span></td></tr></tbody></table></div>
<p><b>투표율을 넣는다고 확실히 더 잘 맞지는 않았습니다.</b> 2025년에는 오차가 조금 줄었지만 95% 범위에 0이 들어 있어 우연일 가능성을 지울 수 없습니다. 2024년에는 도움이 되지 않았습니다.</p>
<p><b>투표율보다 마음의 변화를 의심할 까닭도 나왔습니다.</b> 20·30대가 10%p 더 많은 지역은 전국 변화를 뺀 뒤에도 야당 득표율이 2024년에 {b1['young_slope'][0]*10:.1f}%p(±{b1['young_slope'][1]*19.6:.1f}), 2025년에 {b2['young_slope'][0]*10:.1f}%p(±{b2['young_slope'][1]*19.6:.1f}) 더 올랐습니다. 20·30대 투표율은 2024년에 내렸고 2025년에 올랐는데도 움직인 방향이 같습니다. 투표율이 주된 원인이라면 방향이 반대였어야 합니다. 다만 후보와 정당 구성이 바뀐 영향도 섞여 있어, 마음의 변화 때문이라고 단정할 수는 없습니다.</p>
<p><b>늘어난 표 가운데 야당 몫도 이 시험으로는 정하지 못했습니다.</b> 2025년 시험에서 야당 몫을 50%로 놓으면 오차가 {b2['with_youth']['0.50']:.2f}%p, 100%로 놓으면 {b2['with_youth']['1.00']:.2f}%p로 큰 차이가 없습니다. 2025년 대선 출구조사에서 김문수·이준석 후보의 몫은 20대 이하 약 55%, 30대 약 50%였으므로, "전부 야당"은 가장 큰 경우로 읽어야 합니다.</p>
<p class="small">지역 단위 자료라 개인이 왜 그렇게 투표했는지는 알 수 없습니다. 총선과 대선은 후보 구성이 다르고, 연령 구성은 세 선거 모두 2023년 말 인구를 썼습니다. <a href="results/assembly_counterfactual.json">시험 결과 JSON</a> · <a href="data/assembly/backtest_groups.csv">지역별 자료 CSV</a></p>
</div></section>

<section id="how"><div class="wrap"><h2>한 선거구로 따라가는 계산</h2>
<p>시나리오 1의 계산입니다. 시나리오 2는 40·50대 자영업 투표자에게, 시나리오 3은 전북·전남의 민주당 투표자에게 같은 방식을 씁니다.</p>
<p>서울 광진구을 선거구를 예로 듭니다. 2024년에 민주당 {d[3]:,}표, 국민의힘 {d[5]:,}표로 차이는 {gap:,}표였습니다.</p>
<div class="ex"><p>① 유권자 {d[8]:,}명 가운데 20대 이하가 {d[9]*100:.1f}%, 30대가 {d[10]*100:.1f}%입니다. 합하면 약 {d[8]*(d[9]+d[10]):,.0f}명입니다.</p><p>② 이들의 투표율이 10%p 오르면 새로 나오는 표는 {d[8]*(d[9]+d[10]):,.0f} × 0.10 = 약 {inc:,.0f}표입니다.</p><p>③ 전부 국민의힘으로 가면 {d[5]:,} + {inc:,.0f} = {d[5]+inc:,.0f}표가 되어 민주당 {d[3]:,}표를 넘습니다.</p><p>④ 거꾸로 풀면, 이 선거구가 뒤집히는 데 필요한 상승 폭은 {gap:,} ÷ {d[8]*(d[9]+d[10]):,.0f} = {need:.1f}%p입니다.</p></div>
<p>늘어난 표의 {lam*100:.0f}%만 야당으로 가면 나머지 {100-lam*100:.0f}%는 여당에 더해지므로, 차이를 줄이는 표는 {lam*100:.0f} − {100-lam*100:.0f} = {200*lam-100:.0f}%뿐입니다. 필요한 상승 폭이 약 3배로 늘어나는 까닭입니다.</p>
</div></section>

<section id="district"><div class="wrap"><h2>선거구별 결과</h2>
<p><a href="#lab">직접 움직여 보기</a>에서 고른 시나리오와 조건이 그대로 적용됩니다. 마지막 열은 당선 정당이 바뀌는 데 필요한 크기입니다. 시나리오 1은 20대와 30대 투표율이 똑같이 오를 폭, 시나리오 2는 40·50대 자영업 투표자가 야당으로 옮길 비율, 시나리오 3은 민주당 투표자가 다른 후보로 옮길 비율입니다.</p>
<div class="tools"><label>시도 <select id="sd"></select></label><label>찾기 <input type="search" id="q" placeholder="선거구 이름" size="12"></label><label><input type="checkbox" id="only"> 2024년과 달라진 곳만</label></div>
<p class="small" id="cnt"></p><div class="tw"><table id="tb"></table></div><button class="chip" id="more">모두 보기</button>
</div></section>

<section id="pr"><div class="wrap"><h2>비례대표 46석</h2>
<p>늘어난 표를 정당 투표에도 똑같이 더했습니다. 야당 몫은 2024년 출구조사에서 20·30대가 고른 비율대로 국민의힘 {100-J['pr_split']['opp_reform']*100:.0f}%, 개혁신당 {J['pr_split']['opp_reform']*100:.0f}%로 나눴습니다.</p>
<p>2024년과 규칙이 하나 달라졌습니다. 득표율 3%를 넘어야 의석을 주던 조항이 2026년 1월 29일 헌법재판소의 위헌 결정으로 효력을 잃었습니다. 그래서 본값은 3% 기준 없이 계산했고, 예전 규칙의 값을 마지막 열에 함께 적었습니다. 예전 규칙으로 2024년 득표를 넣으면 실제 결과인 18 : 14 : 12 : 2가 그대로 나옵니다.</p>
<div class="tw"><table><caption>늘어난 표가 전부 야당으로 갈 때</caption><thead><tr><th>출발점</th><th>투표율</th>{"".join(f'<th class="n">{p}</th>' for p in PN)}<th class="n">3% 기준이 있다면<br>국힘 : 민주 : 조국 : 개혁</th></tr></thead><tbody>{prrows()}</tbody></table></div>
<p class="how">읽는 법: 한 줄의 숫자를 모두 더하면 46석입니다. 마지막 열은 3% 기준을 되살렸을 때의 네 정당 의석입니다. 시나리오 2와 3의 비례 의석은 <a href="#three">나란히 놓은 표</a> 아래와 <a href="#s3">시나리오 3</a>에 있습니다.</p>
<p>국민의힘과 민주당이 2024년처럼 비례용 정당을 따로 낸다고 보았습니다. 따로 내지 않으면 지역구를 많이 얻은 정당의 비례 의석이 크게 줄어듭니다. 국회가 선거법을 고치면 이 표는 다시 계산해야 합니다.</p>
</div></section>
{benefit_html()}
<section id="who"><div class="wrap"><span class="sn">시나리오 1 더 따져 보기</span><h2>누가 더 나오느냐에 따라 달라집니다</h2>
<h3>2028년에는 20·30대가 줄어듭니다</h3>
<p>모든 계산은 2023년 말 인구로 했습니다. 선거가 열리는 2028년 4월까지 나이를 옮기면 유권자 가운데 20·30대는 {DG['share2030_2023']}%에서 {DG['share2030_2028']}%로 줄어듭니다. 투표율이 똑같이 10%p 올라도 늘어나는 표는 {abs(DG['added_change_pct'][f"{G24}|{DN[1]}|{ALL}"]):.0f}% 적습니다. 2024년 득표에서 출발할 때 국민의힘이 지역구 과반에 닿는 데 필요한 상승 폭도 {DG['majority_rise']['pop2023']}%p에서 {DG['majority_rise']['pop2028']}%p로 커집니다.</p>
<div class="tw"><table><caption>늘어난 표가 전부 야당으로 갈 때, 지역구 민주 : 국힘</caption><thead><tr><th rowspan="2">20·30대 투표율</th><th class="n" colspan="2">2024년 득표에서 출발</th><th class="n" colspan="2">12월 여론에서 출발</th></tr><tr><th class="n">2023년 인구</th><th class="n">2028년 인구</th><th class="n">2023년 인구</th><th class="n">2028년 인구</th></tr></thead><tbody>{poprows}</tbody></table></div>
<p class="how">읽는 법: 같은 줄에서 2023년 인구와 2028년 인구를 견줍니다. 두 값이 가까울수록 인구 변화의 영향이 작습니다.</p>
<h3>20대 남성과 여성은 방향이 다릅니다</h3>
<p>한국갤럽 12월 조사에서 20대 남성은 국민의힘 39%, 민주당 15%였고 20대 여성은 민주당 25%, 국민의힘 20%였습니다. 이 비율대로 늘어난 표를 나누면 야당 몫은 남성 {GD['opp_share_m']*100:.0f}%, 여성 {GD['opp_share_f']*100:.0f}%입니다. 20대 투표율만 20%p 올려 보았습니다.</p>
<div class="tw"><table><thead><tr><th>투표율이 오른 쪽</th><th class="n">늘어난 표</th><th class="n">표 차이로 남는 몫</th><th class="n">2024년 득표에서<br>민주 : 국힘</th><th class="n">12월 여론에서<br>민주 : 국힘</th></tr></thead><tbody>{genrows}</tbody></table></div>
<p class="how">읽는 법: "표 차이로 남는 몫"은 늘어난 표에서 서로 지워진 표를 뺀 값입니다. "야당 +33만"이면 야당이 여당보다 33만 표를 더 얻었다는 뜻입니다.</p>
<p>남성만 더 나오면 야당에, 여성만 더 나오면 여당에 조금 유리합니다. 20%p라는 큰 폭인데도 움직이는 의석이 몇 석에 그치는 까닭은 늘어난 표가 양쪽으로 나뉘어 서로 지우기 때문입니다. 지지 정당이 없다는 20대가 40%를 넘으므로 실제 투표에서는 비율이 달라질 수 있습니다.</p>
</div></section>
<section id="hyp"><div class="wrap"><span class="sn">시나리오 1 더 따져 보기</span><h2>이미 여당에 비판적인 20·30대에게도 효과가 있을까</h2>
<div class="scope"><b>이 절의 결론.</b> 아직 답할 수 없습니다. 20·30대 여성의 여당 지지가 줄어든 듯한 신호는 있지만, 우연일 가능성과 다른 원인을 가려내지 못했습니다.</div>
<p>"20·30대는 원래 여당에 호의적이지 않으니 시국선언이 나와도 달라질 것이 없다"는 가설을 세워 볼 수 있습니다. 한국갤럽이 여러 주의 조사를 합쳐 낸 11월과 12월 자료로 살펴보았습니다.</p>
<div class="tw"><table class="nar"><caption>정당 지지도, 11월 → 12월 (%). 작은 글씨는 변화 폭과 95% 오차, 굵은 글씨는 그 값만 볼 때 변화가 오차보다 큰 경우</caption><thead><tr><th>집단</th><th class="n">민주당</th><th class="n">국민의힘</th><th class="n">지지 정당<br>없음</th></tr></thead><tbody>{gmrows}</tbody></table></div>
<p><b>20대 남성에게는 가설이 맞을 만합니다.</b> 민주당 지지가 이미 15% 안팎이라 더 떠날 표가 거의 없습니다. <b>20·30대 여성에게는 맞지 않을 수 있습니다.</b> 11월에 35%였던 민주당 지지가 12월에는 25%였습니다. 같은 기간 20대 여성은 지지 정당이 없다는 응답이, 30대 여성은 국민의힘 지지가 늘었지만, 두 변화 모두 오차와 거의 같은 크기입니다.</p>
<p><b>굵은 글씨도 확실한 변화는 아닙니다.</b> 표에는 변화 값이 {len(GZ)}개 있습니다. 이렇게 많이 비교하면 실제로는 변화가 없어도 한두 개는 우연히 굵게 나올 수 있습니다. {len(GZ)}개를 함께 본다고 기준을 높이면 20대 여성의 민주당 지지는 ±{100*sf*zb:.0f}%p 넘게 바뀌어야 하고, 굵은 값 {n1}개 가운데 이 기준을 넘는 것은 없습니다. 20대와 30대 여성을 합치면 민주당 지지 하락은 더 뚜렷해집니다(10%p, ±{pw:.0f}). 하지만 결과를 본 뒤에 묶은 것이라 확인된 결과로 치지 않았습니다.</p>
<p>여당을 떠난다고 곧 야당을 지지하는 것도 아닙니다. 12월 셋째 주 조사에서 18~29세의 국민의힘 지지는 29%였지만, 다음 총선에서 정부를 견제하도록 야당이 많이 당선돼야 한다는 응답은 53%였습니다. 여당이 많이 당선돼야 한다는 응답은 23%였습니다.</p>
<div class="ex"><p><b>고친 가설.</b> 시국선언은 20대 남성의 여당 지지를 더 낮추기 어렵다. 효과가 있다면 20·30대 여성의 이탈과, 지지 정당이 없는 사람들의 견제 투표에서 나타난다.</p><p><b>아직 확인하지 않은 가설입니다.</b> 위 자료를 보고 만든 가설이라 같은 자료로는 확인할 수 없습니다. 새로 나올 월간 통합 자료에서 20·30대 여성의 민주당 지지가 11월 수준으로 돌아가거나 20대 남성의 지지가 뚜렷이 더 내려가면, 이 가설은 틀린 것으로 봅니다.</p></div>
<p>이 자료만으로 시국선언 때문에 지지가 움직였다고 말할 수는 없습니다. 12월 자료에는 시국선언이 쏟아지기 전인 1~10일의 조사가 들어 있고, 같은 때에 장관 인선 논란과 대법원장 탄핵소추가 있었습니다. 같은 사람에게 선언 전과 후에 거듭 물은 조사가 있어야 가릴 수 있습니다.</p>
<p class="small">오차는 응답자 수로 단순하게 계산했고 가중치의 영향은 넣지 않았습니다. 가중치까지 넣으면 오차는 더 커집니다. 18~29세 줄은 바로 아래 남성·여성 줄을 합친 값이라 서로 독립이 아닙니다. 셋째 주 조사의 18~29세는 142명으로 오차가 최대 ±8%p입니다. 한국갤럽은 주간 조사의 연령별 수치를 매주 단순히 비교하지 말고 월간 통합 자료를 보라고 권합니다. <a href="data/assembly/gallup_monthly_party_2026.csv">자료 CSV</a></p>
</div></section>
<section id="limit"><div class="wrap"><h2>어디까지 믿을 수 있나</h2><ul>
<li><b>세 시나리오의 크기는 서로 견줄 만한 값이 아닙니다.</b> 투표율 10%p와 자영업자 10%는 일어날 가능성이 다릅니다. 어느 쪽이 더 일어나기 쉬운지는 계산하지 않았습니다.</li>
<li><b>40·50대 자영업자만 조사한 자료가 아닙니다.</b> 자영업자 전체와 40·50대 전체의 지지도를 따로 보고 짐작한 것입니다.</li>
<li><b>원인과 결과를 밝힌 것이 아닙니다.</b> 시국선언의 효과를 재려면 선언이 있었던 대학 주변과 비슷한 다른 지역의 전후 변화를 비교해야 합니다. 2028년 총선은 아직 치러지지 않아 지금은 잴 수 없습니다.</li>
<li><b>시국선언도 한 방향이 아닙니다.</b> 12월 시국선언은 대부분 대법원장 탄핵소추를 비판하는 내용이지만, 탄핵에 찬성하는 대학생 선언도 있었습니다. 투표율이 실제로 오를지는 아직 근거가 없습니다.</li>
<li><b>정당 지지도는 득표가 아닙니다.</b> 12월 여론 출발점은 정당 지지도의 변화를 모든 선거구에 똑같이 적용했습니다. 지지 정당이 없다는 응답({m['all']['무당층']:.0f}%)은 뺐습니다.</li>
<li><b>모든 선거구에서 상승 폭이 같다고 보았습니다.</b> 대학가와 농촌의 차이는 들어 있지 않습니다.</li>
<li><b>후보가 달라집니다.</b> 2024년에 민주당 후보가 없던 9곳은 진보당 등 다른 후보를 여당 쪽으로 놓았습니다. 2026년 6월 재보궐선거 결과는 반영하지 않았습니다.</li></ul>
<details><summary>출발점에 쓴 12월 여론조사 {npoll}건 보기</summary><div class="tw"><table><caption>중앙선거여론조사심의위원회 등록 조사, 2026-12-11 이후. 단위 %</caption><thead><tr><th>기관</th><th>기간</th><th>방식</th><th class="n">표본</th><th class="n">민주</th><th class="n">국힘</th><th class="n">조국</th><th class="n">개혁</th><th class="n">없음</th><th class="n">등록번호</th></tr></thead><tbody>{pollrows}</tbody></table></div>
<p class="small">같은 기관·같은 방식은 먼저 평균하고 기관끼리 다시 평균했습니다. 평균: 민주 {m['all']['민주']}, 국힘 {m['all']['국힘']}, 조국 {m['all']['조국']}, 개혁 {m['all']['개혁']}. 질문지와 응답률 등 자세한 내용은 중앙선거여론조사심의위원회 홈페이지에서 등록번호로 확인할 수 있습니다.</p></details>
<details><summary>20·30대 야당 몫 {lam*100:.0f}%의 근거</summary><div class="tw"><table><thead><tr><th>조사</th><th class="n">20대 민주 : 국힘</th><th class="n">30대 민주 : 국힘</th><th class="n">국힘 몫</th></tr></thead><tbody>{ypoll}</tbody></table></div></details>
</div></section>
<!-- lab-kg:body --><!-- /lab-kg:body -->
<footer><div class="wrap"><h3>자료와 출처</h3><ul>
<li>2024년 총선 개표: 중앙선거관리위원회 <a href="https://www.data.go.kr/data/15025527/fileData.do">국회의원선거 개표결과</a> (공공데이터포털, 126,901행을 선거구로 합산)</li>
<li>투표율: <a href="https://www.index.go.kr/unity/potal/eNara/sub/showStblGams3.do?stts_cd=426801&amp;idx_cd=4268&amp;freq=U&amp;period=N">국가지표체계 선거별 투표율</a>, 중앙선거관리위원회 <a href="https://nec.go.kr/site/nec/ex/bbs/View.do?cbIdx=1090&amp;bcIdx=236463">제22대 국회의원선거 투표율 분석</a></li>
<li>과거 선거 시험: 중앙선거관리위원회 제21대 총선·제21대 대선 개표결과(<a href="https://github.com/weidkadf/elected28">elected28</a> 사본), 대선 연령별 투표율은 중앙선거관리위원회 투표율 분석(<a href="https://www.nec.go.kr/site/nec/ex/bbs/View.do?cbIdx=1090&amp;bcIdx=136483">2012·2017년</a>, <a href="https://www.nec.go.kr/site/nec/ex/bbs/View.do?cbIdx=1129&amp;bcIdx=188987">2022년</a>, <a href="https://www.nec.go.kr/site/nec/ex/bbs/View.do?cbIdx=1090&amp;bcIdx=297614">2025년</a>), 2025년 출구조사는 방송3사 공동조사(<a href="https://news.sbs.co.kr/news/endPage.do?news_id=N1008124974">SBS 2025-06-03</a>)</li>
<li>선거구 연령: 행정안전부 주민등록 인구(KOSIS, 2023년 말 읍면동·5세별)를 제22대 선거구 구역으로 합산. 2028년 인구는 2019년 말과 2023년 말을 비교해 나이대별로 남은 비율을 구한 뒤 옮긴 추정치이며, 선거구 사이의 이사는 반영하지 않음</li>
<li>비례 득표: 중앙선거관리위원회 <a href="https://library.nec.go.kr/neweps/epdata/EP24/EBM2024/01/EBM0120240262/448/index.html">제22대 국회의원선거 총람</a> 448쪽, 연령별 출구조사: KBS가 개표방송에서 공개한 방송3사 공동조사를 전한 기사(글로 된 방송사 원문을 찾지 못했고, 30대 여성의 국민의미래·개혁신당·조국혁신당 값은 나무위키가 옮긴 KBS 값) <a href="https://www.hankyung.com/article/202404112706i">한국경제 2024-04-11</a>, <a href="https://www.polinews.co.kr/news/articleView.html?idxno=643704">폴리뉴스</a>, <a href="https://www.kmib.co.kr/article/view.asp?arcid=0019985550">국민일보</a></li>
<li>3% 조항 위헌: <a href="https://www.mt.co.kr/society/2026/01/29/2026012915504032527">머니투데이 2026-01-29</a></li>
<li>여론조사: 중앙선거여론조사심의위원회 등록 자료(<a href="https://github.com/weidkadf/elected28">elected28</a> 정리본), 한국갤럽 <a href="https://www.gallup.co.kr/gallupdb/reportContent.asp?seqNo=1680">2026년 월별·연간 통합</a>(<a href="https://www.gallup.co.kr/dir/GallupKoreaDaily/GallupKoreaDailyOpinion_Monthly_202612.pdf">집계표</a> 42~43쪽)과 <a href="https://www.gallup.co.kr/dir/GallupKoreaDaily/GallupKoreaDailyOpinion_687(20261218).pdf">제687호</a> 13~14쪽, <a href="http://www.realmeter.net/%EC%95%84%EC%8B%9C%EC%95%84%EA%B2%BD%EC%A0%9C-%EB%A6%AC%EC%96%BC%EB%AF%B8%ED%84%B0-12%EC%9B%94-4%EC%A3%BC-%EC%B0%A8-%EC%A0%95%EA%B8%B0%EC%A1%B0%EC%82%AC-%EC%A3%BC%EA%B0%84-%EB%8F%99%ED%96%A5/">리얼미터 12월 4주 차</a>, <a href="https://ksoi.org/83">KSOI 38차 정기조사</a> 보도자료 3쪽</li>
{A23.SRC23}<li>시국선언: <a href="https://www.khan.co.kr/article/202612131541001">경향신문 2026-12-13</a></li>
<li>선거구별 흔들림의 크기(로짓 표준편차 0.227): 2024년 총선과 2026년 시도지사 선거의 선거구별 변화에서 계산(elected28 선거구 자료)</li>
<li>선거구 경계: <a href="https://github.com/OhmyNews/2024_22_elec_map">오마이뉴스 22대 선거구 지도</a> · 가상 한국인: <a href="https://huggingface.co/datasets/nvidia/Nemotron-Personas-Korea">NVIDIA Nemotron-Personas-Korea</a> (CC BY 4.0)</li></ul>
<p>다시 만들기: <code>python scripts/assembly_scenario.py</code> → <code>python scripts/assembly_counterfactual.py</code> → <code>python scripts/assembly_scenarios23.py</code> → <code>python scripts/make_assembly_page.py</code></p></div></footer>
<script>var X={json.dumps(data, ensure_ascii=False, separators=(",", ":"))};
"""+r"""
(function(){'use strict';
var $=function(i){return document.getElementById(i)},D=X.D,N=D.length,st={g:0,s:0,a:10,b:10,l:Math.round(X.lam*100),sel:-1,all:false,c:1,m:10,e:100,t:10,x:20,gj:false};
var COL={'더불어민주당':'#2166c2','민주당':'#2166c2','국민의힘':'#cf3a3a','조국혁신당':'#5a86c9','개혁신당':'#e07b1f'},fm=function(x){return Math.round(x).toLocaleString('ko-KR')},ab={'서울특별시':'서울','부산광역시':'부산','대구광역시':'대구','인천광역시':'인천','광주광역시':'광주','대전광역시':'대전','울산광역시':'울산','세종특별자치시':'세종','경기도':'경기','강원특별자치도':'강원','충청북도':'충북','충청남도':'충남','전북특별자치도':'전북','전라남도':'전남','경상북도':'경북','경상남도':'경남','제주특별자치도':'제주'};
var nm=function(d){return ab[d[0]]+' '+d[1].replace('세종특별자치시','')};
function start(d,s){if(!s)return[d[3],d[5]];var t=d[3]+d[5],p=1/(1+Math.exp(-(Math.log(d[3]/d[5])+s)));return[t*p,t*(1-p)]}
function win(r,o,t){return o>r&&o>t?1:(r>t?0:2)}
var W0=D.map(function(d){return win(d[3],d[5],d[7])});
function pr(A,l,s,Z){var v={},f=1;for(var k in X.pr)v[k]=X.pr[k];var d=v['민주당']+v['조국혁신당'],c=v['국민의힘']+v['개혁신당'];
 if(s){var p=1/(1+Math.exp(-(Math.log(d/c)+s))),t=d+c;f=t*p/d;v['민주당']*=t*p/d;v['조국혁신당']*=t*p/d;v['국민의힘']*=t*(1-p)/c;v['개혁신당']*=t*(1-p)/c}
 var oR=X.sp.opp_reform,rJ=X.sp.ruling_jk;v['개혁신당']+=A*l*oR;v['국민의힘']+=A*l*(1-oR);v['조국혁신당']+=A*(1-l)*rJ;v['민주당']+=A*(1-l)*(1-rJ);
 var T=X.prv+A;if(Z){var L=Z.L,g=Z.g,k1=v['민주당']/(v['민주당']+v['조국혁신당']),k2=v['국민의힘']/(v['국민의힘']+v['개혁신당']);v['민주당']-=L*k1;v['조국혁신당']-=L*(1-k1);v['국민의힘']+=g*L*k2;v['개혁신당']+=g*L*(1-k2);T-=(1-g)*L;for(var a in Z.B){var h=X.ph[a][0]*f,j=X.ph[a][1]*f,w=h/(h+j),y=Z.x*(h-Z.B[a]*w);v['민주당']-=Z.B[a]*w+y;v['조국혁신당']+=y-Z.B[a]*(1-w);T-=Z.B[a]}}
 var q=0,s2={},L=0,lk={},raw={},out={},sm=0;for(k in v){s2[k]=v[k]/T;q+=s2[k]}for(k in s2){s2[k]/=q;lk[k]=Math.max(0,Math.round((300*s2[k]-(k==='개혁신당'?1:0))/2));L+=lk[k]}
 for(k in s2){raw[k]=46*lk[k]/L;out[k]=Math.floor(raw[k]);sm+=out[k]}Object.keys(raw).sort(function(a,b){return(raw[b]-out[b])-(raw[a]-out[a])}).slice(0,46-sm).forEach(function(k){out[k]++});return out}
var RG={'전북특별자치도':1,'전라남도':1,'광주광역시':2},OT='다른 후보';
function calc(){var s=st.s?X.S.all:0,l=st.l/100,A=0,R=[],seat={},fl=0,on=function(k){return st.c===0||st.c===k},n1=on(1)?1:0,cc=on(2)?st.m/100:0,ge=st.e/100,ht=on(3)?st.t/100:0,hx=on(3)?st.x/100:0,L=0,B={},mvd=0;D.forEach(function(d,i){var b=start(d,s),y=d[8]*d[[9,12,14][st.g]],z=d[8]*d[[10,13,15][st.g]],a=n1*(y*st.a/100+z*st.b/100),r=b[0]+(1-l)*a,o=b[1]+l*a,th=d[7],m=Math.min(X.se[i]*cc,r),q=0,v=0,rg=on(3)&&(RG[d[0]]===1||(RG[d[0]]===2&&st.gj));r-=m;o+=ge*m;L+=m;if(rg){q=Math.min(ht*d[8],r);r-=q;v=hx*r;r-=v;th+=v;B[d[0]]=(B[d[0]]||0)+q}var w=win(r,o,th),mv=a+m+q+v;A+=a;mvd+=mv;if(w!==W0[i])fl++;
  var pt=[d[2],d[4],d[6]||OT][w];seat[pt]=(seat[pt]||0)+1;R.push({r:r,o:o,th:th,a:mv,w:w,b:b,pt:pt,sz:st.c===1?y+z:st.c===2?X.se[i]:st.c===3?(rg?b[0]:0):mv,need:st.c===1?(l>.5?100*(b[0]-b[1])/((y+z)*(2*l-1)):null):st.c===2?100*(b[0]-b[1])/(X.se[i]*(1+ge)):st.c===3&&rg?100*(b[0]-d[7])/(2*b[0]):null})});return{A:A,L:L,B:B,g:ge,mv:mvd,R:R,seat:seat,pr:pr(A,l,s,{L:L,g:ge,B:B,x:hx}),fl:fl}}
window.__sc=function(o){var k={},q;for(q in o){k[q]=st[q];st[q]=o[q]}var c=calc();for(q in k)st[q]=k[q];return{seat:c.seat,pr:c.pr,mv:c.mv,fl:c.fl}};
window.__calc=function(s,a,b,l,g){var k=[st.s,st.a,st.b,st.l,st.c];st.c=1;st.g=g||0;st.s=s;st.a=a;st.b=b;st.l=l;var c=calc();st.s=k[0];st.a=k[1];st.b=k[2];st.l=k[3];st.c=k[4];st.g=0;return{seat:c.seat,pr:c.pr,A:c.A,fl:c.fl}};
var E=D.reduce(function(z,d){return z+d[8]},0),TV=D.reduce(function(z,d){return z+d[11]},0),NS='http://www.w3.org/2000/svg',PA=[[],[]];
['m1','m2'].forEach(function(id,j){D.forEach(function(d,i){PA[j][i]=null;if(!X.M[i]||(j&&['서울특별시','인천광역시','경기도'].indexOf(d[0])<0))return;var p=document.createElementNS(NS,'path');p.setAttribute('d',X.M[i]);if(j)p.style.strokeWidth='.35';var t=document.createElementNS(NS,'title');t.textContent=nm(d);p.appendChild(t);p.addEventListener('click',function(){st.sel=i;draw()});$(id).appendChild(p);PA[j][i]=p})});
function info(c){var i=st.sel;if(i<0)return;var d=D[i],x=c.R[i],m=x.o-x.r;$('info').innerHTML='<b>'+nm(d)+'</b><br>'+(st.s?'12월 여론 출발':'2024년')+': '+d[2]+' '+fm(x.b[0])+' · '+d[4]+' '+fm(x.b[1])+'<br>움직인 표 '+fm(x.a)+' → '+d[2]+' '+fm(x.r)+' · '+d[4]+' '+fm(x.o)+(x.w===2||x.th>d[7]?' · '+(d[6]||OT)+' '+fm(x.th):'')+'<br>'+(x.w===2?(d[6]||OT)+' 1위':(m>0?d[4]:d[2])+' 1위')+(x.w!==W0[i]?' <b>(2024년과 달라짐)</b>':'')}
function table(c){var sd=$('sd').value,q=$('q').value.replace(/\s/g,''),only=$('only').checked,L=[];D.forEach(function(d,i){if(sd&&d[0]!==sd)return;if(q&&nm(d).replace(/\s/g,'').indexOf(q)<0)return;if(only&&c.R[i].w===W0[i])return;if(st.c===3&&!c.R[i].sz)return;L.push(i)});
 var gp=function(i){var x=c.R[i],v=[x.r,x.o,x.th].sort(function(a,b){return b-a});return v[0]-v[1]};L.sort(function(a,b){return gp(a)-gp(b)});$('cnt').textContent=L.length+'곳, 계산 결과 1위와 2위의 차이가 작은 순서'+(st.c===3?' (시나리오 3이 적용되는 선거구만)':'');var S=st.all?L:L.slice(0,25);$('more').hidden=st.all||L.length<=25;
 var hd={1:['20·30대 비율','뒤집히는 상승 폭'],2:['40·50대<br>자영업 투표자','뒤집히는 이탈'],3:['민주당 표<br>(출발점)','지게 되는 이탈'],0:['움직인 표','']}[st.c];
 $('tb').innerHTML='<thead><tr><th>선거구</th><th class="n">출발점 표 차이</th><th class="n">'+hd[0]+'</th>'+(st.c?'<th class="n">움직인 표</th>':'')+'<th>계산 결과</th>'+(st.c?'<th class="n">'+hd[1]+'</th>':'')+'</tr></thead><tbody>'+S.map(function(i){var d=D[i],x=c.R[i],g=x.b[0]-x.b[1],nd=st.c===3?(x.need===null?'':x.need.toFixed(0)+'%'):g<=0?'이미 야당 우세':x.need===null?'뒤집히지 않음':st.c===2?(x.need>100?'100% 넘음':x.need.toFixed(0)+'%'):x.need>45?'45%p 넘음':x.need.toFixed(1)+'%p';return'<tr><td>'+nm(d)+'</td><td class="n">'+(g>0?d[2].replace('더불어',''):d[4])+' +'+fm(Math.abs(g))+'</td><td class="n">'+(st.c===1?((d[[9,12,14][st.g]]+d[[10,13,15][st.g]])*100).toFixed(1)+'%':fm(x.sz))+'</td>'+(st.c?'<td class="n">'+fm(x.a)+'</td>':'')+'<td><b style="color:'+(COL[x.pt]||'#4a5263')+'">'+x.pt+'</b> +'+fm(gp(i))+(x.w!==W0[i]?' · 달라짐':'')+'</td>'+(st.c?'<td class="n">'+nd+'</td>':'')+'</tr>'}).join('')+'</tbody>'}
function draw(){var c=calc();$('p1').hidden=st.c>1;$('p2').hidden=st.c!==2&&st.c!==0;$('p3').hidden=st.c!==3&&st.c!==0;$('oc').textContent=st.m+'%';$('oe').textContent=st.e+'%';$('ot').textContent='−'+st.t+'%p';$('ox').textContent=st.x+'%';document.querySelectorAll('[data-c]').forEach(function(b){b.setAttribute('aria-pressed',String(+b.dataset.c===st.c))});$('o20').textContent='+'+st.a.toFixed(1)+'%p';$('o30').textContent='+'+st.b.toFixed(1)+'%p';$('ol').textContent=st.l+'%';$('d20').value=st.a;$('d30').value=st.b;$('lam').value=st.l;
 var T={};for(var k in c.seat){var n=k==='더불어민주당'?'민주당':k;T[n]=(T[n]||0)+c.seat[k]}var dd=T['민주당']||0,pp=T['국민의힘']||0;for(k in c.pr)T[k]=(T[k]||0)+c.pr[k];
 var o=['민주당','조국혁신당'],mid=Object.keys(T).filter(function(k){return['민주당','조국혁신당','개혁신당','국민의힘'].indexOf(k)<0&&T[k]>0}),et=mid.reduce(function(z,k){return z+T[k]},0);
 var seg=[['민주당',T['민주당']||0,COL['민주당']],['조국혁신당',T['조국혁신당']||0,COL['조국혁신당']],['그 밖',et,'#6d7688'],['개혁신당',T['개혁신당']||0,COL['개혁신당']],['국민의힘',T['국민의힘']||0,COL['국민의힘']]];
 $('seat').innerHTML=seg.map(function(z){return'<i title="'+z[0]+' '+z[1]+'석" style="width:'+z[1]/3+'%;background:'+z[2]+'">'+(z[1]>=9?z[1]:'')+'</i>'}).join('');
 $('leg').innerHTML=seg.map(function(z){return'<span><i style="background:'+z[2]+'"></i>'+z[0]+' '+z[1]+'석</span>'}).join('');
 $('sum').innerHTML='지역구 <b>민주당 '+dd+' : 국민의힘 '+pp+'</b>. 전체 투표율 '+(100*(TV+c.A-(1-c.g)*c.L-Object.keys(c.B).reduce(function(z,k){return z+c.B[k]},0))/E).toFixed(1)+'%, 움직인 표 '+Math.round(c.mv/1e4)+'만, 2024년과 달라진 선거구 '+c.fl+'곳.';
 c.R.forEach(function(x,i){var t=x.r+x.o,m=Math.abs(x.o-x.r)/t,op=x.w===2?.8:.35+Math.min(.65,m*2.6);PA.forEach(function(P){var p=P[i];if(!p)return;p.setAttribute('fill',COL[x.pt]||'#6d7688');p.setAttribute('fill-opacity',op.toFixed(2));p.setAttribute('class',(x.w!==W0[i]?'fl ':'')+(i===st.sel?'sel':''));if(P===PA[1])p.style.strokeWidth=i===st.sel?'1.4':x.w!==W0[i]?'.8':'.35'})});
 document.querySelectorAll('[data-s]').forEach(function(b){b.setAttribute('aria-pressed',String(+b.dataset.s===st.s))});document.querySelectorAll('[data-g]').forEach(function(b){b.setAttribute('aria-pressed',String(+b.dataset.g===st.g))});document.querySelectorAll('[data-p]').forEach(function(b){b.setAttribute('aria-pressed',String(b.dataset.p===st.a+','+st.b))});info(c);table(c)}
document.querySelectorAll('[data-c]').forEach(function(b){b.addEventListener('click',function(){st.c=+b.dataset.c;st.all=false;draw()})});[['cc','m'],['ce','e'],['ct','t'],['cx','x']].forEach(function(z){$(z[0]).addEventListener('input',function(){st[z[1]]=+this.value;draw()})});$('gj').addEventListener('change',function(){st.gj=this.checked;draw()});
document.querySelectorAll('[data-s]').forEach(function(b){b.addEventListener('click',function(){st.s=+b.dataset.s;draw()})});document.querySelectorAll('[data-g]').forEach(function(b){b.addEventListener('click',function(){st.g=+b.dataset.g;draw()})});document.querySelectorAll('[data-p]').forEach(function(b){b.addEventListener('click',function(){var v=b.dataset.p.split(',');st.a=+v[0];st.b=+v[1];draw()})});
[['d20','a'],['d30','b'],['lam','l']].forEach(function(z){$(z[0]).addEventListener('input',function(){st[z[1]]=+this.value;draw()})});
$('sd').innerHTML='<option value="">전국</option>'+D.map(function(d){return d[0]}).filter(function(v,i,a){return a.indexOf(v)===i}).map(function(s){return'<option value="'+s+'">'+ab[s]+'</option>'}).join('');
['sd','only'].forEach(function(i){$(i).addEventListener('change',function(){st.all=false;table(calc())})});$('q').addEventListener('input',function(){table(calc())});$('more').addEventListener('click',function(){st.all=true;table(calc())});draw()})();
</script></body></html>"""
(ROOT/"assembly_2028.html").write_text(html, encoding="utf-8"); print("assembly_2028.html", len(html.encode())//1024, "KB", x_major, x_tot, x_dem)
