import pathlib
s = pathlib.Path('c1170.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, a; R.append((a, b))
rep("if (CHAPTER && c.maxHp > 0) { c.maxHp *= CH_SK * CH_E7H; c.hp *= CH_SK * CH_E7H; }",
    "if (CHAPTER && c.maxHp > 0) { c.maxHp *= CH_SK * CH_E7H * 0.97; c.hp *= CH_SK * CH_E7H * 0.97; }   /* c1171: 적 체력 3% ↓ */")
rep("hp: CH_DRONE_HP * CH_SK, maxHp: CH_DRONE_HP * CH_SK", "hp: CH_DRONE_HP * CH_SK * 0.97 /* c1171 */, maxHp: CH_DRONE_HP * CH_SK * 0.97")
rep("car.hpK *= CH_SK * 1.15 /* c1057: 보스 체력 15% ↑ */ * 1.1 /* c1072: 10% 더 */;", "car.hpK *= CH_SK * 1.15 /* c1057: 보스 체력 15% ↑ */ * 1.1 /* c1072: 10% 더 */ * 0.97 /* c1171: 3% ↓ */;")
b = "    if (CHAPTER && a && v && a.kind === 'citizen' && (v === me || isZombie(v)) && !a.mad && !a.conf && !a.boss && !a.bBoss && !a.gtCar && !a.sniper && (a.police"
rep(b, "    if (CHAPTER && a && v && (v === me || isZombie(v)) && !isZombie(a) && a !== me && !a.mad && !a.conf) dmg *= 0.97;   /* c1171: 모든 적 공격 3% ↓ */\n" + b)
pathlib.Path('c1171_patch.py').write_text('C1171_R = ' + repr(R) + '\n'); print('GEN_OK')
