import pathlib
s = pathlib.Path('c1159.mjs').read_text()
a = "c.sg = true; c.hp = c.maxHp = c.maxHp * CH_SG_HPK"
assert s.count(a) == 1
R = [(a, "c.sg = true; c.hp = c.maxHp = c.maxHp * 1.1 /* c1160: 진압 로봇 체력 10% ↑ */ * CH_SG_HPK")]
pathlib.Path('c1160_patch.py').write_text('C1160_R = ' + repr(R) + '\n'); print('GEN_OK')
