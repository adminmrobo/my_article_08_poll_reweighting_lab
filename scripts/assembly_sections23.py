"""assembly_2028.html 에 들어가는 '세 시나리오 비교', '시나리오 2', '시나리오 3' 절. 숫자는 모두 results/·data/ 에서 읽는다."""
import csv, json
from page_common import ROOT
K = json.loads((ROOT/"results/assembly_scenarios23.json").read_text(encoding="utf-8"))
GL = list(csv.DictReader(open(ROOT/"data/assembly/gallup_groups_2026.csv", encoding="utf-8-sig"))); G = {(r["월"], r["집단"]): r for r in GL}; MS = [f"2026-{m:02d}" for m in range(1, 13)]
H26 = {(r["시도"], r["2024 선거구"]): r for r in csv.DictReader(open(ROOT/"data/assembly/honam_2026_governor.csv", encoding="utf-8-sig"))}
MY = list(csv.DictReader(open(ROOT/"data/assembly/honam_2026_mayor.csv", encoding="utf-8-sig")))
G24, GP = "2024년 득표", "2026년 12월 여론"; JB, JN, GJ = "전북특별자치도", "전라남도", "광주광역시"; A3 = {JB: "전북", JN: "전남", GJ: "광주"}
S2, S3, CM = K["scenario2"], K["scenario3"], K["compare"]; SE = K["self_employed"]; OB = K["observed_self_employed"]
v = lambda m, g, p: int(G[(m, g)][p]); man = lambda x: f"{x/1e4:,.0f}만"
def dv(x, b, k="opp_mean"):
    d = round(x[k]-b[k]); return f"+{d}" if d > 0 else "거의 0" if d == 0 else f"−{-d}"
def line(group, series, label):
    """월별 지지도 꺾은선. 값은 처음·4월·마지막에만 적는다."""
    W, H, L, R_, T, B = 460, 280, 34, 96, 16, 30; mx = 80; X = lambda i: L+16+i*(W-L-16-R_)/11; Y = lambda p: T+(mx-p)*(H-T-B)/mx
    s = "".join(f'<line x1="{L}" x2="{W-R_}" y1="{Y(p):.1f}" y2="{Y(p):.1f}" stroke="#e3e7ee"/><text x="{L-6}" y="{Y(p)+4:.1f}" text-anchor="end">{p}</text>' for p in range(0, 81, 20))
    s += "".join(f'<text x="{X(i):.1f}" y="{H-8}" text-anchor="middle">{i+1}월</text>' for i in (0, 3, 5, 7, 9, 11))
    end = sorted(series, key=lambda q: -v(MS[-1], group, q[0]))
    for p, c, up in series:
        y = [v(m, group, p) for m in MS]; s += f'<polyline fill="none" stroke="{c}" stroke-width="2.5" points="{" ".join(f"{X(i):.1f},{Y(a):.1f}" for i, a in enumerate(y))}"/>'
        s += "".join(f'<circle cx="{X(i):.1f}" cy="{Y(a):.1f}" r="3.5" fill="{c}"><title>{i+1}월 {p} {a}%</title></circle>' for i, a in enumerate(y))
        s += "".join(f'<text x="{X(i):.1f}" y="{Y(y[i])+(-9 if up else 19):.1f}" text-anchor="middle" style="fill:{c};font-weight:700">{y[i]}</text>' for i in (0, 3) if max(y) > 15); hi = next((q for q in end if q[0] != p and abs(v(MS[-1], group, q[0])-y[11]) < 9), None); dy = 4 if hi is None else -5 if y[11] > v(MS[-1], group, hi[0]) else 13; s += f'<text x="{X(11)+9:.1f}" y="{Y(y[11])+dy:.1f}" style="fill:{c};font-weight:700">{p} {y[11]}</text>'
    return f'<svg class="ln" viewBox="0 0 {W} {H}" role="img" aria-label="{label}">{s}</svg>'
CSS23 = """.ln{display:block;width:100%;max-width:620px;height:auto;margin:10px 0 4px}.ln text{font:13px var(--font);fill:#5a6478}.sn{display:inline-block;font-size:14px;font-weight:700;color:#fff;background:#1b2230;border-radius:6px;padding:2px 10px;margin:0 0 10px}[hidden]{display:none!important}.how{color:var(--muted);font-size:14.5px;margin:.4em 0 1em}"""
# ── 비교표 ─────────────────────────────
TX = {"1": ("1. 20·30대가 더 투표한다", f"투표율 +10%p, 늘어난 표의 {K['lam']*100:.0f}%가 야당", "result"), "2": ("2. 40·50대 자영업자가 떠난다", "이들 투표자의 10%가 여당에서 야당으로", "s2"), "3": ("3. 전북·전남에서 여당이 부진하다", "민주당 투표자가 유권자의 10%p만큼 기권하고, 남은 투표자의 20%가 다른 후보로", "s3"), "모두": ("셋이 한꺼번에", "세 조건을 모두 적용", "lab")}
def crow(k):
    n, d, a = TX[k]; h = f'<tr><td><a href="#{a}">{n}</a><br><span class="small">{d}. 움직이는 사람 약 {man(CM[G24][k]["moved"])} 명</span></td>'
    for s in (G24, GP):
        x, b = CM[s][k], CM[s]["기준"]; h += f'<td class="n"><b>{dv(x, b)}</b></td><td class="n"><b>{dv(x, b, "rul_mean")}</b></td>'
    return h+"</tr>"
