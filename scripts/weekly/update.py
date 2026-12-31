"""여심위 '여론조사결과 주요 데이터' 최신 파일 하나를 받아 주간 자료를 갱신한다.

  python scripts/weekly/update.py             최신 글의 첨부파일을 받아 갱신
  python scripts/weekly/update.py 파일.xlsx    이미 받은 파일로 갱신

파일은 2023-10-30부터의 누적본이고 전국 값만 들어 있다. 그래서 한 번에 요청 두 번(목록, 파일)이면 된다.
여심위 robots.txt는 자동 수집을 막아 달라고 적고 있으므로, 이 스크립트는 다른 글이나 조사별 첨부파일을 돌아다니며 받지 않는다.
직접 넣은 지역·성별·연령 값은 그대로 둔다.
"""
import csv, hashlib, html, io, json, re, sys, urllib.request
from datetime import date
import openpyxl
from schema import *
from aggregate import check, load
BASE = "https://www.nesdc.go.kr"; LIST = BASE+"/portal/bbs/B0000025/list.do?menuNo=200500"
COL = {"등록번호": "등록번호", "조사기관": "기관", "의뢰자": "의뢰", "조사일자": "일자", "조사방법": "방식", "표본수(명)": "표본", "더불어민주당": "민주당"}

def latest():
    get = lambda u: urllib.request.urlopen(u, timeout=60).read()
    s = get(LIST).decode("utf-8", "replace")
    row = re.search(r'(?s)<p class="row tr">(.*?)</p>', s)[1]
    link = html.unescape(re.search(r'href="(/portal/cmm/fms/FileDown\.do[^"]+)"', row)[1])
    txt = re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", row))
    return get(BASE+link), {"글": re.search(r"\d{4}\.\d+\.\d+주차[^관]*", txt)[0].strip(), "등록일": re.search(r"\d{4}-\d\d-\d\d", txt)[0]}

def dates(s):
    """'23.10.31.~11.02.', '25.12.31./26.01.02.', '25.01.02.' → (시작, 종료)"""
    seq = []; y = mo = None
    for part in re.split(r"[~∼/,]", s):
        n = [int(x) for x in re.findall(r"\d+", part)]
        if not n: continue
        if len(n) == 3: y, mo, d = n
        elif len(n) == 2: mo, d = n
        else: d = n[0]
        seq.append(date(2000+y % 100, mo, d))
    return seq[0].isoformat(), seq[-1].isoformat()

def num(v):
    if v is None or str(v).strip() in ("", "-"): return None
    return round(float(str(v).replace("%", "").strip()), 2)

def parse(blob):
    P, V, bad, seen = [], [], [], {}
    for ws in openpyxl.load_workbook(io.BytesIO(blob), data_only=True):
        R = [list(r) for r in ws.iter_rows(values_only=True)]; clean = lambda v: re.sub(r"\s", "", str(v or ""))
        head = [COL.get(clean(b) or clean(a), clean(b) or clean(a)) for a, b in zip(R[0], R[1])]
        if head[0] != "등록번호" or not {"기관", "일자", "방식", "표본", "민주당", "국민의힘"} <= set(head): raise ValueError(f"머리글이 달라졌습니다: {ws.title}")
        for r in R[2:]:
            x = dict(zip(head, r)); i = clean(x["등록번호"])
            if not re.fullmatch(r"\d+", i):
                if any(clean(v) for v in r): bad.append((ws.title, [clean(v) for v in r if clean(v)][:3]))
                continue
            t = lambda k: re.sub(r"\s+", " ", str(x.get(k) or "")).strip()
            try: a, b = dates(t("일자")); n = int(float(t("표본").replace(",", "")))
            except Exception as e: bad.append((i, t("일자"), t("표본"), repr(e))); continue
            row = [n, a, b]+[num(x.get(k)) for k in ITEMS]
            if i in seen:        # 2024년 4~5월 47건은 두 시트에 겹쳐 실려 있다
                diff = [(k, p, q) for k, p, q in zip(["표본", "시작", "종료"]+ITEMS, seen[i], row) if p != q and None not in (p, q) and k != "기타정당"]  # 기타정당은 앞 시트가 군소 정당을 따로 세어 범위가 다르다
                if diff: bad.append((i, "겹친 줄의 값이 다름, 앞 시트 값을 씀", diff))
                continue
            seen[i] = row
            P.append(dict(zip(POLL_COLS, [i, t("기관"), t("의뢰"), a, b, t("방식"), n, "여심위 여론조사결과 주요 데이터"])))
            for k in ITEMS:
                if num(x.get(k)) is not None: V.append(dict(zip(VAL_COLS, [i, "전체", "전체", n, k, num(x[k])])))
    return P, V, bad

def write(p, cols, rows):
    if cols == VAL_COLS:                 # 올린 순서와 상관없이 같은 파일이 나오게 한다
        ks = list(GROUPS); rows = sorted(rows, key=lambda r: (int(r["등록번호"]), ks.index(r["구분"]), GROUPS[r["구분"]].index(r["집단"]), ITEMS.index(r["항목"])))
    with open(p, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, cols); w.writeheader(); w.writerows(rows)

def merge(blob, src):
    """누적본으로 전국 값을 바꾸고, 결과표에서 옮긴 집단별 값은 남긴다. 새 조사 수를 돌려준다."""
    P, V, bad = parse(blob); ids = {r["등록번호"] for r in P}; old = load()
    keep = [r for r in old[1] if r["구분"] != "전체"]; kid = {r["등록번호"] for r in keep}
    last = max(r["조사종료"] for r in P); was = max((r["조사종료"] for r in old[0]), default="")
    if last < was: raise ValueError(f"지금 자료({was}까지)보다 오래된 파일입니다({last}까지)")
    P += [r for r in old[0] if r["등록번호"] not in ids and r["등록번호"] in kid]; gone = {r["등록번호"] for r in old[0]}-{r["등록번호"] for r in P}
    P.sort(key=lambda r: (r["조사종료"], int(r["등록번호"]))); V = [{k: str(v) for k, v in r.items()} for r in V]+keep
    err = check(P, V)
    if err: raise ValueError("점검 실패: "+"; ".join(err[:10]))
    write(DATA/"polls.csv", POLL_COLS, P); write(DATA/"values.csv", VAL_COLS, V)
    src = src | {"주소": LIST, "sha256": hashlib.sha256(blob).hexdigest(), "조사수": len(P), "마지막 조사종료": last}
    (DATA/"source.json").write_text(json.dumps(src, ensure_ascii=False, indent=1)+"\n", encoding="utf-8")
    return len(ids-{r["등록번호"] for r in old[0]}), [f"건너뜀 {b}" for b in bad]+([f"원본에서 사라진 조사 {sorted(gone)}"] if gone else [])

if __name__ == "__main__":
    blob, src = (Path(sys.argv[1]).read_bytes(), {"글": Path(sys.argv[1]).name}) if len(sys.argv) > 1 else latest()
    n, notes = merge(blob, src); print(src["글"], "새로 들어온 조사", n, "건"); print(*notes, sep="\n")
