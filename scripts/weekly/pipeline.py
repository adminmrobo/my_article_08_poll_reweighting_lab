"""inbox/에 올린 파일을 읽어 주간 여론조사 자료와 페이지를 갱신한다. GitHub Actions가 실행하고, PC에서도 돌릴 수 있다.

  python scripts/weekly/pipeline.py            inbox/ 처리
  python scripts/weekly/pipeline.py --check    자료를 바꾸지 않고 inbox/ 파일이 읽히는지만 확인

올릴 수 있는 것: 여심위 '여론조사결과 주요 데이터' 엑셀(전국 값), 한국갤럽·리얼미터 결과표 PDF(지역·성별·연령대 값).
파일마다 따로 처리한다. 검산을 통과한 파일만 자료에 들어가고 inbox/에서 지운다. 실패한 파일은 그대로 두고 까닭을 보고한다.
"""
import json, os, re, subprocess, sys
from schema import *
from aggregate import check, load
from import_tables import read_table
from update import merge, parse, write
INBOX = ROOT/"inbox"; CHECKS = DATA/"checks.json"

def main(dry):
    ok, bad = [], []; files = sorted((f for f in INBOX.iterdir() if f.is_file() and f.name not in ("README.md", ".gitkeep")), key=lambda f: (f.suffix.lower() != ".xlsx", f.name))
    C = json.loads(CHECKS.read_text(encoding="utf-8")) if CHECKS.exists() else {}
    for f in files:
        try:
            if f.suffix.lower() == ".xlsx":
                if dry: ok.append((f.name, f"조사 {len(parse(f.read_bytes())[0]):,}건을 읽음"))
                else:
                    n, notes = merge(f.read_bytes(), {"글": f.name}); ok.append((f.name, f"새 조사 {n}건"+"".join("; "+x for x in notes)))
            elif f.suffix.lower() == ".pdf":
                P, V = load(); p, new, c = read_table(f, P, V); i = p["등록번호"]
                old = {(r["집단"], r["항목"]): float(r["값"]) for r in V if r["등록번호"] == i and r["구분"] != "전체"}
                diff = sum(1 for r in new if (r["집단"], r["항목"]) in old and abs(old[r["집단"], r["항목"]]-float(r["값"])) > 1e-9)
                V = [r for r in V if r["구분"] == "전체" or r["등록번호"] != i]+new; e = check(P, V)
                if e: raise ValueError("; ".join(e[:5]))
                if not dry: write(DATA/"values.csv", VAL_COLS, V); C[i] = c
                ok.append((f.name, f"{p['기관']} {p['조사종료']} 조사(등록번호 {i}), 값 {len(new)}개, 검산 통과"+(f". 전에 있던 값 가운데 {diff}개가 바뀜" if diff else "")))
            else: raise ValueError("엑셀(.xlsx)이나 PDF가 아닙니다")
            if not dry: f.unlink()
        except Exception as e: bad.append((f.name, str(e) if isinstance(e, ValueError) else f"읽지 못했습니다 ({type(e).__name__}: {e})"))
    if ok and not dry:
        CHECKS.write_text(json.dumps(dict(sorted(C.items())), ensure_ascii=False, indent=1)+"\n", encoding="utf-8")
        for s in ("test_weekly.py", "build_page.py", "build_check.py"): subprocess.run([sys.executable, str(Path(__file__).parent/s)], check=True)
    esc = lambda s: re.sub(r"[|<>\n]", " ", s)
    L = ["# 주간 여론조사 갱신 보고", "", f"읽은 파일 {len(ok)}개, 읽지 못한 파일 {len(bad)}개", ""]
    if ok: L += ["| 반영한 파일 | 내용 |", "|---|---|"]+[f"| {esc(a)} | {esc(b)} |" for a, b in ok]+[""]
    if bad: L += ["| 반영하지 못한 파일 | 까닭 |", "|---|---|"]+[f"| {esc(a)} | {esc(b)} |" for a, b in bad]+["", "이 파일들은 자료에 들어가지 않았습니다. 기존 값은 그대로입니다."]
    t = "\n".join(L)+"\n"; print(t)
    if os.environ.get("GITHUB_STEP_SUMMARY"): open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8").write(t)
    return bool(bad)

if __name__ == "__main__": sys.exit(main("--check" in sys.argv))
