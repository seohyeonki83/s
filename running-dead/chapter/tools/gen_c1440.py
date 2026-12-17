import pathlib
s = pathlib.Path('c1439.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("CH_TB_SUBT = { e: 250 * 0.85, n: 280 * 0.85, h: 380 * 0.85 } /* c1439: 서브 미션 = 제한 시간의 85% (212.5 · 238 · 323) */", "CH_TB_SUBT = { e: 215, n: 240, h: 325 } /* c1440: 소수점 없이 */ /* c1439: 서브 미션 = 제한 시간의 85% (212.5 · 238 · 323) */")
import pathlib; pathlib.Path('c1440_patch.py').write_text('C1440_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
