"""results/results.json 을 X1_poll_reweighting.html 에 싣는다 (본문 숫자는 페이지가 이 자료에서 읽는다). 사용: python scripts/update_x1_page.py"""
import json, re
from pathlib import Path
R = Path(__file__).resolve().parent.parent; p = R/"X1_poll_reweighting.html"; h = p.read_text(encoding="utf-8")
d = json.loads((R/"results/results.json").read_text(encoding="utf-8"))
for g in ("by_K", "by_bias_sd"):
    for v in d["backtest"][g].values(): v.pop("example", None)
js = json.dumps(d, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
h, n = re.subn(r'(<script type="application/json" id="pollcal-results">).*?(</script>)', lambda m: m.group(1)+js+m.group(2), h, count=1, flags=re.S); assert n == 1
k = d["benchmark"]["S4"]["scenario"]["mA"]
h, n = re.subn(r'(id="sL"[^>]*value=")[\d.]+("[^>]*><span class="val" id="vL">)[\d.]+배', lambda m: f"{m.group(1)}{k:.2f}{m.group(2)}{k:.2f}배", h); assert n == 1
p.write_text(h, encoding="utf-8"); print("X1 갱신, 강성 A층 배율", k)
