import pathlib
s = pathlib.Path('c1341.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("CH_LIM_WAIT = 20,", "CH_LIM_WAIT = 15 /* c1342: 20 → 15 */,")
rep("const w = chLim.w, half = (chLim.ls[w] ?? 0) <= chLim.s0[w] / 2;   /* c1331: 절반 = 점수 절반 */", "const w = chLim.w, half = (chLim.ls[w] ?? 0) <= chLim.s0[w] * 2 / 3 + 1e-6;   /* c1342: 점수 3분의 1만 깎여도 (전: 절반) */")
import pathlib; pathlib.Path('c1342_patch.py').write_text('C1342_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
