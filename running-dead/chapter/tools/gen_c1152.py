import pathlib
s = pathlib.Path('c1151.mjs').read_text()
a = "else if (a.vig || a.guard || a.attacker) dmg *= 1.1;"
assert s.count(a) == 1
R = [(a, "else if (a.vig || a.guard || a.attacker) dmg *= 1.1 * 0.95 /* c1152: 5% ↓ */;")]
pathlib.Path('c1152_patch.py').write_text('C1152_R = ' + repr(R) + '\n'); print('GEN_OK')
