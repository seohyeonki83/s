import pathlib
s = pathlib.Path('c1158.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, a; R.append((a, b))
rep("CH_DISP_T = [40, 30 * 1.15, 30 * 1.15, 28 * 1.15, 28 * 1.15];   /* c1156: 실제 간격 경계 30 · 비상 30 · 팬데믹 28 · 그 뒤 28초 (아래에서 1.15로 나눈다) */",
    "CH_DISP_T = [40, 32, 31, 30, 30];   /* c1159: c1156 되돌림 */")
a = "      if ((a.police || a.soldier) && !a.sniper && !a.robot && !a.turret) dmg *= 0.95;"
rep(a, a)
b = "    if (CHAPTER && a && v && a.kind === 'citizen' && (v === me || isZombie(v) || v.mad) && !a.mad && !a.conf && !a.boss && !a.bBoss && !a.gtCar && !a.sg) {   /* c1123"
rep(b, "    if (CHAPTER && a && v && a.kind === 'citizen' && (v === me || isZombie(v)) && !a.mad && !a.conf && !a.boss && !a.bBoss && !a.gtCar && !a.sniper && (a.police || a.soldier || a.vig || a.guard || a.attacker || a.sg || a.turret || a.robot)) dmg *= 1.03;   /* c1159: 경찰 · 군인 · 빨강 · 노랑 · 주황 · 진압 로봇 · 터렛 · 사각 로봇 3% ↑ (저격수 · 보스 빼고) */\n" + b)
R.pop(1)
pathlib.Path('c1159_patch.py').write_text('C1159_R = ' + repr(R) + '\n'); print('GEN_OK')