per = {k: (CM[GP][k]["opp_mean"]-CM[GP]["기준"]["opp_mean"])/(CM[GP][k]["moved"]/1e5) for k in ("1", "2")}
def prd(k, s=G24): return "·".join(f"{p} {CM[s][k]['pr'].get(p,0)-CM[s]['기준']['pr'].get(p,0):+d}" for p in ("민주당", "조국혁신당", "국민의힘", "개혁신당") if CM[s][k]["pr"].get(p, 0) != CM[s]["기준"]["pr"].get(p, 0)) or "변화 없음"
prmax = max(abs(CM[s][k]["pr"].get(p, 0)-CM[s]["기준"]["pr"].get(p, 0)) for s in CM for k in TX for p in CM[s][k]["pr"])
def compare_html(nconv, c4, c12):
    """nconv: 마음을 바꾼 20·30대 2%의 수(만 명), c4·c12: 그때 두 출발점에서 늘어나는 야당 의석"""
    b = CM[GP]["기준"]; b4 = CM[G24]["기준"]
    return f"""<section id="three"><div class="wrap"><h2>세 시나리오를 나란히 놓으면</h2>
<div class="scope"><b>이 절의 결론.</b> 이미 투표하던 사람이 여당에서 야당으로 옮기면 적은 수로도 의석이 움직입니다. 40·50대 자영업자가 특별해서가 아니라 어느 집단이든 그렇습니다. 전북·전남의 부진은 국민의힘 의석을 거의 늘리지 않습니다. 조건의 크기는 비교하려고 정한 가정이므로 의석을 예측으로 읽으면 안 됩니다.</div>
<div class="tw"><table class="nar cft"><caption>지역구 254석 가운데 달라지는 의석 (선거구별 흔들림을 4,000번 섞은 평균)</caption><thead><tr><th rowspan="2">시나리오와 조건</th><th class="n" colspan="2">2024년 득표에서 출발</th><th class="n" colspan="2">12월 여론에서 출발</th></tr><tr><th class="n">야당</th><th class="n">여당 쪽</th><th class="n">야당</th><th class="n">여당 쪽</th></tr></thead><tbody>{"".join(crow(k) for k in TX)}</tbody></table></div>
<p class="how">읽는 법: 숫자는 아무 일도 없을 때와 견준 차이입니다. 기준은 2024년 득표에서 야당 {b4['opp_mean']:.0f}석·여당 쪽 {b4['rul_mean']:.0f}석, 12월 여론에서 야당 {b['opp_mean']:.0f}석·여당 쪽 {b['rul_mean']:.0f}석입니다. "야당"은 국민의힘과 개혁신당, "여당 쪽"은 민주당과 2024년에 민주당 대신 나온 진보당 등입니다. 야당이 늘지 않았는데 여당 쪽이 줄었다면 그 의석은 무소속 등 다른 후보에게 간 것입니다. 반올림 때문에 합이 1석쯤 어긋날 수 있습니다. 비율의 기준도 서로 다릅니다. 시나리오 2의 10%는 여당과 야당을 찍은 사람을 모두 합한 자영업 투표자의 10%이고, 시나리오 3의 20%는 민주당 투표자의 20%입니다.</p>
<p class="how">12월 여론이라는 출발점은 조사 방식에 따라 크게 달라집니다(<a href="#result">전화면접만 쓰면 민주당이, 자동응답만 쓰면 국민의힘이 앞섭니다</a>). 그래서 의석 수보다 변화 폭을 보시기 바랍니다.</p>
<p>12월 여론에서 출발할 때, 움직인 사람 10만 명마다 야당 의석은 시나리오 1에서 {per['1']:.1f}석, 시나리오 2에서 {per['2']:.1f}석쯤 늘어납니다. 새로 투표한 20·30대의 표는 여당과 야당으로 나뉘어 서로 지웁니다. 여당에서 야당으로 옮긴 표는 한쪽에서 빠지고 다른 쪽에 더해져 차이를 두 배로 바꿉니다. </p>
<p><b>자영업자의 표가 더 무거운 것은 아닙니다.</b> 이미 투표하던 20·30대 약 {nconv:.0f}만 명이 여당에서 야당으로 옮긴다고 놓아도 야당 의석은 {c4:.0f}~{c12:.0f}석 늘어 시나리오 2와 비슷합니다(<a href="#cf">비교표</a>). 새로 투표하느냐 마음을 바꾸느냐의 차이입니다. 전북·전남은 민주당이 2024년에 큰 차이로 이긴 곳이라 많은 사람이 움직여도 당선 정당이 잘 바뀌지 않습니다.</p>
<p>비례대표 46석은 세 시나리오 모두에서 정당마다 많아야 {prmax}석 달라집니다.</p>
</div></section>"""
# ── 시나리오 2 ─────────────────────────────
a, z = "2026-04", "2026-12"; e = lambda m, g, p: (lambda q, n: q*(1-q)/n)(v(m, g, p)/100, int(G[(m, g)]["사례수"]))
dself = v(a, "자영업", "민주당")-v(z, "자영업", "민주당"); dall = v(a, "전체", "민주당")-v(z, "전체", "민주당"); edd = 196*(e(a, "자영업", "민주당")+e(z, "자영업", "민주당")+e(a, "전체", "민주당")+e(z, "전체", "민주당"))**.5
assert dself-dall > edd and dself-dall < 1.5*edd, "자영업과 전체의 차이를 말한 문장을 다시 쓸 것"
O24 = tuple(sum(v("2024-03", "자영업", p)-v("2026-12", "자영업", p) for p in q) for q in (("민주당", "조국혁신당", "진보당"), ("국민의힘", "개혁신당"))); assert O24[0] > 0 and O24[1] > 0
R2 = [("5% 이탈", "투표자의 5%가 여당에서 야당으로", "가정"), ("10% 이탈", "10%가 야당으로", "가정"), ("20% 이탈", "20%가 야당으로", "가정"), ("10% 기권", "10%가 여당을 떠나 투표하지 않음", "가정"), ("갤럽 4월→12월만큼", f"{OB['leave']*100:.0f}%가 떠나고, 그 {OB['to_opp']*100:.0f}%는 야당으로 나머지는 기권", "2026년 4월→12월 하락 폭을 빌린 가정"), ("2024년 3월→2026년 12월", f"여당 쪽 {O24[0]}%p, 야당 {O24[1]}%p가 함께 줄고 그만큼 기권", "총선 직전부터 지금까지 여론조사에서 본 변화")]
def r2(n, d, t):
    h = f'<tr><td>{d}<br><span class="small">{t}</span></td><td class="n">{man(S2[G24][n]["moved"])}</td>'
    for s in (G24, GP):
        x, b = S2[s][n], S2[s]["기준"]; h += '<td class="n">이미 반영</td>' if (s == GP and "월→" in n) else f'<td class="n"><b>{dv(x, b)}</b><br><span class="small">{x["opp_mean"]:.0f}석 ({x["opp_p10_90"][0]}~{x["opp_p10_90"][1]})</span></td>'
    return h+"</tr>"
