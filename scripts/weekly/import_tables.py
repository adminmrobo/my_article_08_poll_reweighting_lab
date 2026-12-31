"""여심위에 등록된 결과표 PDF에서 지역·성별·연령대 정당 지지도를 옮긴다 (한국갤럽, 리얼미터).

pipeline.py가 불러 쓴다. 파일을 내려받지 않고, 검산에 걸리면 값을 돌려주지 않는다.
  1. 표의 전체 값이 여심위 주요 데이터의 전국 값과 같은가
  2. 지역·성별·연령대 값을 가중 사례수로 평균하면 전체 값으로 돌아가는가
"""
import hashlib, re, subprocess
import pdfplumber
from schema import *
SHOW = ["민주당", "국민의힘", "조국혁신당", "진보당", "개혁신당", "기타정당", "지지정당없음", "모름/무응답"]

def group(s):
    if s.replace(" ", "").strip("◈") == "전체": return "전체", "전체"
    for k, f in (("성별", sex), ("연령", age), ("지역", region)):
        if f(s): return k, f(s)

def lines(page):
    L = []
    for w in sorted(page.extract_words(x_tolerance=3, keep_blank_chars=False), key=lambda w: (w["top"]+w["bottom"])/2):
        m = (w["top"]+w["bottom"])/2
        if L and abs(L[-1][0]-m) < 3: L[-1][1].append(w)
        else: L.append((m, [w]))
    out = []
    for _, x in L:                       # "1"+",000"처럼 맞닿은 조각을 붙인다
        r = []
        for w in sorted(x, key=lambda w: w["x0"]):
            if r and w["x0"]-r[-1]["x1"] < .6: r[-1] = {**r[-1], "text": r[-1]["text"]+w["text"], "x1": w["x1"]}
            else: r.append(dict(w))
        out.append(r)
    return out

def realmeter(path):
    """pdfplumber로는 글자가 안 나오는 파일이 있어 pdftotext(poppler)를 쓴다."""
    out = []; t = subprocess.run(["pdftotext", "-layout", str(path), "-"], capture_output=True, check=True).stdout.decode("utf-8", "replace")
    assert t.count("◈ 정당 지지도") == 1 and "귀하께서는 다음 중 어느 정당을 지지" in t, "정당 지지도 표를 찾지 못함"
    for ln in t.split("◈ 정당 지지도")[1].split("\f")[0].splitlines():
        m = re.match(r"^(.*?)\(\s*([\d,]+)\)\s*\(\s*([\d,]+)\)\s*(.*)$", ln)
        if not m: continue
        g = group(re.sub(r"^\s*(지역|성별|연령)\s+(?=\S)", "", m[1]).strip()); v = [float(x) for x in m[4].split()]
        if not g: continue
        assert len(v) == 9, (ln, v)          # 마지막은 무당층(없음+잘 모름)
        assert abs(v[6]+v[7]-v[8]) < .15, (ln, "무당층 합")
        out.append((*g, int(m[2].replace(",", "")), int(m[3].replace(",", "")), dict(zip(SHOW, v[:8]))))
    return out

def gallup(path):
    pg = [p for p in pdfplumber.open(path).pages if re.search(r"귀하는 다음 중 어느 정당을 지지하십니까", p.extract_text() or "")]
    assert len(pg) == 1, "정당 지지도 표를 찾지 못함"
    rows = []
    for ws in lines(pg[0]):
        t = [w["text"] for w in ws]; k = next((i for i, x in enumerate(t) if re.fullmatch(r"[\d,]+", x) and i+1 < len(t) and re.fullmatch(r"[\d,]+", t[i+1])), None)
        if k: rows.append((" ".join(t[:k]), int(t[k].replace(",", "")), int(t[k+1].replace(",", "")), ws[k+2:]))
    # 열 위치: 표 전체의 % 값 오른쪽 끝 좌표를 모아 묶는다. 열은 민주·국힘·조국·진보·개혁·기본소득·사회민주·이외·무당층·없음·모름 11개
    xs = sorted(w["x1"] for r in rows for w in r[3] if re.fullmatch(r"[\d.]+%", w["text"])); C = [[xs[0]]]
    for x in xs[1:]:
        if x-C[-1][-1] > 7: C.append([x])
        else: C[-1].append(x)
    c = [sum(z)/len(z) for z in C]
    head = {}
    for ws in lines(pg[0]):
        for w in ws:
            for n in ("민주당", "진보당", "혁신당", "소득당", "無黨層", "거절"):
                if w["text"] == n: head.setdefault(n, []).append(w["x1"])
    near = lambda x: min(range(len(c)), key=lambda i: abs(c[i]-x))
    lo, hi = near(max(head["無黨層"])), len(c)-1
    assert hi-lo == 2 and near(min(head["진보당"])) == 3 and near(min(head["혁신당"])) == 2, ("열 위치가 다름", c, head)
    out = []
    for lab, n, w, cells in rows:
        g = group(re.sub(r"^(지역별|성별|연령별)\s+", "", lab))
        if not g: continue
        if any(z["text"] == "-" for z in cells): continue        # 50명 미만은 보고서가 값을 싣지 않는다
        v = [0.]*len(c)                                          # 빈 자리는 응답자가 없다는 뜻
        for z in cells: v[near(z["x1"])] = float(z["text"].rstrip("%"))
        assert abs(v[lo+1]+v[lo+2]-v[lo]) <= 1.01, (lab, v)
        out.append((*g, n, w, dict(zip(SHOW, v[:5]+[sum(v[5:lo]), v[lo+1], v[lo+2]]))))
    return out

