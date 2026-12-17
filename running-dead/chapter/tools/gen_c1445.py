import pathlib
s = pathlib.Path('c1444.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("c.hp = c.maxHp = c.maxHp * CH_TB_COREK;", "c.hp = c.maxHp = c.maxHp * CH_TB_COREK * ({ n: 0.7, h: 0.65 }[CH_DIF] || 1);   /* c1445: 보통 30% · 어려움 35% 깎기 */")
import pathlib; pathlib.Path('c1445_patch.py').write_text('C1445_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
