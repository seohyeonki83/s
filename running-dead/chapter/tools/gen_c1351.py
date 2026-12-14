import pathlib
s = pathlib.Path('c1350.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("CH_LIM_CIV = 20 /* c1339: 30 → 20 */, CH_LIM_CIVT = 5,", "CH_LIM_CIV = 27 /* c1351: 20 → 27 (3분의 1 더) · c1339: 30 → 20 */, CH_LIM_CIVT = 3.75 /* c1351: 다시 채우는 것도 3분의 1 더 — 5초에 한 명 → 3.75초에 한 명 */,")
rep("P.g.forEach((u, i) => { if (u.length) chLim.q.push({ at: chLim.T + i * CH_LIM_GAP, w, u, K }); });", "const A = Math.random() * Math.PI * 2; P.g.forEach((u, i) => { if (u.length) chLim.q.push({ at: chLim.T + i * CH_LIM_GAP, w, u, K, A }); });   /* c1351: 한 웨이브는 전부 한 방향에서 */")
rep("const two = Math.random() < 0.3, a0 = Math.random() * Math.PI * 2, a1 = a0 + rand(1.6, 4.7);", "const two = false /* c1351: 두 쪽 없음 */, a0 = e.A ?? Math.random() * Math.PI * 2, a1 = a0;")
import pathlib; pathlib.Path('c1351_patch.py').write_text('C1351_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
