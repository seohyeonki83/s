import pathlib
s = pathlib.Path('c1186.mjs').read_text()
a = "c.sg = true; c.hp = c.maxHp = c.maxHp * 1.1 /* c1160: 진압 로봇 체력 10% ↑ */"
assert s.count(a) == 1
R = [(a, "c.sg = true; c.hp = c.maxHp = c.maxHp * 0.99 /* c1187: c1186 1% ↓ (경찰로 만들어질 때 빠졌던 것) */ * 1.1 /* c1160: 진압 로봇 체력 10% ↑ */")]
pathlib.Path('c1187_patch.py').write_text('C1187_R = ' + repr(R) + '\n'); print('GEN_OK')
