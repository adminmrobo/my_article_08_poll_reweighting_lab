"""오마이뉴스 22대 선거구 경계(GeoJSON)를 페이지용 SVG 경로로 줄인다. 사용: python scripts/prep_map.py 2024_22_Elec_simplify.json"""
import csv, json, math, re, sys
from pathlib import Path
import shapely
from shapely.geometry import shape
ROOT = Path(__file__).resolve().parent.parent
AB = {"서울특별시":"서울","부산광역시":"부산","대구광역시":"대구","인천광역시":"인천","광주광역시":"광주","대전광역시":"대전","울산광역시":"울산","세종특별자치시":"세종","경기도":"경기","강원특별자치도":"강원","충청북도":"충북","충청남도":"충남","전북특별자치도":"전북","전라남도":"전남","경상북도":"경북","경상남도":"경남","제주특별자치도":"제주"}
keys = list(dict.fromkeys((r["sido"], r["district"]) for r in csv.DictReader(open(ROOT/"data/assembly/nec2024_constituency_votes.csv", encoding="utf-8-sig"))))
def n2(s):
    s = s.replace("세종특별자치시", "세종"); s = re.sub(r"[\s·]", "", s); suf = s[-1] if s[-1] in "갑을병정무" else ""; b = s[:-1] if suf else s
    return re.sub(r"[시군구]", "", b)+suf
G = json.load(open(sys.argv[1], encoding="utf-8"))["features"]
idx = {}
for i, f in enumerate(G): idx.setdefault((f["properties"]["SIDO"], n2(f["properties"]["SGG"])), []).append(i)
order = []; miss = []
for sd, d in keys:
    c = idx.get((AB[sd], n2(d)))
    if c and len(c) == 1: order.append(c[0])
    else: order.append(None); miss.append((sd, d, c))
left = [f["properties"]["SIDO_SGG"] for i, f in enumerate(G) if i not in order]; print("못 붙인 곳", miss, left)
g = shapely.coverage_simplify([shapely.make_valid(shape(f["geometry"])) for f in G], 0.006)
X0, Y1, K = 124.5, 38.7, 170; cs = math.cos(math.radians(36.3)); out = []; mv = 0
for o in order:
    if o is None: out.append(""); continue
    p = g[o]; polys = list(p.geoms) if p.geom_type == "MultiPolygon" else [q for q in (p.geoms if hasattr(p, "geoms") else [p]) if q.geom_type == "Polygon"]
    A = max(q.area for q in polys); s = ""
    for q in polys:
        if q.area < A*.02 and q.area < .0006: continue
        pt = [(round((x-X0)*cs*K, 1), round((Y1-y)*K, 1)) for x, y in q.exterior.coords]
        s += "M"+"L".join(f"{x:g} {y:g}" for x, y in pt[:-1])+"Z"
    out.append(s)
(ROOT/"data/assembly/map_paths.json").write_text(json.dumps(out), encoding="utf-8"); print(sum(map(len, out))//1024, "KB", sum(1 for x in out if not x))
xs = [float(v) for s in out for v in re.findall(r"[ML]([\d.]+) ", s)]; ys = [float(v) for s in out for v in re.findall(r" ([\d.]+)", s)]; print(min(xs), max(xs), min(ys), max(ys))
c = [i for i, k in enumerate(keys) if k[0] in ("서울특별시","인천광역시","경기도")]
xs = [float(v) for i in c for v in re.findall(r"[ML]([\d.]+) ", out[i])]; ys = [float(v) for i in c for v in re.findall(r" ([\d.]+)", out[i])]; print(min(xs), max(xs), min(ys), max(ys))
