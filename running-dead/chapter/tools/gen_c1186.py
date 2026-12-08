import pathlib
s = pathlib.Path('c1185.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, a; R.append((a, b))
rep("* 0.99 /* c1184: 1% ↓ */)", "* 0.99 /* c1184: 1% ↓ */ * (c.police && !c.sg && !c.military && !c.soldier && !c.sniper ? 1 : 0.99) /* c1186: 경찰 빼고 1% ↓ */)")
rep("* 0.99 /* c1184 */);", "* 0.99 /* c1184 */ * (a.police && !a.sg && !a.military && !a.soldier && !a.sniper ? 1 : 0.99) /* c1186 */);")
rep("* 0.99 * 0.99 /* c1171 · c1172 · c1173 · c1176 · c1177 · c1184 */, maxHp: CH_DRONE_HP * CH_SK * 0.97 * 0.97 * 1.05 * 0.98 * 0.99 * 0.99", "* 0.99 * 0.99 * 0.99 /* c1171 · c1172 · c1173 · c1176 · c1177 · c1184 · c1186 */, maxHp: CH_DRONE_HP * CH_SK * 0.97 * 0.97 * 1.05 * 0.98 * 0.99 * 0.99 * 0.99")
rep("* 0.99 /* c1184 */;", "* 0.99 /* c1184 */ * 0.99 /* c1186 */;")
pathlib.Path('c1186_patch.py').write_text('C1186_R = ' + repr(R) + '\n'); print('GEN_OK')
