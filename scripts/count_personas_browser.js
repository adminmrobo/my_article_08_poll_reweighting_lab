// NVIDIA Nemotron-Personas-Korea 원자료 1,000,000행을 브라우저에서 센 코드 (2026-12-30 실행).
// 원자료는 약 2GB라 저장소에 넣지 않았다. 필요한 다섯 항목만 읽어 집계표(data/raw/persona/persona_counts.json)를 만든다.
// 실행: https://datasets-server.huggingface.co/is-valid?dataset=nvidia/Nemotron-Personas-Korea 를 열고 개발자 도구 콘솔에 붙여 넣는다.
// 결과 문자열의 SHA-256 앞 12자리는 876342ac3a22 였다.
const H = await import('https://cdn.jsdelivr.net/npm/hyparquet@1.8.0/+esm');
const C = await import('https://cdn.jsdelivr.net/npm/hyparquet-compressors@1.0.0/+esm');
const E = {'무학':0,'초등학교':0,'중학교':0,'고등학교':1,'2~3년제 전문대학':2,'4년제 대학교':3,'대학원':3};
const A = {}, B = {}; let N = 0;
for (let i = 0; i < 9; i++) {
  const url = `https://huggingface.co/datasets/nvidia/Nemotron-Personas-Korea/resolve/refs%2Fconvert%2Fparquet/default/train/000${i}.parquet`;
  const file = await H.asyncBufferFromUrl({url});
  const rows = await H.parquetReadObjects({file, columns: ['sex','age','education_level','district','province'], compressors: C.compressors});
  for (const r of rows) {
    const g = Math.min(5, Math.max(0, Math.floor(Number(r.age)/10) - 2)), s = r.sex === '남자' ? 0 : 1, e = E[r.education_level];
    (A[r.district] = A[r.district] || Array(12).fill(0))[s*6+g]++;              // 시군구: 성2 × 나이6
    (B[r.province] = B[r.province] || Array(48).fill(0))[(s*6+g)*4+e]++;        // 시도: 성2 × 나이6 × 학력4
  }
  N += rows.length; console.log(i, N);
}
console.log(JSON.stringify({A, B}));
