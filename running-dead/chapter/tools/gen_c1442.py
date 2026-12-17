import pathlib
s = pathlib.Path('c1441.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("CH_TB_LIM = { e: 250, n: 280, h: 380 } /* c1439", "CH_TB_LIM = { e: 250, n: 310, h: 410 } /* c1442: 보통 · 어려움 30초씩 더 */ /* c1439")
rep("CH_TB_SUBT = { e: 215, n: 240, h: 325 } /* c1440", "CH_TB_SUBT = { e: 215, n: Math.round(310 * 0.85), h: Math.round(410 * 0.85) } /* c1442: 보통 · 어려움 = 제한 시간의 85% 고정 (263.5 → 264 · 348.5 → 349) */ /* c1440")
import pathlib; pathlib.Path('c1442_patch.py').write_text('C1442_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
