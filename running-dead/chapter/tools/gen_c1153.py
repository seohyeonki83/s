import pathlib
s = pathlib.Path('c1152.mjs').read_text()
a = "      if (a.police || a.robot || a.turret) dmg *= 1.03;"
assert s.count(a) == 1
R = [(a, "      if ((a.police || a.soldier) && !a.sniper && !a.robot && !a.turret) dmg *= 0.95;   /* c1153: 경찰 · 군인 5% ↓ (저격수 · 로봇 · 터렛 빼고) */\n" + a)]
pathlib.Path('c1153_patch.py').write_text('C1153_R = ' + repr(R) + '\n'); print('GEN_OK')
