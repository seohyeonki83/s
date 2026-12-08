import pathlib
s = pathlib.Path('c1172.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a, s.count(a)); R.append((a, b))
rep("const yk = (!c.police && !c.robot && (c.vig || c.guard || c.attacker) ? 1.03 : 0.97)", "const yk = (!c.police && !c.robot && (c.vig || c.guard || c.attacker) ? 1.03 : 0.97 * 1.05 /* c1173: 나머지 5% ↑ */)")
rep("(a.vig || a.guard || a.attacker) ? 1.03 : 0.97);   /* c1172", "(a.vig || a.guard || a.attacker) ? 1.03 : 0.97 * 1.05 /* c1173 */);   /* c1172")
rep("hp: CH_DRONE_HP * CH_SK * 0.97 * 0.97 /* c1171 · c1172 */, maxHp: CH_DRONE_HP * CH_SK * 0.97 * 0.97", "hp: CH_DRONE_HP * CH_SK * 0.97 * 0.97 * 1.05 /* c1171 · c1172 · c1173 */, maxHp: CH_DRONE_HP * CH_SK * 0.97 * 0.97 * 1.05")
rep("* 0.97 /* c1172 */;", "* 0.97 /* c1172 */ * 1.05 /* c1173 */;")
pathlib.Path('c1173_patch.py').write_text('C1173_R = ' + repr(R) + '\n'); print('GEN_OK')