def need(ok, *msg):
    if not ok: raise ValueError(" ".join(map(str, msg)))

def identify(path, P):
    """결과표 안의 기관 이름과 조사 종료일로 여심위 조사 목록에서 등록번호를 찾는다."""
    r = subprocess.run(["pdftotext", "-layout", "-l", "4", str(path), "-"], capture_output=True)
    need(r.returncode == 0, "PDF로 열리지 않습니다")
    t = r.stdout.decode("utf-8", "replace"); m = re.search(r"조사\s*기간\s*:?\s*([^\n]+)", t)
    who = "한국갤럽" if "한국갤럽" in t[:6000] else "리얼미터" if "리얼미터" in t[:6000] else None
    need(who, "한국갤럽이나 리얼미터 결과표가 아닙니다. 다른 기관은 읽는 법을 먼저 더해야 합니다"); need(m, "조사 기간을 찾지 못했습니다")
    s = re.sub(r"\([월화수목금토일]\)", "", m[1]); y = mo = None; d = []
    for part in re.split(r"[~∼-]", s)[:2]:
        g = re.search(r"(?:(\d{4})년)?\s*(?:(\d{1,2})월)?\s*(\d{1,2})\s*일?", part.strip()); need(g, "조사 기간을 읽지 못했습니다:", m[1].strip())
        y = int(g[1]) if g[1] else y; new = int(g[2]) if g[2] else mo
        if mo and new < mo and not g[1]: y += 1
        mo = new; d.append(f"{y:04d}-{mo:02d}-{int(g[3]):02d}")
    hit = [p for p in P if who in p["기관"] and p["조사종료"] == d[-1] and p["조사시작"] == d[0]]
    need(hit, f"{who} {d[0]}~{d[-1]} 조사가 여심위 주요 데이터에 없습니다. 최신 주요 데이터 엑셀을 함께 올려 주세요")
    need(len(hit) == 1, f"{who} {d[-1]} 조사가 {len(hit)}건이라 하나로 정할 수 없습니다")
    return hit[0], who

def verify(i, rows, nat, sample, tol):
    """검산. 어긋나면 ValueError, 통과하면 확인표에 실을 값을 돌려준다."""
    seen = [r[:2] for r in rows]; need(len(seen) == len(set(seen)), "집단이 겹칩니다")
    T = next((r for r in rows if r[0] == "전체"), None); need(T, "전체 줄이 없습니다"); need(T[2] == sample, f"표본 수가 다릅니다: 결과표 {T[2]}, 여심위 {sample}")
    main = ("민주당", "국민의힘", "조국혁신당", "진보당", "개혁신당", "지지정당없음")
    for k in main: need(k in nat and abs(T[4][k]-nat[k]) < .051, f"{k} 전국 값이 다릅니다: 결과표 {T[4][k]}, 여심위 {nat.get(k)}")
    for kind in ("성별", "연령"): need({r[1] for r in rows if r[0] == kind} == set(GROUPS[kind]), f"{kind}에 빠진 집단이 있습니다")
    out = {}
    for kind in ("지역", "성별", "연령"):
        R = [r for r in rows if r[0] == kind]; need(R, f"{kind} 표가 없습니다"); W = sum(r[3] for r in R); miss = max(0, 1-W/T[3]); out[kind] = 0
        for k in SHOW:
            d = abs(sum(r[3]*r[4][k] for r in R)/W-T[4][k]); out[kind] = max(out[kind], round(d, 2))
            need(d < tol+100*miss*.6, f"{kind} 값을 평균하면 전체와 다릅니다: {k} {d:.2f}%p")
    for r in rows: need(97 <= sum(r[4].values()) <= 103, f"{r[1]} 값의 합이 {sum(r[4].values()):.1f}%입니다")
    return {"전국대조": {k: [T[4][k], nat[k]] for k in main}, "재현차이": out, "허용": tol}

def read_table(path, P, V):
    p, who = identify(path, P); i = p["등록번호"]; fn, tol = (gallup, 1.0) if who == "한국갤럽" else (realmeter, .4)
    try: rows = fn(path)
    except AssertionError as e: raise ValueError(f"표 모양이 달라져 읽지 못했습니다: {e}")
    nat = {r["항목"]: float(r["값"]) for r in V if r["등록번호"] == i and r["구분"] == "전체"}
    c = verify(i, rows, nat, int(p["표본"]), tol)
    c |= {"파일": Path(path).name, "sha256": hashlib.sha256(Path(path).read_bytes()).hexdigest(), "가중사례수": {r[1]: r[3] for r in rows if r[0] != "전체"}}
    new = [{"등록번호": i, "구분": k, "집단": g, "사례수": str(n), "항목": it, "값": str(v)} for k, g, n, _, x in rows if k != "전체" for it, v in x.items()]
    return p, new, c
