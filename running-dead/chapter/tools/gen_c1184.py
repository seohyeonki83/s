import pathlib
s = pathlib.Path('c1183.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, a; R.append((a, b))
rep("* 0.99 /* c1177: 1% ↓ */)", "* 0.99 /* c1177: 1% ↓ */ * 0.99 /* c1184: 1% ↓ */)")
rep("* 0.99 /* c1177 */);", "* 0.99 /* c1177 */ * 0.99 /* c1184 */);")
rep("* 0.98 * 0.99 /* c1171 · c1172 · c1173 · c1176 · c1177 */, maxHp: CH_DRONE_HP * CH_SK * 0.97 * 0.97 * 1.05 * 0.98 * 0.99", "* 0.98 * 0.99 * 0.99 /* c1171 · c1172 · c1173 · c1176 · c1177 · c1184 */, maxHp: CH_DRONE_HP * CH_SK * 0.97 * 0.97 * 1.05 * 0.98 * 0.99 * 0.99")
rep("* 0.99 /* c1177 */;", "* 0.99 /* c1177 */ * 0.99 /* c1184 */;")
pathlib.Path('c1184_patch.py').write_text('C1184_R = ' + repr(R) + '\n'); print('GEN_OK')
