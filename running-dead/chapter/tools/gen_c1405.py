import pathlib
s = pathlib.Path('c1404.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("const [pS, pM] = CH_TB_MIX[CH_DIF], r = Math.random(), type = r < pS ? 'shield' : r < pS + pM ? 'soldier' : 'robot',", "const r = Math.random(), type = r < 0.5 ? 'soldier' : 'robot',   /* c1405: 공장에선 방패 로봇 안 나온다 — 군인 50% · 군사 로봇 50% */")
import pathlib; pathlib.Path('c1405_patch.py').write_text('C1405_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
