import pathlib
s = pathlib.Path('c1126.mjs').read_text()
A = "      if (a.police || a.robot || a.turret) dmg *= 1.03;   /* c1123: 경찰 · 저격수 · 군인 · 사각 로봇 · 터렛 3% ↑ */\n"
assert s.count(A) == 1
R = [(A, A + "      else if (a.vig || a.guard || a.attacker) dmg *= 1.1;   /* c1127: 빨강 · 노랑 · 주황 10% ↑ (c1123 것 되살림) */\n")]
pathlib.Path('c1127_patch.py').write_text('C1127_R = ' + repr(R) + '\n'); print('GEN_OK')
