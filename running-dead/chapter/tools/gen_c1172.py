import pathlib
s = pathlib.Path('c1171.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, a; R.append((a, b))
Y = "(!{x}.police && !{x}.robot && ({x}.vig || {x}.guard || {x}.attacker) ? 1.03 : 0.97)"
rep("c.maxHp *= CH_SK * CH_E7H * 0.97; c.hp *= CH_SK * CH_E7H * 0.97; }",
    "const yk = " + Y.format(x='c') + " /* c1172: 노랑 · 빨강 · 주황 3% ↑ · 나머지 3% ↓ */; c.maxHp *= CH_SK * CH_E7H * 0.97 * yk; c.hp *= CH_SK * CH_E7H * 0.97 * yk; }")
rep("hp: CH_DRONE_HP * CH_SK * 0.97 /* c1171 */, maxHp: CH_DRONE_HP * CH_SK * 0.97", "hp: CH_DRONE_HP * CH_SK * 0.97 * 0.97 /* c1171 · c1172 */, maxHp: CH_DRONE_HP * CH_SK * 0.97 * 0.97")
rep("* 0.97 /* c1171: 3% ↓ */;", "* 0.97 /* c1171: 3% ↓ */ * 0.97 /* c1172 */;")
rep("!a.mad && !a.conf) dmg *= 0.97;   /* c1171", "!a.mad && !a.conf) dmg *= 0.97 * (a.kind === 'citizen' && " + Y.format(x='a')[1:] + ";   /* c1172: 노랑 · 빨강 · 주황 3% ↑ · 나머지 3% ↓ */   /* c1171")
pathlib.Path('c1172_patch.py').write_text('C1172_R = ' + repr(R) + '\n'); print('GEN_OK')
