"""선거구 경계를 여론조사 권역 8개로 합쳐 SVG 경로로 저장한다. pip install shapely"""
import json, math
import shapely
from shapely.geometry import shape
from schema import ROOT, REGIONS, DATA
G = json.load(open(ROOT/"data/raw/map/2024_22_Elec_simplify.json", encoding="utf-8"))["features"]
known = {s for v in REGIONS.values() for s in v}; names = {f["properties"]["SIDO"] for f in G}
assert names == known, names ^ known
rg = [shapely.unary_union([shapely.make_valid(shape(f["geometry"])).buffer(.0008) for f in G if f["properties"]["SIDO"] in v]) for v in REGIONS.values()]
rg = shapely.coverage_simplify(rg, .012) if shapely.coverage_is_valid(rg) else [g.simplify(.006) for g in rg]
X0, Y1, K = 124.5, 38.7, 100; cs = math.cos(math.radians(36.3)); out = {}
for n, g in zip(REGIONS, rg):
    polys = [q for q in getattr(g, "geoms", [g]) if q.geom_type == "Polygon"]; A = max(q.area for q in polys); s = ""; big = max(polys, key=lambda q: q.area)
    for q in polys:
        if q.area < max(A*.004, .0015): continue
        for ring in [q.exterior, *[r for r in q.interiors if shapely.Polygon(r).area > .004]]:
            s += "M"+"L".join(f"{(x-X0)*cs*K:.1f} {(Y1-y)*K:.1f}" for x, y in list(ring.coords)[:-1])+"Z"
    c = big.representative_point(); out[n] = {"d": s, "x": round((c.x-X0)*cs*K, 1), "y": round((Y1-c.y)*K, 1)}
(DATA/"region_paths.json").write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")
print({k: (len(v["d"]), v["x"], v["y"]) for k, v in out.items()})
