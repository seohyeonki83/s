import pathlib
s = pathlib.Path('c1367.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("CH_DIF === 'n' ? 0.04 : 0)) / 1.02) /* c1367:", "CH_DIF === 'n' ? 0.04 : 0) - 0.02 /* c1368: 기본 −2 (1챕터 쉬움 100 · 106 → 104 …) */) / 1.02) /* c1367:")
rep("const K = CH_SK0 * (1 + (", "const K = CH_SK0 + 0.90 * 1.03 * 1.03 * 0.97 /* c1368: 더하기로 — 기본 −2가 웨이브에도 그대로 (웨이브 1 = 85) */ * (0 + (")
import pathlib; pathlib.Path('c1368_patch.py').write_text('C1368_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
