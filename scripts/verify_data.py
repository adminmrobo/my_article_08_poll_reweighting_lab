"""저장소의 원본 자료(data/raw)에서 가공 자료를 다시 만들어 지금 값과 같은지 확인한다. 사용: python scripts/verify_data.py"""
import csv, hashlib, math, statistics as st, subprocess, sys, tempfile, shutil
from pathlib import Path
R = Path(__file__).resolve().parent.parent; W = R/"data/raw"; ok = True
def say(n, c): global ok; ok &= bool(c); print("같음" if c else "다름", n)
man = list(csv.DictReader(open(W/"MANIFEST.csv", encoding="utf-8-sig")))
say(f"원본 파일 해시 {len(man)}개", all(hashlib.sha256((R/m["파일"]).read_bytes()).hexdigest() == m["sha256"] for m in man))
T = Path(tempfile.mkdtemp()); (T/"scripts").mkdir(); (T/"data/assembly").mkdir(parents=True); (T/"data/persona").mkdir()
for s in ("prep_assembly_inputs.py", "prep_constituency_age.py"): shutil.copy(R/"scripts"/s, T/"scripts")
nec = W/"nec/nec_assembly_20240410.csv"
run = lambda *a: subprocess.run([sys.executable, *map(str, a)], check=True, stdout=subprocess.DEVNULL)
run(T/"scripts/prep_constituency_age.py", W/"kosis/kosis_age5_dong_2023.csv", W/"compiled/dong_to_district2024.csv", nec, T/"age.json", T/"data/assembly/constituency_age5_2023.csv")
run(T/"scripts/prep_assembly_inputs.py", nec, W/"nec/nec_presidential_20250603.csv", T/"age.json", W/"persona/persona_counts.json")
for f in ("assembly/nec2024_constituency_votes.csv", "assembly/constituency_age_kosis2023.csv", "assembly/constituency_age5_2023.csv", "nec_pres2025_sido.csv", "persona/persona_sigungu_sex_age.csv", "persona/persona_sido_sex_age_edu.csv"):
    say("data/"+f, (T/"data"/f).read_bytes() == (R/"data"/f).read_bytes())
lg = lambda p: math.log(p/(1-p)); d = []
for r in csv.DictReader(open(W/"compiled/district_two_party_2024_2026.csv", encoding="utf-8-sig")):
    a, b = r["gen2024_two_party_dem"], r["gov2026_two_party_dem"]
    if a and b and .1 < float(a) < .9 and .1 < float(b) < .9: d.append(lg(float(b))-lg(float(a)))
say(f"선거구별 흔들림 {st.stdev(d):.3f} ({len(d)}곳)", round(st.stdev(d), 3) == .227)
shutil.rmtree(T); sys.exit(not ok)
