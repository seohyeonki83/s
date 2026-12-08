import pathlib
s = pathlib.Path('c1190.mjs').read_text()
R = [
 ("c.maxHp *= CH_SK * CH_E7H * 0.97 * yk; c.hp *= CH_SK * CH_E7H * 0.97 * yk;", "c.maxHp *= CH_SK * CH_E7H * 0.97 * 0.99 /* c1191: 전체 1% ↓ */ * yk; c.hp *= CH_SK * CH_E7H * 0.97 * 0.99 * yk;"),
 ("&& !a.mad && !a.conf) dmg *= 0.97 * (", "&& !a.mad && !a.conf) dmg *= 0.97 * 0.99 /* c1191: 전체 1% ↓ */ * ("),
 ("* 0.99 * 0.99 * 0.99 * 0.99 /* c1171 · c1172 · c1173 · c1176 · c1177 · c1184 · c1186 · c1190 */", "* 0.99 * 0.99 * 0.99 * 0.99 * 0.99 /* c1171 · c1172 · c1173 · c1176 · c1177 · c1184 · c1186 · c1190 · c1191 */"),
 ("maxHp: CH_DRONE_HP * CH_SK * 0.97 * 0.97 * 1.05 * 0.98 * 0.99 * 0.99 * 0.99 * 0.99,", "maxHp: CH_DRONE_HP * CH_SK * 0.97 * 0.97 * 1.05 * 0.98 * 0.99 * 0.99 * 0.99 * 0.99 * 0.99,"),
 ("* 0.99 /* c1190 */;   /* c1007", "* 0.99 /* c1190 */ * 0.99 /* c1191 */;   /* c1007"),
]
for a,_ in R: assert s.count(a)==1, a
pathlib.Path('c1191_patch.py').write_text('C1191_R = ' + repr(R) + '\n'); print('GEN_OK')
