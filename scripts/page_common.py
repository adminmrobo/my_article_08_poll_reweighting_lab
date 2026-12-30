"""두 결과 페이지(frame_v0.html, assembly_2028.html)가 함께 쓰는 스타일과 '가상 한국인의 이점' 절."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
FONT = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;500;700&display=swap" rel="stylesheet">'
CSS = """
:root{--bg:#fff;--panel:#f5f7fa;--panel2:#eaeef4;--rule:#d5dbe5;--text:#1b2230;--muted:#5a6478;--ok:#0b7a4b;--warn:#9a5b00;--bad:#b3261e;--info:#1d5fbf;--amber:#9a5b00;
--dem:#2166c2;--ppp:#cf3a3a;--jk:#5a86c9;--ref:#e07b1f;--oth:#8a93a5;--abs:#c9d0db;
--font:"IBM Plex Sans KR","Apple SD Gothic Neo","Malgun Gothic","Noto Sans KR",system-ui,sans-serif;color-scheme:light}
*{box-sizing:border-box}html{scroll-padding-top:16px}body{margin:0;background:var(--bg);color:var(--text);font:16px/1.75 var(--font)}
h1,h2,h3,p,li,td,th,summary{word-break:keep-all;overflow-wrap:break-word}
h1{font-size:clamp(27px,4.2vw,42px);line-height:1.25;margin:.3em 0;text-wrap:balance}h2{font-size:clamp(21px,2.6vw,28px);line-height:1.35;margin:0 0 .5em;text-wrap:balance}h3{font-size:18px;margin:1.6em 0 .4em}
a{color:var(--info)}.wrap{max-width:1000px;margin:0 auto;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
header{padding-block:32px 28px;border-bottom:1px solid var(--rule)}section{padding-block:44px;border-bottom:1px solid var(--rule)}
p,li{max-width:70ch}.byline,.small{color:var(--muted);font-size:14px}.links{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
.links a{font-size:14px;text-decoration:none;border:1px solid var(--rule);border-radius:8px;padding:5px 12px;background:var(--panel)}
.scope{border:1px solid #e2bf7a;background:#fff8e8;border-radius:10px;padding:12px 16px;margin:16px 0}.scope b{color:var(--warn)}
.three{background:var(--panel);border:1px solid var(--rule);border-radius:12px;padding:14px 20px;margin:18px 0}.three ol{margin:0;padding-left:1.3em}.three li{margin:7px 0}
.ex{background:var(--panel);border-radius:12px;padding:14px 18px;margin:16px 0}.ex p{margin:.4em 0}
.tw{overflow-x:auto;-webkit-overflow-scrolling:touch;margin:12px 0}table{border-collapse:collapse;width:100%;font-size:14.5px}th,td{border-bottom:1px solid var(--rule);padding:8px 9px;text-align:left;vertical-align:top}
th{color:var(--muted);font-weight:500;background:var(--panel)}td.n,th.n{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}caption{text-align:left;color:var(--muted);font-size:14px;padding-bottom:6px}
.legend{display:flex;flex-wrap:wrap;gap:6px 16px;font-size:14px;color:var(--muted);margin:8px 0}.legend i{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:5px;vertical-align:-1px}
select,input[type=search]{font:inherit;font-size:16px;color:var(--text);background:#fff;border:1px solid #aeb7c6;border-radius:8px;padding:7px 10px;max-width:100%}
button{font:inherit;cursor:pointer}.chip{font-size:14.5px;color:var(--text);background:#fff;border:1px solid #aeb7c6;border-radius:8px;padding:7px 13px;min-height:40px}.chip[aria-pressed=true]{background:#1b2230;color:#fff;border-color:#1b2230}.chips{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0}
:focus-visible{outline:3px solid #f0a020;outline-offset:2px}.bar{display:flex;height:18px;border-radius:4px;overflow:hidden;min-width:140px;gap:1px;background:#fff}.bar i{display:block;height:100%}
.hb{display:grid;grid-template-columns:minmax(120px,210px) 1fr;gap:6px 12px;align-items:center;margin:12px 0;font-size:14.5px;max-width:760px}.hb .t{height:24px;position:relative}.hb .t i{position:absolute;left:0;top:3px;bottom:3px;border-radius:0 4px 4px 0;background:#8a93a5}.hb .t i.on{background:#0b7a4b}.hb .t b{position:absolute;top:0;font-weight:500;white-space:nowrap;padding-left:7px}
.cover{display:block;width:100%;height:auto;aspect-ratio:1600/686;border-radius:14px;margin-bottom:18px}footer{padding-block:32px 60px;color:var(--muted);font-size:14px}code{font-size:.92em;background:var(--panel2);padding:1px 5px;border-radius:4px}
.kgx-sec{border-bottom:0}body .kgx .df,body .kgx .todo li{color:var(--muted)!important}@media(max-width:640px){#cell th:first-child,#cell td:first-child,#tb th:first-child,#tb td:first-child{position:sticky;left:0;background:#fff;z-index:1;box-shadow:1px 0 0 var(--rule)}#cell .bar{min-width:96px}.hb{grid-template-columns:1fr;gap:0 0}.hb .t{margin-bottom:8px}table{font-size:14px}}@media(prefers-reduced-motion:reduce){*{transition:none!important}}
"""
def hbars(rows, unit, mx, nd=2):
    return '<div class="hb">'+"".join(f'<div>{l}</div><div class="t"><i{" class=on" if on else ""} style="width:{v/mx*72:.1f}%"></i><b style="left:{v/mx*72:.1f}%">{v:.{nd}f}{unit}</b></div>' for l, v, on in rows)+"</div>"
def benefit_html():
    A = json.loads((ROOT/"results/assembly_scenario.json").read_text(encoding="utf-8"))["persona_benefit"]
    E = json.loads((ROOT/"results/persona_benefit_edu.json").read_text(encoding="utf-8")); C = json.loads((ROOT/"data/frame_v1_checks.json").read_text(encoding="utf-8"))
    a, b, c = (A[k] for k in ("전국 한 값", "가상 한국인 시도(17)", "가상 한국인 시군구(252)")); q = "2025년 대선 수준|여론조사 비율"; q1 = "2025년 대선 수준|전부 야당"
    e3 = E["edu_effect"]["0.3"]["mae"]; e0 = E["edu_effect"]["0"]["mae"]; w5 = E["wrong_frame"]["0.05"]["mae"]; w10 = E["wrong_frame"]["0.1"]["mae"]; v = C["v0_ipf_vs_raw"]
    return f"""<section id="persona"><div class="wrap">
<h2>NVIDIA 가상 한국인을 쓰면 무엇이 좋아지나</h2>
<p>NVIDIA가 공개한 가상 한국인 100만 명(Nemotron-Personas-Korea)은 나이·성별·사는 시군구·학력이 한 사람 단위로 묶여 있는 자료입니다. 이 자료를 "누구를 찍겠느냐"고 묻는 응답자로 쓰지 않고, <b>어떤 사람이 어디에 몇 명 있는지 세는 표</b>로만 썼습니다. 그 표가 실제로 도움이 되는지 세 가지로 재 보았습니다.</p>
<h3>① 지역을 잘게 나눌수록 20·30대 비율을 더 잘 맞힙니다</h3>
<p>254개 선거구의 20·30대 비율은 {A['official_range_pp'][0]}%에서 {A['official_range_pp'][1]}%까지 크게 다릅니다. 주민등록 인구로 구한 값을 정답으로 놓고, 세 방법이 평균 몇 %p 빗나가는지 쟀습니다.</p>
{hbars([("전국 평균 하나로 통일", a['mae_pp'], 0), ("가상 한국인, 17개 시도", b['mae_pp'], 0), ("가상 한국인, 252개 시군구", c['mae_pp'], 1)], "%p", a['mae_pp'])}
<p>시군구까지 나눠 세면 오차가 전국 평균 하나를 쓸 때보다 {100*(1-c['mae_pp']/a['mae_pp']):.0f}% 줄었습니다. 선거 결과로 옮기면, 투표율이 2025년 대선만큼 오르고 늘어난 표가 여론조사 비율대로 갈 때 당선 정당을 다르게 계산한 선거구가 {a['effect'][q]['mismatch']}곳에서 {c['effect'][q]['mismatch']}곳으로 줄었습니다. 늘어난 표가 전부 야당으로 간다고 놓으면 {a['effect'][q1]['mismatch']}곳에서 {c['effect'][q1]['mismatch']}곳으로, 줄어드는 폭이 작았습니다.</p>
<h3>② 학력에 따른 응답 쏠림을 고칠 수 있습니다</h3>
<p>학력이 높은 사람이 여론조사에 더 잘 답하고, 학력에 따라 지지도 다르다고 가정한 모의 조사(1,000명)를 600번 반복했습니다. 숫자는 정답과의 평균 차이입니다.</p>
{hbars([("보정하지 않음", e3[0], 0), ("나이·성별·권역만 맞춤", e3[1], 0), ("학력까지 맞춤", e3[3], 1)], "%p", e3[0])}
<p>학력을 더하면 오차가 {e3[1]:.2f}%p에서 {e3[3]:.2f}%p로 {100*(1-e3[3]/e3[1]):.0f}% 줄었습니다. 학력과 지지가 아무 관계가 없는 세상에서는 {e0[1]:.2f}%p와 {e0[3]:.2f}%p로 이득이 없었습니다. 가상 한국인의 대졸 비율이 실제보다 5%p 높게 잘못되어 있어도 오차는 {w5[3]:.2f}%p에 머물렀고, 10%p 틀리면 {w10[3]:.2f}%p로 커졌습니다.</p>
<h3>③ 표 여러 장을 이어 붙이지 않아도 됩니다</h3>
<p>공식 통계는 보통 "나이×지역", "나이×학력"처럼 두 가지씩 묶어 나옵니다. 예전 판(v0)은 그런 표 6장을 계산으로 이어 붙였는데, 원자료 100만 행을 직접 세어 보니 100명 중 약 {v['total_variation_pct']:.0f}명이 다른 집단에 들어가 있었습니다. 한 사람 단위 자료가 있으면 이 어긋남이 생기지 않습니다.</p>
<h3>기대하면 안 되는 것</h3>
<div class="tw"><table><thead><tr><th>질문</th><th>이번에 확인한 것</th></tr></thead><tbody>
<tr><td>정치 성향을 알 수 있나</td><td>자료에 정당 지지나 투표 이력이 없습니다. 이 페이지의 득표 숫자는 모두 선관위 개표, 출구조사, 여론조사에서 왔습니다.</td></tr>
<tr><td>공식 인구 통계보다 정확한가</td><td>주민등록 인구가 있는 항목은 공식 통계가 더 정확합니다. 그래서 선거구 계산의 본값은 주민등록 인구로 냈고, 가상 한국인으로 낸 값을 나란히 적어 비교했습니다.</td></tr>
<tr><td>한 시군구를 둘로 나눈 선거구도 맞나</td><td>약합니다. 이런 선거구 {A['n_split']}곳의 오차는 {c['mae_split_pp']:.2f}%p로, 시군구를 통째로 쓰는 곳({c['mae_whole_pp']:.2f}%p)보다 큽니다. 동 단위 정보가 없기 때문입니다.</td></tr>
<tr><td>나이별 학력까지 묶으면 더 좋아지나</td><td>이번 모의 조사에서는 전체 학력 비율 하나만 맞춘 것({e3[2]:.2f}%p)과 차이가 없었습니다.</td></tr>
</tbody></table></div>
<p>실무에서 느끼는 이점은 한 가지가 더 있습니다. 실제 사람의 기록이 아니어서 개인정보 문제 없이 표와 코드를 함께 공개할 수 있고, 이용 허락 조건(CC BY 4.0)에 따라 출처만 밝히면 누구나 같은 결과를 다시 만들 수 있습니다.</p>
<p class="small">재현: <code>scripts/assembly_scenario.py</code>(①), <code>scripts/persona_benefit_edu.py</code>(②, 응답 쏠림의 크기는 가정), <code>scripts/build_frame_v1.py</code>(③). ①의 정답은 2023년 말 주민등록 인구라 가상 한국인과 기준 시점이 조금 다릅니다.</p>
</div></section>"""