back = S2[GP]["되돌아옴"]; b0 = S2[GP]["기준"]; T = lambda m, g: sum(v(m, g, p) for p in ("민주당", "조국혁신당", "진보당")); O = lambda m, g: v(m, g, "국민의힘")+v(m, g, "개혁신당")
def s2_html():
    q = [f'<tr><td>{g}</td>'+"".join(f'<td class="n">{v(m,g,"민주당")} : {v(m,g,"국민의힘")}<br><span class="small">{int(G[(m,g)]["사례수"]):,}명</span></td>' for m in ("2024-03", a, "2026-11", z))+"</tr>" for g in ("전체", "자영업", "40대", "50대")]
    return f"""<section id="s2"><div class="wrap"><span class="sn">시나리오 2</span><h2>40·50대 자영업자가 여당을 떠난다면</h2>
<div class="scope"><b>이 절의 결론.</b> 약 {SE['voters']/1e4:.0f}만 명인 이 투표자 가운데 10%만 야당으로 옮겨도 야당 지역구가 {round(S2[G24]['10% 이탈']['opp_mean']-S2[G24]['기준']['opp_mean'])}~{round(S2[GP]['10% 이탈']['opp_mean']-b0['opp_mean'])}석 늘어납니다. 자영업자의 민주당 지지는 2026년 4월 이후 크게 내려갔지만, 2024년 총선 직전과 견주면 거의 그대로입니다. 40·50대 자영업자만 따로 센 공개 자료는 찾지 못했습니다.</div>
<h3>지지는 얼마나 움직였나</h3>
{line("자영업", (("민주당", "#2166c2", True), ("국민의힘", "#cf3a3a", False)), "2026년 자영업자의 민주당과 국민의힘 지지도 월별 변화")}
<p class="how">읽는 법: 가로는 2026년 1월부터 12월까지, 세로는 자영업자 가운데 그 정당을 지지한다고 답한 비율(%)입니다. 두 선이 가까울수록 차이가 작습니다. 한국갤럽이 매달 여러 주의 조사를 합친 값이며, 달마다 {min(int(G[(m,'자영업')]['사례수']) for m in MS)}~{max(int(G[(m,'자영업')]['사례수']) for m in MS)}명이 답했습니다.</p>
<p>자영업자의 민주당 지지는 4월 {v(a,'자영업','민주당')}%에서 12월 {v(z,'자영업','민주당')}%로 {dself}%p 내려갔습니다. 같은 기간 전체 응답자는 {dall}%p 내려갔습니다. 자영업자가 {dself-dall}%p 더 떠난 셈인데, 이 차이의 오차가 ±{edd:.0f}%p라 간신히 오차를 넘는 정도입니다. 40대는 {v(a,"40대","민주당")-v(z,"40대","민주당")}%p, 50대는 {v(a,"50대","민주당")-v(z,"50대","민주당")}%p 내려가 전체와 크게 다르지 않았습니다.</p>
<p><b>다만 2024년 총선 직전과 견주면 이야기가 다릅니다.</b> 2024년 3월 자영업자는 민주당 {v('2024-03','자영업','민주당')}%, 국민의힘 {v('2024-03','자영업','국민의힘')}%였습니다. 지금의 {v(z,'자영업','민주당')}% 대 {v(z,'자영업','국민의힘')}%와 비슷합니다. 2026년 봄에 크게 늘었던 지지가 빠져 2024년 수준으로 돌아왔다고 보는 편이 자료에 가깝습니다.</p>
<div class="tw"><table class="nar"><caption>정당 지지도, 민주당 : 국민의힘 (%)</caption><thead><tr><th>집단</th><th class="n">2024년 3월<br>(총선 직전)</th><th class="n">2026년 4월</th><th class="n">11월</th><th class="n">12월</th></tr></thead><tbody>{"".join(q)}</tbody></table></div>
<p class="how">읽는 법: 앞이 민주당, 뒤가 국민의힘 지지율이고 작은 글씨는 응답자 수입니다. "자영업"에는 모든 나이가, "40대"와 "50대"에는 모든 직업이 들어 있습니다. 두 조건을 함께 만족하는 40·50대 자영업자의 값은 이 자료에 없습니다.</p>
<h3>의석은 얼마나 달라지나</h3>
<p>국가데이터처의 2026년 8월 조사에서 40대 자영업자는 {SE['number']['40대']/1e4:.0f}만 명, 50대는 {SE['number']['50대']/1e4:.0f}만 명입니다. 가족 가게에서 돈을 받지 않고 일하는 사람은 뺐습니다. 40대 인구의 {SE['share']['40대']}%, 50대의 {SE['share']['50대']}%입니다. 이 비율을 선거구마다 40·50대 유권자 수에 곱하고, 2024년 총선의 나이대별 투표율(40대 62.6%, 50대 71.6%)을 곱해 투표자 수를 구했습니다.</p>
<div class="tw"><table class="nar"><caption>야당 지역구 의석의 변화</caption><thead><tr><th>40·50대 자영업 투표자</th><th class="n">움직이는<br>사람</th><th class="n">2024년 득표에서<br>출발</th><th class="n">12월 여론에서<br>출발</th></tr></thead><tbody>{"".join(r2(*x) for x in R2)}</tbody></table></div>
<p class="how">읽는 법: 굵은 숫자는 아무도 떠나지 않을 때보다 늘어난 야당 의석입니다. 작은 글씨는 그때의 야당 의석과, 선거구별 흔들림을 4,000번 섞었을 때 가운데 80%가 들어가는 범위입니다. 떠난 사람이 기권하면 야당으로 옮길 때의 절반쯤만 움직입니다. "이미 반영"은 12월 여론에 그 변화가 들어 있어 다시 더하지 않았다는 뜻입니다.</p>
<p>여기서 10%는 여당과 야당 투표자를 모두 합한 수의 10%입니다. 12월 한국갤럽에서 지지 정당을 밝힌 자영업자 가운데 여당 쪽은 {100*T(z,"자영업")/(T(z,"자영업")+O(z,"자영업")):.0f}%였습니다. 이 비율이라면 10%는 여당 쪽 투표자 {T(z,"자영업")/(T(z,"자영업")+O(z,"자영업"))/.1:.0f}명 가운데 1명이 옮긴다는 뜻이므로 작은 변화가 아닙니다.</p>
<p>마지막 두 줄은 한국갤럽 자영업자 전체의 변화를 40·50대 자영업자에게 그대로 적용한 값입니다. 앞줄은 2026년 4월과 12월을 견준 것입니다. 여당 쪽 지지(민주당·조국혁신당·진보당)는 {T(a,'자영업')}%에서 {T(z,'자영업')}%로 {T(a,'자영업')-T(z,'자영업')}%p 줄었고, 야당 지지(국민의힘·개혁신당)는 {O(a,'자영업')}%에서 {O(z,'자영업')}%로 {O(z,'자영업')-O(a,'자영업')}%p 늘었습니다. 다만 이 하락은 2026년 봄의 높은 지지에서 시작한 것이라, 2024년 득표에 그대로 얹으면 총선 때보다 더 빠지는 경우를 가정한 셈입니다.</p>
<p><b>총선 직전부터 지금까지의 변화를 넣으면 야당 의석은 {S2[G24]["2024년 3월→2026년 12월"]["opp_mean"]-S2[G24]["기준"]["opp_mean"]:.0f}석쯤만 늘어납니다.</b> 여당 쪽 지지와 야당 지지가 함께 줄었기 때문입니다. 지금까지의 자료로는 "2024년에 견주어 자영업자가 여당을 떠났다"고 말하기 어렵습니다.</p>
<p><b>거꾸로 물을 수도 있습니다.</b> 12월 여론에서 40·50대 자영업자만 4월의 마음으로 돌아간다면 야당 지역구는 {b0['opp_mean']:.0f}석에서 {back['opp_mean']:.0f}석으로 {round(b0['opp_mean']-back['opp_mean'])}석 줄어듭니다. 12월 여론의 큰 흐름은 이 집단 하나로 설명되지 않습니다. 이 계산은 전화면접으로 묻는 한국갤럽의 변화를 자동응답 조사가 많이 섞인 12월 평균에 얹은 것이라 대략의 크기로만 보아야 합니다.</p>
<p class="small">자영업자 비율은 모든 선거구에서 같다고 보았습니다. 실제로는 지역마다 다를 것이므로 비율이 높은 선거구는 더 크게 움직일 수 있습니다. 통계청 숫자에는 농사짓는 사람도 들어 있지만 한국갤럽은 농·임·어업을 따로 셉니다. 40·50대 자영업자가 같은 나이의 다른 사람과 똑같이 투표한다고 본 것도 가정입니다. 왜 떠났는지는 이 자료로 알 수 없습니다. <a href="data/assembly/gallup_groups_2026.csv">지지도 CSV</a> · <a href="data/assembly/self_employed_202608.csv">자영업자 수 CSV</a> · <a href="results/assembly_scenarios23.json">계산 결과 JSON</a></p>
</div></section>"""
# ── 시나리오 3 ─────────────────────────────
ND = [x for x in K["honam_districts"] if x["sido"] != GJ]; f1, f2 = ND[0], ND[1]; HD = K["honam_drop_apr_nov"]
def s3_html():
    t4, t6 = K["turnout2024"], K["turnout2026"]; b, bg = S3[G24]["기준"], S3[GP]["기준"]
    def r3(n, d):
        h = f'<tr><td>{d}</td><td class="n">{"" if n == "기준" else man(S3[G24][n]["moved"])}</td>'
        for q in (JB, JN): h += f'<td class="n">{S3[G24][n]["honam"][q]["더불어민주당"]} / 10</td>'
        x = S3[G24][n]; return h+f'<td class="n">{"기준" if n == "기준" else dv(x, b)}</td><td class="n">{x["pr"]["민주당"]} : {x["pr"]["조국혁신당"]} : {x["pr"]["국민의힘"]}</td></tr>'
    rows = "".join(r3(*x) for x in (("기준", "아무 일도 없음"), ("투표율 −5%p", "민주당 투표자가 유권자의 5%p만큼 기권"), ("투표율 −10%p", "10%p만큼 기권"), ("지지 이탈 10%", "민주당 투표자의 10%가 다른 후보로"), ("지지 이탈 20%", "20%가 다른 후보로"), ("지지 이탈 30%", "30%가 다른 후보로"), ("투표율 −10%p + 이탈 20%", "10%p 기권하고, 남은 투표자의 20%가 다른 후보로")))
    assert S3[G24]["지지 이탈 10%"]["flips"] == 0 and S3[G24]["지지 이탈 30%"]["flips"] == 1 and max(abs(S3[s][n]["opp_mean"]-S3[s]["기준"]["opp_mean"]) for s in S3 for n in S3[s]) < .5
    H = lambda s, d: H26[(s, d)]; pc = lambda r, k: 100*int(r[k])/int(r["유효표"]); jb = H(JB, "합계"); gs = H(JB, "군산시김제시부안군갑"); jr = [x for (s, d), x in H26.items() if s == JB and "선거구를" not in d and d != "합계"]; lost = [x for x in jr if "더불어민주당" not in x["1위"]]; assert len(jr) == 10 and lost == [gs]
    my = {q: [r for r in MY if r["시도"] == q] for q in (JB, JN)}; ml = [r for r in my[JN] if r["1위 정당"] != "더불어민주당"]; assert all(r["1위 정당"] == "더불어민주당" for r in my[JB])
    nd = "".join(f'<tr><td>{A3[x["sido"]]} {x["district"]}</td><td class="n">{x["dem"]:.1f}</td><td>{x["third_party"]} {x["third"]:.1f}</td><td class="n">{x["ppp"]:.1f}</td><td class="n"><b>{x["leave_to_lose"]:.0f}%</b></td></tr>' for x in ND[:6])
    return f"""<section id="s3"><div class="wrap"><span class="sn">시나리오 3</span><h2>전북·전남에서 여당의 지지와 투표가 부진하다면</h2>
<div class="scope"><b>이 절의 결론.</b> 전북·전남의 부진만으로는 국민의힘 의석이 거의 늘지 않습니다. 민주당이 잃는다면 상대는 무소속이나 조국혁신당 같은 다른 후보입니다. 2026년 지방선거에서 그런 일이 실제로 일부 시·군에서 일어났습니다.</div>
<h3>지지는 얼마나 움직였나</h3>
{line("호남", (("민주당", "#2166c2", True), ("조국혁신당", "#3c6f9f", True), ("국민의힘", "#cf3a3a", False)), "2026년 전북·전남·광주의 정당 지지도 월별 변화")}
<p class="how">읽는 법: 전북·전남·광주 응답자 가운데 그 정당을 지지한다고 답한 비율(%)입니다. 한국갤럽은 세 지역을 묶어서만 발표합니다. 달마다 {min(int(G[(m,'호남')]['사례수']) for m in MS)}~{max(int(G[(m,'호남')]['사례수']) for m in MS)}명이라, 응답자가 적은 달은 ±7%p 안팎까지 우연히 오르내릴 수 있습니다.</p>
<p>민주당 지지는 4월 {v(a,'호남','민주당')}%에서 11월 {v('2026-11','호남','민주당')}%까지 내려갔다가 12월에 {v(z,'호남','민주당')}%로 올랐습니다. 그 사이 국민의힘은 4~8%에 머물렀습니다. 11월에 줄어든 지지는 "지지 정당 없음"({v(a,'호남','무당층')}% → {v('2026-11','호남','무당층')}%)과 조국혁신당({v(a,'호남','조국혁신당')}% → {v('2026-11','호남','조국혁신당')}%) 쪽이 늘어난 것과 맞물립니다. 2024년 총선 직전에는 민주당 {v('2024-03','호남','민주당')}%, 조국혁신당 {v('2024-03','호남','조국혁신당')}%였으므로 지금의 민주당 지지가 그때보다 낮은 것도 아닙니다.</p>
<h3>투표율은 정말 부진했나</h3>
<div class="tw"><table class="nar"><caption>투표율 (%)</caption><thead><tr><th>선거</th><th class="n">전국</th><th class="n">전북</th><th class="n">전남</th><th class="n">광주</th></tr></thead><tbody>
<tr><td>2024년 4월 총선</td><td class="n">{t4['전국']}</td><td class="n">{t4[JB]}</td><td class="n">{t4[JN]}</td><td class="n">{t4[GJ]}</td></tr><tr><td>2026년 6월 지방선거</td><td class="n">{t6['전국']}</td><td class="n">{t6[JB]}</td><td class="n">{t6[JN]}</td><td class="n">{t6[GJ]}</td></tr></tbody></table></div>
<p class="how">읽는 법: 총선과 지방선거는 원래 투표율이 다르므로 위아래가 아니라 같은 줄에서 전국과 견줍니다.</p>
<p>2026년 지방선거에서 전북과 전남은 전국보다 높았고 광주가 {t6['전국']-t6[GJ]:.1f}%p 낮았습니다. <b>전북·전남의 투표율이 이미 부진하다는 근거는 이 자료에 없습니다.</b> 아래의 투표율 하락은 "만약 그렇게 된다면"을 묻는 가정입니다.</p>
<h3>의석은 얼마나 달라지나</h3>
<p>민주당에 불리한 쪽으로 놓았습니다. 투표하지 않는 사람은 모두 민주당 투표자로, 떠나는 사람은 모두 한 후보에게 모이는 것으로 보았습니다. 그 후보는 2024년에 그 선거구에서 국민의힘이 아닌 후보 가운데 민주당 다음으로 표를 많이 얻은 사람입니다. 전북·전남 20곳에 적용했습니다. 조국혁신당은 다른 절에서는 여당 쪽으로 세지만, 여기서는 민주당과 의석을 다투는 상대이므로 다른 후보로 셉니다.</p>
<div class="tw"><table><caption>2024년 득표에서 출발할 때</caption><thead><tr><th>전북·전남의 변화</th><th class="n">움직이는<br>사람</th><th class="n">민주당 당선<br>전북</th><th class="n">민주당 당선<br>전남</th><th class="n">전국 야당<br>지역구</th><th class="n">비례대표<br>민주 : 조국 : 국힘</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="how">읽는 법: "9 / 10"은 10곳 가운데 9곳에서 민주당이 이긴다는 뜻입니다. "전국 야당 지역구"는 국민의힘과 개혁신당 의석의 변화입니다. 비례대표에서는 떠난 민주당 투표자가 조국혁신당을 찍는다고 보았습니다.</p>
<p>크기를 가늠해 보면, 4월에서 11월까지 전북·전남·광주의 민주당 지지자는 {HD:.0f}%가 줄었습니다({v(a,'호남','민주당')}% → {v('2026-11','호남','민주당')}%). 표의 "20%가 다른 후보로"와 비슷한 크기입니다. 12월에는 지지가 {v(z,'호남','민주당')}%로 올라 줄어든 비율이 {100*(v(a,'호남','민주당')-v(z,'호남','민주당'))/v(a,'호남','민주당'):.0f}%로 작아졌습니다. 20%일 때 바뀌는 곳은 {f1['district']} 한 곳입니다. 12월 여론에서 출발해도 같습니다. 광주 8곳까지 넣어도 민주당 후보가 20% 이탈로 지는 곳은 더 없습니다.</p>
<h3>어디가 먼저 흔들리나</h3>
<div class="tw"><table><caption>민주당이 지는 데 필요한 이탈이 작은 순서, 전북·전남 6곳</caption><thead><tr><th>선거구</th><th class="n">민주당<br>득표율</th><th>다른 후보<br>득표율</th><th class="n">국민의힘<br>득표율</th><th class="n">필요한 이탈</th></tr></thead><tbody>{nd}</tbody></table></div>
<p class="how">읽는 법: 득표율은 2024년 총선 값(%)입니다. "필요한 이탈"은 민주당 투표자의 몇 %가 그 다른 후보에게 모여야 순위가 바뀌는지입니다. {f1['district']}은 {f1['leave_to_lose']:.0f}%, 그다음은 {f2['leave_to_lose']:.0f}%로 차이가 큽니다.</p>
<h3>강한 다른 후보가 나오면 달라집니다</h3>
<p>위 계산은 2024년에 나온 후보를 그대로 씁니다. 2026년 6월 전북지사 선거에서는 무소속 김관영 후보가 {pc(jb,'그 밖 1위 득표'):.1f}%를 얻어 민주당 이원택 후보({pc(jb,'더불어민주당'):.1f}%)를 뒤쫓았습니다. 이 표를 국회의원 선거구로 나누면 10곳 가운데 군산시김제시부안군갑 한 곳에서 무소속이 앞섰습니다({pc(gs,'그 밖 1위 득표'):.1f}% 대 {pc(gs,'더불어민주당'):.1f}%). 국민의힘은 {pc(jb,'국민의힘'):.1f}%였습니다.</p>
<p>시장·군수 선거에서는 전북 {len(my[JB])}곳을 민주당이 모두 이겼지만, 전남 {len(my[JN])}곳 가운데 {len(ml)}곳은 무소속이나 조국혁신당 후보가 이겼습니다({", ".join(r["시군"]+" "+r["1위 정당"] for r in ml)}). 이 결과만 보면 전북·전남의 의석은 국민의힘과의 차이보다 강한 다른 후보가 나오느냐에 더 달려 있습니다.</p>
<p class="small">투표율과 이탈의 크기는 가정입니다. 전북지사 표를 선거구로 나눌 때 거소투표와 관외사전투표는 읍면동을 알 수 없어 뺐습니다. 지방선거에서 인물을 보고 던진 표가 총선으로 이어진다고 볼 근거는 없습니다. 수도권에 사는 전북·전남 출신 유권자의 변화는 넣지 않았습니다. <a href="data/assembly/honam_2026_governor.csv">2026년 시도지사 표 CSV</a> · <a href="data/assembly/honam_2026_mayor.csv">시장·군수 결과 CSV</a> · <a href="data/assembly/nec2024_pr_honam.csv">2024년 비례 표 CSV</a> · <a href="results/assembly_scenarios23.json">계산 결과 JSON</a></p>
</div></section>"""
SRC23 = """<li>자영업자 수: 국가데이터처 <a href="https://eiec.kdi.re.kr/policy/materialView.do?num=289033">2026년 8월 경제활동인구조사 비임금근로 및 비경제활동인구 부가조사 결과</a> 4쪽</li>
<li>자영업자, 40·50대, 전북·전남·광주의 정당 지지도: 한국갤럽 2026년 월별·연간 통합 집계표(중앙선거여론조사심의위원회 <a href="https://www.nesdc.go.kr/portal/bbs/B0000005/view.do?nttId=19680&amp;menuNo=200467">등록번호 17414</a>)와 2024년 월별·연간 통합 집계표(<a href="https://www.nesdc.go.kr/portal/bbs/B0000005/view.do?nttId=15558&amp;menuNo=200467">등록번호 13808</a>). 쪽수는 CSV에 적음</li>
<li>2026년 6월 3일 시도지사·시장·군수 선거 개표: 중앙선거관리위원회(<a href="https://github.com/weidkadf/elected28">elected28</a> 사본), 2024년 시도별 비례 득표: <a href="https://library.nec.go.kr/neweps/epdata/EP24/EBM2024/01/EBM0120240262/448/index.html">제22대 국회의원선거 총람</a> 448쪽</li>
"""

