"""시나리오 2·3에 쓸 표를 원자료에서 뽑는다. 사용: python scripts/prep_scenarios23.py <갤럽2026.txt> <갤럽2024.txt> <elected28 폴더>
갤럽 두 파일은 여심위 등록 자료(17414, 13808)의 '월별·연간 통합' PDF를 pdftotext -layout 으로 바꾼 것이다."""
import collections, csv, re, sys
from pathlib import Path
D = Path(__file__).resolve().parent.parent/"data/assembly"; g26, g24, e28 = sys.argv[1:4]
def anc(l): return re.search(r"\d,?\d*\s+\d,?\d*(?=\s+\d+%)", l).end()      # 사례수 끝자리: 줄마다 앞부분 길이가 달라 여기서부터 잰다
WANT = {"전체": "전체", "광주/전라": "호남", "전남광주/전북": "호남", "40대": "40대", "50대": "50대", "자영업": "자영업", "직업별 자영업": "자영업"}
COLS = {"2026": ["민주당", "국민의힘", "조국혁신당", "진보당", "개혁신당"], "2024": ["민주당", "국민의힘", "녹색정의당", "새로운미래", "개혁신당", "자유통일당", "조국혁신당", "진보당"]}
rows = []
def pages(f, y):
    for n, p in enumerate(Path(f).read_text(encoding="utf-8").split("\f"), 1):
        m = re.search(r"^\s*(\d+)월\(.*?통합", p, re.M)
        if not m or "진보당" not in p[:900] or "더불어" not in p[:900]: continue
        if y == "2024" and m[1] != "3": continue
        L = [l for l in p.split("\n") if re.search(r"\d,?\d* +\d,?\d* +\d+% *\d+%", l)]
        # 비어 있는 자리가 있으므로, 값이 모두 있는 '전체' 줄의 자리(오른쪽 끝)를 기준으로 열을 맞춘다
        ref = [t.end()-anc(l) for l in L if l.split()[0] == "전체" for t in re.finditer(r"[\d.]+%", l)]
        for l in L:
            k = re.sub(r"\s{2,}.*", "", l.strip()); k = WANT.get(k)
            if not k: continue
            v = dict.fromkeys(COLS[y], 0)
            for t in re.finditer(r"[\d.]+%", l):
                e = t.end()-anc(l); j = min(range(len(ref)), key=lambda j: abs(ref[j]-e))
                if j < len(COLS[y]): v[COLS[y][j]] = float(t[0][:-1])
            un = float(re.findall(r"([\d.]+)%", l)[-1]); c = int(re.search(r"\s(\d,?\d+)\s+\d,?\d+\s", l)[1].replace(",", ""))
            rows.append([f"{y}-{int(m[1]):02d}", k, c]+[int(v.get(p, 0)) for p in ("민주당", "국민의힘", "조국혁신당", "진보당", "개혁신당")]+[int(un), f"한국갤럽 {y}년 월별·연간 통합 PDF {n}쪽 (여심위 등록 {dict([('2026','17414'),('2024','13808')])[y]})"])
pages(g24, "2024"); pages(g26, "2026")
def out(n, h, r):
    with open(D/n, "w", newline="", encoding="utf-8-sig") as f: w = csv.writer(f); w.writerow(h); w.writerows(r)
    print(n, len(r))
out("gallup_groups_2026.csv", ["월", "집단", "사례수", "민주당", "국민의힘", "조국혁신당", "진보당", "개혁신당", "무당층", "출처"], rows)
nz = lambda s: re.sub(r"\s", "", s); GJ = {"동구", "서구", "남구", "북구", "광산구"}; M = {}
for r in csv.DictReader(open(D.parent/"raw/compiled/dong_to_district2024.csv", encoding="utf-8-sig")): M[(r["sido"], nz(r["sigungu"]), r["dong"])] = r["district_2024"]
T = collections.OrderedDict(); N = collections.Counter()
for r in csv.DictReader(open(Path(e28)/"data/raw/nec_local_governor_20260603.csv", encoding="utf-8-sig")):
    v = int((r["득표수"] or "0").replace(",", "")); k = r["후보자"].strip(); s, g = r["시도명"], nz(r["구시군명"])
    if k in ("선거인수", "투표수"): N[k] += v
    if s not in ("전남광주통합특별시", "전북특별자치도"): continue
    a = "전북특별자치도" if s[:2] == "전북" else "광주광역시" if g in GJ else "전라남도"
    d = M.get((a, g, r["읍면동명"])) or M.get((s, g, r["읍면동명"])) or "선거구를 나누지 못한 표(거소·관외 등)"
    for q in (d, "합계"): T.setdefault((a, q), collections.Counter())[k] += v
R = [["전국", "합계", N["선거인수"], N["투표수"], "", "", "", "", "", ""]]
for (a, d), c in sorted(T.items()):
    x = sorted(((v, k) for k, v in c.items() if k not in ("선거인수", "투표수", "기권자수") and "무효" not in k), reverse=True)
    dm = next(v for v, k in x if k.startswith("더불어민주당")); pp = next(v for v, k in x if k.startswith("국민의힘")); o = next((v, k) for v, k in x if not k.startswith(("더불어민주당", "국민의힘")))
    R.append([a, d, c["선거인수"], c["투표수"], sum(v for v, _ in x), dm, pp, o[1], o[0], x[0][1]])
out("honam_2026_governor.csv", ["시도", "2024 선거구", "선거인수", "투표수", "유효표", "더불어민주당", "국민의힘", "그 밖 1위 후보", "그 밖 1위 득표", "1위"], R)
Y = collections.OrderedDict()
for r in csv.DictReader(open(Path(e28)/"data/raw/nec_local_mayor_20260603.csv", encoding="utf-8-sig")):
    if r["시도명"] in ("전북특별자치도", "전라남도"): Y.setdefault((r["시도명"], re.sub(r"^전주시.*", "전주시", nz(r["구시군명"]))), collections.Counter())[r["후보자"].strip()] += int((r["득표수"] or "0").replace(",", ""))
R = []
for (a, g), c in sorted(Y.items()):
    x = sorted(((v, k) for k, v in c.items() if k not in ("선거인수", "투표수", "기권자수") and "무효" not in k), reverse=True); t = sum(v for v, _ in x)
    R.append([a, g, c["선거인수"], c["투표수"], x[0][1].split()[0], x[0][1].split()[-1], round(100*x[0][0]/t, 1), x[1][1] if len(x) > 1 else "", round(100*x[1][0]/t, 1) if len(x) > 1 else ""])
out("honam_2026_mayor.csv", ["시도", "시군", "선거인수", "투표수", "1위 정당", "1위 후보", "1위 득표율", "2위", "2위 득표율"], R)
U = "https://library.nec.go.kr/neweps/epdata/EP24/EBM2024/01/EBM0120240262/448/index.html"
out("nec2024_pr_honam.csv", ["시도", "선거인수", "투표수", "더불어민주연합", "국민의미래", "조국혁신당", "출처"], [["광주광역시", 1199920, 818073, 289174, 46027, 380490, U], ["전북특별자치도", 1517738, 1022298, 370578, 83250, 448387, U], ["전라남도", 1565232, 1080060, 412787, 68678, 455123, U]])
S = "국가데이터처 2026년 8월 경제활동인구조사 비임금근로 및 비경제활동인구 부가조사 4쪽"
out("self_employed_202608.csv", ["나이", "고용원이 있는 자영업자(천 명)", "고용원이 없는 자영업자(천 명)", "무급가족종사자(천 명)", "출처"], [["40대", 365, 756, 92, S], ["50대", 464, 1065, 200, S]])
