import pathlib
s = pathlib.Path('c1175.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, a; R.append((a, b))
rep(": 0.97 * 1.05 /* c1173: 나머지 5% ↑ */)", ": 0.97 * 1.05 /* c1173: 나머지 5% ↑ */ * 0.98 /* c1176: 2% ↓ */)")
rep(": 0.97 * 1.05 /* c1173 */);", ": 0.97 * 1.05 /* c1173 */ * 0.98 /* c1176 */);")
rep("* 0.97 * 0.97 * 1.05 /* c1171 · c1172 · c1173 */, maxHp: CH_DRONE_HP * CH_SK * 0.97 * 0.97 * 1.05", "* 0.97 * 0.97 * 1.05 * 0.98 /* c1171 · c1172 · c1173 · c1176 */, maxHp: CH_DRONE_HP * CH_SK * 0.97 * 0.97 * 1.05 * 0.98")
rep("* 1.05 /* c1173 */;", "* 1.05 /* c1173 */ * 0.98 /* c1176 */;")
pathlib.Path('c1176_patch.py').write_text('C1176_R = ' + repr(R) + '\n'); print('GEN_OK')
