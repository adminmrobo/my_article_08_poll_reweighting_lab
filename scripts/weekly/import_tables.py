"""여심위에 등록된 결과표 PDF에서 지역·성별·연령대 정당 지지도를 옮긴다 (한국갤럽, 리얼미터).

  python scripts/weekly/import_tables.py 17414.pdf 17416.pdf ...    파일 이름이 등록번호여야 한다

이 스크립트는 파일을 내려받지 않는다. 검산에 걸리면 저장하지 않고 멈춘다.
  1. 표의 전체 값이 여심위 주요 데이터의 전국 값과 같은가
  2. 지역·성별·연령대 값을 가중 사례수로 평균하면 전체 값으로 돌아가는가
"""
import re, subprocess, sys
import pdfplumber
from schema import *
from aggregate import check, load
from update import write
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

def verify(i, rows, nat, tol):
    seen = [r[:2] for r in rows]; assert len(seen) == len(set(seen)), (i, "집단이 겹침")
    T = next(r for r in rows if r[0] == "전체")
    for k in ("민주당", "국민의힘", "조국혁신당", "진보당", "개혁신당", "지지정당없음"):
        assert abs(T[4][k]-nat[k]) < .051, (i, k, "전국 값이 여심위 파일과 다름", T[4][k], nat[k])
    assert {r[1] for r in rows if r[0] == "성별"} == set(GROUPS["성별"]) and {r[1] for r in rows if r[0] == "연령"} == set(GROUPS["연령"]), (i, "빠진 집단")
    worst = 0
    for kind in ("지역", "성별", "연령"):
        R = [r for r in rows if r[0] == kind]; W = sum(r[3] for r in R); miss = 1-W/T[3]
        for k in SHOW:
            d = abs(sum(r[3]*r[4][k] for r in R)/W-T[4][k]); worst = max(worst, d if miss < .02 else 0)
            assert d < tol+100*max(0, miss)*.6, (i, kind, k, "가중 평균이 전체와 다름", round(d, 2))
    for r in rows: assert 97 <= sum(r[4].values()) <= 103, (i, r[:2], sum(r[4].values()))
    return worst

if __name__ == "__main__":
    P, V = load(); meta = {r["등록번호"]: r for r in P}; new = []
    for f in map(Path, sys.argv[1:]):
        i = f.stem; p = meta[i]; fn, tol = (gallup, 1.0) if "갤럽" in p["기관"] else (realmeter, .4) if "리얼미터" in p["기관"] else sys.exit(f"{i}: 아직 읽는 법이 없는 기관 {p['기관']}")
        rows = fn(f)
        nat = {r["항목"]: float(r["값"]) for r in V if r["등록번호"] == i and r["구분"] == "전체"}
        w = verify(i, rows, nat, tol); assert int(p["표본"]) == rows[0][2] or any(r[0] == "전체" and r[2] == int(p["표본"]) for r in rows), (i, "표본 수")
        print(i, p["기관"], p["조사종료"], "집단", len(rows)-1, "개, 검산 최대 차이", round(w, 2), "%p")
        new += [{"등록번호": i, "구분": k, "집단": g, "사례수": str(n), "항목": it, "값": str(v)} for k, g, n, _, x in rows if k != "전체" for it, v in x.items()]
    ids = {r["등록번호"] for r in new}; V = [r for r in V if r["구분"] == "전체" or r["등록번호"] not in ids]+new
    err = check(P, V)
    if err: sys.exit("점검 실패, 저장하지 않음\n"+"\n".join(err[:30]))
    write(DATA/"values.csv", VAL_COLS, V); print("저장", len(new), "값")
