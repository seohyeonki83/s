import pathlib
s = pathlib.Path('c1173.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, a; R.append((a, b))
rep("(c.vig || c.guard || c.attacker) ? 1.03 : 0.97 * 1.05", "(c.vig || c.guard || c.attacker) ? 1.03 * 1.05 /* c1174: 노랑 · 빨강 · 주황 5% 더 */ : 0.97 * 1.05")
rep("(a.vig || a.guard || a.attacker) ? 1.03 : 0.97 * 1.05", "(a.vig || a.guard || a.attacker) ? 1.03 * 1.05 /* c1174 */ : 0.97 * 1.05")
pathlib.Path('c1174_patch.py').write_text('C1174_R = ' + repr(R) + '\n'); print('GEN_OK')
