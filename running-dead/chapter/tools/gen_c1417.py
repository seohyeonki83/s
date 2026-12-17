import pathlib
s = pathlib.Path('c1416.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("[[cz + 4.8, 0], [cz + 4.8 + 3.4, 1]]", "[[cz + 4.8, 1 /* c1417: 뒷줄도 가운데 빼고 둘을 V자로 (2 + 2) */], [cz + 4.8 + 3.4, 1]]")
rep(", G = chTbMakeG(T, CH_TB_SQ_P)", ", G = Math.random() < 0.5 ? { u: Array(Math.floor(CH_TB_SQ_P / CH_LIM_SC.soldier)).fill('soldier'), s: Math.floor(CH_TB_SQ_P / CH_LIM_SC.soldier) * CH_LIM_SC.soldier } /* c1417: 50% — 군인으로만 채운다 */ : chTbMakeG(T, CH_TB_SQ_P)")
import pathlib; pathlib.Path('c1417_patch.py').write_text('C1417_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
