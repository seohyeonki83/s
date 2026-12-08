import pathlib
s = pathlib.Path('c1176.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, a; R.append((a, b))
rep("* 0.98 /* c1176: 2% ↓ */)", "* 0.98 /* c1176: 2% ↓ */ * 0.99 /* c1177: 1% ↓ */)")
rep("* 0.98 /* c1176 */);", "* 0.98 /* c1176 */ * 0.99 /* c1177 */);")
rep("* 1.05 * 0.98 /* c1171 · c1172 · c1173 · c1176 */, maxHp: CH_DRONE_HP * CH_SK * 0.97 * 0.97 * 1.05 * 0.98", "* 1.05 * 0.98 * 0.99 /* c1171 · c1172 · c1173 · c1176 · c1177 */, maxHp: CH_DRONE_HP * CH_SK * 0.97 * 0.97 * 1.05 * 0.98 * 0.99")
rep("* 0.98 /* c1176 */;", "* 0.98 /* c1176 */ * 0.99 /* c1177 */;")
pathlib.Path('c1177_patch.py').write_text('C1177_R = ' + repr(R) + '\n'); print('GEN_OK')
