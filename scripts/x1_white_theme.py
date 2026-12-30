"""X1 해설 페이지를 흰 배경으로 바꾼다 (화면 색, 도식, 그래프 색). 한 번만 적용된다. 사용: python scripts/x1_white_theme.py [파일]"""
import re, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent; p = R/(sys.argv[1] if len(sys.argv) > 1 else "X1_poll_reweighting.html"); h = p.read_text(encoding="utf-8")
if "color-scheme:light" in h: sys.exit("이미 흰 배경")
def one(a, b, n=1):
    global h
    assert h.count(a) >= 1, a; h = h.replace(a, b)
# 뜻에 따라 따로 바꿀 곳
one("color-scheme:dark", "color-scheme:light")
one("rgba(214,114,214,'+(.12+al*.7)", "rgba(214,114,214,'+(.10+al*.5)"); one("rgba(94,227,156,'+(.12+al*.6)", "rgba(60,190,125,'+(.10+al*.5)")
h = h.replace("rgba(214,114,214,'+", "@@M").replace("rgba(60,190,125,'+", "@@G")
one("M:'#9d9bb8',g:", "M:'#73788f',g:"); one("--vM:#9d9bb8", "--vM:#73788f"); one("x.fillStyle='#13141f'", "x.fillStyle='#ffffff'"); one("i===2?COL.t:'#13141f'", "i===2?COL.t:'#ffffff'")
one("color:#0e1a14", "color:#fff"); one("color:#fff;border-left:3px", "color:var(--text);border-left:3px"); one(".quiz .q>p{margin:0 0 8px;color:#fff}", ".quiz .q>p{margin:0 0 8px;color:var(--text)}")
one("linear-gradient(180deg,#1b1533,#13141f)", "linear-gradient(180deg,#faf8ff,#ffffff)"); one("rgba(214,114,214,.20)", "rgba(163,43,163,.07)"); one("rgba(94,227,156,.10)", "rgba(11,122,75,.06)")
one("linear-gradient(180deg,rgba(37,40,58,.6),rgba(28,30,45,.9))", "#ffffff"); one("%239d9bb8", "%235a6078")
one("rgba(150,100,230,.22)", "rgba(116,64,208,.10)"); one("rgba(199,166,255,.45)", "rgba(116,64,208,.45)")
h = re.sub(r"rgba\(0,0,0,\.(4|45|35)\)", "rgba(29,36,51,.14)", h)
HEX = {"#13141f": "#ffffff", "#1c1e2d": "#f7f8fb", "#25283a": "#eef0f6", "#363a52": "#d5dae6", "#15172a": "#fafbfd", "#22253a": "#ffffff", "#120f22": "#ffffff",
       "#eceaf3": "#1d2433", "#9d9bb8": "#596078", "#d672d6": "#a32ba3", "#5ee39c": "#0b7a4b", "#f0604d": "#c93a26", "#f1b646": "#8f5d00", "#82b8ff": "#1f5fbf",
       "#b07cff": "#7440d0", "#ff86b8": "#b9296f", "#ef5b5b": "#c53030", "#57d0dc": "#0b7285", "#7fd1a8": "#2a8a60", "#e6a06b": "#b85c1c", "#5c5a75": "#dfe2ea",
       "#c9c7dd": "#6b7080", "#ef8f6b": "#c2552b", "#b9a6e8": "#7a5cc4", "#c7a6ff": "#6b3fc0"}
h = re.sub("|".join(HEX), lambda m: HEX[m.group(0)], h)
RGB = {"236,234,243": "29,36,51", "157,155,184": "89,96,120", "94,227,156": "11,122,75", "214,114,214": "163,43,163", "240,96,77": "201,58,38", "241,182,70": "200,135,10", "130,184,255": "31,95,191", "28,30,45": "255,255,255", "19,20,31": "255,255,255"}
for a, b in RGB.items(): h = h.replace(f"rgba({a},", f"rgba({b},")
h = h.replace("@@M", "rgba(214,114,214,'+").replace("@@G", "rgba(60,190,125,'+")
p.write_text(h, encoding="utf-8"); print("흰 배경 적용", p.name)
