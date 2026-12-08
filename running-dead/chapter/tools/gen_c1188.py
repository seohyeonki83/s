import pathlib
s = pathlib.Path('c1187.mjs').read_text()
a = "c.maxHp * 0.99 /* c1187"
assert s.count(a) == 1
R = [(a, "c.maxHp * 0.99 /* c1188: 진압 로봇 체력 1% ↓ */ * 0.99 /* c1187")]
pathlib.Path('c1188_patch.py').write_text('C1188_R = ' + repr(R) + '\n'); print('GEN_OK')