# ── 실제 자료와 가상 한국인 ─────────────────────────
PX = list(csv.DictReader(open(ROOT/"data/persona/persona_examples.csv", encoding="utf-8-sig"))); CP = K["compare_persona"]; PE = K["persona_share_mae_pp"]
CSS23 += """.pcs{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin:14px 0}.pc{border:1px solid var(--rule);border-radius:12px;padding:14px 16px;background:var(--panel)}.pc p{margin:.5em 0 0;font-size:15px}.pc .tag{font-size:13px;color:var(--muted)}.pc .real{border-top:1px solid var(--rule);padding-top:.6em}@media(max-width:760px){.pcs{grid-template-columns:1fr}}"""
def two_html():
    def row(k):
        h = f'<tr><td>{TX[k][0]}<br><span class="small">{TX[k][1]}</span></td>'
        for s in (G24, GP): h += f'<td class="n"><b>{dv(CM[s][k], CM[s]["기준"])}</b></td><td class="n"><b>{dv(CP[s][k], CM[s]["기준"])}</b></td>'
        return h+"</tr>"
    gap = max(abs(CM[s][k]["opp_mean"]-CP[s][k]["opp_mean"]) for s in CM for k in "123"); wd = max(CP[s][k]["winner_diff"] for s in CP for k in "123")
    assert all(CM[s]["3"]["opp_mean"] == CP[s]["3"]["opp_mean"] for s in CM) and gap < 1.5
    x = next(q for q in K["honam_districts"] if "장성군" in q["district"]); real = {"1": "실제 자료: 이 인물이 사는 광진구의 광진구을 선거구는 2024년에 4,015표 차이로 갈렸습니다.", "2": f"실제 자료: 40대 자영업자는 {SE['number']['40대']/1e4:.0f}만 명, 50대는 {SE['number']['50대']/1e4:.0f}만 명입니다.", "3": f"실제 자료: 장성군이 들어 있는 선거구는 전북·전남에서 가장 먼저 흔들릴 수 있는 곳입니다. 민주당 투표자의 {x['leave_to_lose']:.0f}%가 다른 후보로 옮기면 순위가 바뀝니다."}
    cards = "".join(f'<div class="pc"><span class="tag">시나리오 {r["시나리오"]}에 해당하는 가상 인물</span><br><b>{r["나이"]}세 {r["성별"]}, {r["직업"]}</b><p>{r["사는 곳"]} · {r["가족"]} · {r["학력"]}</p><p>{r["요약"]}</p><p class="real">{real[r["시나리오"]]}</p></div>' for r in PX)
    return f"""<section id="two"><div class="wrap"><h2>실제 자료로 한 분석과 NVIDIA 가상 한국인으로 한 분석</h2>
<div class="scope"><b>이 절의 결론.</b> 두 분석의 의석은 거의 같습니다. NVIDIA 가상 한국인은 숫자에 해당하는 사람을 구체적으로 보여 주어 내용을 전하는 데 도움이 됩니다. 결과를 더 정교하게 하거나 예측의 정확도를 높이는 효과는 기대하기 어렵습니다.</div>
<h3>1) 실제 자료로 한 분석</h3>
<p>이 페이지의 본값입니다. 선관위 개표 결과, 주민등록 인구, 국가데이터처의 자영업자 수, 한국갤럽 등의 여론조사를 썼습니다.</p>
<h3>2) NVIDIA 가상 한국인으로 한 분석</h3>
<p>NVIDIA가 AI로 만든 가상 한국인 100만 명(Nemotron-Personas-Korea)을 시군구별로 세어, 선거구의 나이 구성만 이 값으로 바꾸었습니다. 득표, 투표율, 자영업자 비율은 1)과 같은 실제 자료입니다. 가상 인물에게 누구를 찍을지 묻지 않았습니다.</p>
<div class="tw"><table class="nar cft"><caption>야당 지역구 의석의 변화 (선거구별 흔들림을 4,000번 섞은 평균)</caption><thead><tr><th rowspan="2">시나리오와 조건</th><th class="n" colspan="2">2024년 득표에서 출발</th><th class="n" colspan="2">12월 여론에서 출발</th></tr><tr><th class="n">1) 실제</th><th class="n">2) 가상</th><th class="n">1) 실제</th><th class="n">2) 가상</th></tr></thead><tbody>{"".join(row(k) for k in "123")}</tbody></table></div>
<p class="how">읽는 법: 같은 출발점에서 1)과 2)의 숫자를 견줍니다. 시나리오 3은 나이 구성을 쓰지 않는 계산이라 두 값이 원래 같습니다. 그래서 두 분석이 맞는지 보여 주는 근거는 시나리오 1과 2입니다.</p>
<p>반올림하기 전의 의석 차이는 가장 큰 경우에도 {gap:.1f}석입니다. 흔들림을 넣지 않고 254곳을 하나씩 견주면 이긴 정당이 다른 곳은 많아야 {wd}곳입니다. 선거구의 나이 비율은 주민등록 인구와 평균 {PE['age2030']}%p(20·30대), {PE['age4050']}%p(40·50대) 달랐습니다. 두 결과가 비슷한 것은 가상 한국인을 공식 통계에 맞추어 만들었기 때문이지, 앞으로의 선거를 맞힌다는 뜻이 아닙니다.</p>
<h3>숫자 뒤의 사람을 그려 보면</h3>
<p>세 시나리오에 해당하는 가상 인물을 한 명씩 골랐습니다. <b>모두 AI가 만든 인물이며 실제 사람도, 여론조사 응답자도 아닙니다.</b> 이 자료에는 정치 성향이 없으므로 이들이 누구를 찍을지는 알 수 없습니다.</p>
<div class="pcs">{cards}</div>
<p class="how">읽는 법: 위쪽은 가상 인물의 설정이고, 줄 아래는 그 집단이나 지역의 실제 자료입니다. 조건에 맞는 앞쪽 몇 명 가운데 설명하기 좋은 인물을 고른 것이라 그 집단을 대표하지 않습니다.</p>
<h3>이 도구가 잘하는 일과 못하는 일</h3>
<div class="tw"><table class="nar"><thead><tr><th>기대할 수 있는 것</th><th>기대하기 어려운 것</th></tr></thead><tbody>
<tr><td><b>전달력.</b> "40대 자영업자"를 나이, 사는 곳, 가족, 하는 일이 있는 인물로 보여 줍니다. 읽는 사람이 어떤 사람들의 이야기인지 떠올리기 쉬워집니다.</td><td><b>예측의 정확도.</b> 정당 지지나 투표 이력이 없어 선거 결과를 더 잘 맞히게 해 주지 않습니다.</td></tr>
<tr><td><b>구체성.</b> 나이, 성별, 지역, 학력, 직업을 한 사람 단위로 함께 볼 수 있습니다.</td><td><b>더 정교한 결과.</b> 주민등록 인구 같은 공식 통계가 있는 항목은 공식 통계가 더 정확합니다. 만든 곳도 공개 자료가 부족한 일부 항목은 서로 관계가 없다고 놓고 만들었다고 밝혔습니다.</td></tr>
<tr><td><b>공개하기 쉬움.</b> 실제 사람의 기록이 아니어서 예시를 그대로 보여 줄 수 있습니다.</td><td><b>실제 응답자를 대신하기.</b> 인물의 이야기는 AI가 지은 것이라 여론의 근거로 쓸 수 없습니다. 자영업자인지 따로 적은 항목도 없어 자영업자 수는 셀 수 없습니다.</td></tr></tbody></table></div>
<p class="how">읽는 법: 왼쪽은 설명에 쓸 때, 오른쪽은 계산이나 예측에 쓸 때의 이야기입니다. 전달력이 실제로 얼마나 좋아지는지는 독자에게 시험해 보지 않았습니다.</p>
<p>아래 <a href="#persona">가상 한국인을 쓰면 무엇이 좋아지나</a>에는 오차가 줄어든 결과도 있습니다. 전국 평균 하나만 쓰거나 학력을 맞추지 않은 방법과 견준 것이며, 공식 통계보다 정확하다는 뜻이 아닙니다.</p>
<p class="small">가상 인물: <a href="https://huggingface.co/datasets/nvidia/Nemotron-Personas-Korea">NVIDIA Nemotron-Personas-Korea</a> (CC BY 4.0). 원문을 줄여 옮겼고 이름은 뺐습니다. <a href="data/persona/persona_examples.csv">고른 인물의 원래 번호 CSV</a></p>
</div></section>"""
