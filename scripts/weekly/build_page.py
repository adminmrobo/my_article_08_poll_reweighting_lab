"""data/weekly/*.csv → results/weekly.json, weekly.html.  python scripts/weekly/build_page.py [자료 폴더] [출력 html]"""
import json, sys
from pathlib import Path
from aggregate import *
sys.path.insert(0, str(ROOT/"scripts"))
from page_common import CSS, FONT
src = Path(sys.argv[1]) if len(sys.argv) > 1 else DATA
out = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT/"weekly.html"
P, V = load(src); err = check(P, V)
if err: sys.exit("자료 점검 실패\n"+"\n".join(err))
R = build(P, [r for r in V if r["항목"] in ("민주당", "국민의힘", "지지정당없음")]); kinds = {}
for r in V: kinds.setdefault(r["등록번호"], set()).add(r["구분"])
R["polls"] = [{**{k: r[k] for k in POLL_COLS}, "주": week(r["조사종료"]), "계열": mode(r["방식"]), "구분": [k for k in GROUPS if k in kinds.get(r["등록번호"], ())]} for r in P]
R["groups"] = GROUPS; R["asof"] = max(r["조사종료"] for r in P)
R["source"] = json.loads((src/"source.json").read_text(encoding="utf-8")) if (src/"source.json").exists() else None
R["synthetic"] = (src/"SYNTHETIC").exists()
txt = json.dumps(R, ensure_ascii=False, separators=(",", ":"))
if src == DATA: (ROOT/"results/weekly.json").write_text(txt, encoding="utf-8")
T = (Path(__file__).parent/"template.html").read_text(encoding="utf-8")
paths = (DATA/"region_paths.json").read_text(encoding="utf-8")
safe = lambda s: s.replace("</", "<\\/")
out.write_text(T.replace("/*CSS*/", CSS).replace("<!--FONT-->", FONT).replace("/*DATA*/null", safe(txt)).replace("/*MAP*/null", safe(paths)), encoding="utf-8")
print(out.name, len(P), "건,", len(R["weeks"]), "주, 지역·성별·연령 표가 있는 조사", sum(len(k-{"전체"}) > 0 for k in kinds.values()), "건")
