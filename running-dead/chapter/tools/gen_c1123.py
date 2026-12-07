import pathlib
s = pathlib.Path('c1122.mjs').read_text()
A = "dmg *= 1.05;   /* c976: 보스(장갑차 · 건트럭 · 기지 수호 로봇) 빼고 적 공격 5% ↑ */\n"
assert s.count(A) == 1
N = ("    if (CHAPTER && a && v && a.kind === 'citizen' && (v === me || isZombie(v) || v.mad) && !a.mad && !a.conf && !a.boss && !a.bBoss && !a.gtCar && !a.sg) {   /* c1123: 보스 · 진압 로봇 · 드론 빼고 */\n"
     "      if (a.police || a.robot || a.turret) dmg *= 1.03;   /* c1123: 경찰 · 저격수 · 군인 · 사각 로봇 · 터렛 3% ↑ */\n"
     "      else if (a.vig || a.guard || a.attacker) dmg *= 1.1;   /* c1123: 빨강 · 노랑 · 주황 10% ↑ */\n"
     "    }\n")
R = [(A, A + N)]
pathlib.Path('c1123_patch.py').write_text('C1123_R = ' + repr(R) + '\n'); print('GEN_OK')
