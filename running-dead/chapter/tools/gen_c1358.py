import pathlib
s = pathlib.Path('c1357.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("const dr = chLimDrone(w), T =", "const dr = false /* c1358: 한계 도전에선 드론 안 나온다 (전: chLimDrone(w)) */, T =")
rep("  function chLimMakeG(T, must) {", "  function chLimMakeG(T, must, P = CH_LIM_PT /* c1358: 그룹 점수 상한 (웨이브마다 다르다) */) {")
rep("let sc = ts.reduce((a, k) => a + CH_LIM_SC[k], 0); if (sc > CH_LIM_PT && t < 500) continue;", "let sc = ts.reduce((a, k) => a + CH_LIM_SC[k], 0); if (sc > P && t < 500) continue;")
rep("const ok = ts.filter((k) => sc + CH_LIM_SC[k] <= CH_LIM_PT);", "const ok = ts.filter((k) => sc + CH_LIM_SC[k] <= P);")
rep("G = Array.from({ length: CH_LIM_GRP }, (_, i) => chLimMakeG(T, i === di ? 'drone' : null))",
    "TP = CH_LIM_PT * CH_LIM_GRP + Math.floor((w - 1) / 2) /* c1358: 웨이브 점수 = 160 + 웨이브 2개마다 1 */, G = Array.from({ length: CH_LIM_GRP }, (_, i) => chLimMakeG(T, i === di ? 'drone' : null, Math.floor(TP / CH_LIM_GRP) + (i < TP % CH_LIM_GRP ? 1 : 0)))")
import pathlib; pathlib.Path('c1358_patch.py').write_text('C1358_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
