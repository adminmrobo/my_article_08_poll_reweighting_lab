"""행정안전부 주민등록 5세별 인구(읍면동, 2023년)를 제22대 선거구 254곳에 붙인다 → cons_age.json
사용: python scripts/prep_constituency_age.py <kosis_2023.csv> <dong_panel.csv> <nec_2024.csv> <출력 cons_age.json> [출력 constituency_age5_2023.csv]
  kosis_2023.csv  KOSIS 행정구역(읍면동)별/5세별 주민등록인구 (CP949)
  dong_panel.csv  읍면동 → 제22대 선거구 대응표 (github.com/weidkadf/elected28 data/dong_panel.csv)
이름이 맞지 않은 읍면동 45곳은 개표 자료와 시군구로 채웠고, 두 선거구에 걸친 7곳은 인구를 반씩 나눴다."""
import sys
import csv,collections,re,json
rows=list(csv.reader(open(sys.argv[1],encoding='cp949',errors='replace')))
h=[r for r in rows if len(r)>=8][1:]
SI={'강원도':'강원특별자치도','전라북도':'전북특별자치도'}
nm={}; pop=collections.defaultdict(lambda:collections.defaultdict(lambda:[0,0]))
for r in h:
    c=r[0].strip("'"); nm[c]=r[1].strip()
    m=re.match(r'(\d+)',r[3]); 
    if r[2].strip("'")=='0' or not m: continue
    a=int(m.group(1)); pop[c][a]=[float(r[6] or 0),float(r[7] or 0)]
norm=lambda s:re.sub(r'[\s·.,ㆍ・]','',s).replace('제','')
def n2(s): return re.sub(r'[\s·.,ㆍ・]','',s)
panel=list(csv.DictReader(open(sys.argv[2],encoding='utf-8-sig')))
P={}
for r in panel: P[(r['sido'],n2(r['sigungu']),norm(r['dong']))]=r['district_2024']
nec=collections.defaultdict(lambda:collections.defaultdict(set))
for r in csv.reader(open(sys.argv[3],encoding='cp949')):
    nec[r[0]][norm(r[2])].add(r[1])
sggd=collections.defaultdict(set)
for r in panel: sggd[(r['sido'],n2(r['sigungu']))].add(r['district_2024'])
res={}; miss=[]
for c in pop:
    if len(c)!=10: continue
    sd=nm[c[:2]]; sd=SI.get(sd,sd)
    sg=n2(nm.get(c[:5],'')); 
    cand=[sg]
    # 일반구: 상위 시 이름 붙이기
    par=c[:4]+'0'
    if par in nm and par!=c[:5]: cand.append(n2(nm[par])+sg); cand.append(n2(nm[par]))
    d=norm(nm[c]); hit=None
    for s in cand:
        if (sd,s,d) in P: hit=P[(sd,s,d)];break
    if not hit:
        for s in cand:
            if len(sggd.get((sd,s),()))==1: hit=next(iter(sggd[(sd,s)]));break
    if not hit:
        S=set().union(*[sggd.get((sd,s),set()) for s in cand]); 
        q=nec[sd][d]&S if S else nec[sd][d]
        if len(q)==1: hit=next(iter(q))
    if hit: res[c]=(sd,hit)
    else: miss.append((c,sd,sg,nm[c],sum(sum(v) for v in pop[c].values())))
print(len(res),len(miss),sum(m[4] for m in miss)); print(miss[:60])
print(len(set(res.values())))
# 남은 읍면동 채우기
man={'심곡동':'부천시갑','부천동':'부천시갑','신중동':'부천시을','대산동':'부천시병','범안동':'부천시병'}
left=[]
for c,sd,sg,name,p in miss:
    if sg=='부천시' and name in man: res[c]=(sd,man[name]);continue
    b=norm(re.sub(r'(읍|면)\S*출장소$',r'\1',name))
    stem=sg if len(sg)>2 else sg
    sgg=n2(nm.get(c[:4]+'0','')) or sg
    C=[x for x in nec[sd][b] if sg in x or sgg in x or sg[:-1] in x]
    if len(C)==1: res[c]=(sd,C[0]);continue
    sib={res[k] for k in res if k[:5]==c[:5]}
    left.append((c,sd,sg,name,p,C,[s[1] for s in sib]))
print('left',left)
for x in ('부천시갑','부천시을','부천시병'): print(x,[d for d in nec['경기도'] if x in nec['경기도'][d]])
# 같은 시군구가 한 선거구뿐이면 그곳, 둘이면 인구 절반씩 (관양·중흥 등 3곳)
half={}
for c,sd,sg,name,p,C,S in left:
    if len(S)==1: res[c]=(sd,S[0])
    else: half[c]=[(sd,s) for s in S]
bc=[c for c in pop if nm[c]=='부천동' and len(c)==10][0]; res.pop(bc,None); half[bc]=[('경기도','부천시갑'),('경기도','부천시병')]
print('half',[(nm[c],half[c]) for c in half])
# 산출: 선거구 × (시군구코드) × 성 × 연령6 (18세 이상)
import collections
out=collections.defaultdict(lambda:collections.defaultdict(lambda:[0.0]*12))
B2=lambda a:None
coh=collections.defaultdict(float)
for c in pop:
    if len(c)!=10: continue
    T=[(res[c],1.0)] if c in res else [(x,1/len(half[c])) for x in half[c]]
    for g,(m,f) in pop[c].items():
        w=0.4 if g==15 else 1
        if g<15: continue
        k=0 if g<30 else 1 if g<40 else 2 if g<50 else 3 if g<60 else 4 if g<70 else 5
        for t,r in T:
            out[t][c[:5]][k]+=m*w*r; out[t][c[:5]][6+k]+=f*w*r
P0=pop['00']; 
print('nat adult',sum(sum(P0[g])*(0.4 if g==15 else 1) for g in P0 if g>=15))
print({g:sum(P0[g]) for g in P0})
json.dump({'cons':[[t[0],t[1],{k:[round(x,1) for x in v] for k,v in d.items()}] for t,d in sorted(out.items())],'names':{k:v for k,v in nm.items() if len(k)<=5}},open(sys.argv[4],'w'),ensure_ascii=False)
print(len(out), sum(sum(v) for d in out.values() for v in d.values()))
if len(sys.argv) > 5:                       # 2028년 인구 추정용: 선거구 × 5세 구간(남녀 합)
    G5 = list(range(10, 105, 5)); a5 = collections.defaultdict(lambda: [0.0]*len(G5))
    for c in pop:
        if len(c) != 10: continue
        for t, r in ([(res[c], 1.0)] if c in res else [(x, 1/len(half[c])) for x in half[c]]):
            for j, g in enumerate(G5): a5[t][j] += sum(pop[c].get(g, [0, 0]))*r
    with open(sys.argv[5], "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f); w.writerow(["sido", "district"]+[f"{g}-{g+4}" if g < 100 else "100+" for g in G5]); w.writerows([[*t, *[round(x, 1) for x in v]] for t, v in sorted(a5.items())])
