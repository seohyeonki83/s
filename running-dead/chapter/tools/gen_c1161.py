import pathlib
s = pathlib.Path('c1160.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, a; R.append((a, b))
rep("const T = ARMOR_KT * r / 10 * 1.2 * 1.25, D = SNIPER_KD * r / 10 * 1.2 * 1.25",
    "const T = ARMOR_KT * r / 10 * 1.2 * 1.25 * 1.2, D = SNIPER_KD * r / 10 * 1.2 * 1.25 * 1.2 /* c1161: 20% 더 */")
rep("chKnK = 1.2 * 1.25", "chKnK = 1.2 * 1.25 * 1.2 /* c1161 */")
pathlib.Path('c1161_patch.py').write_text('C1161_R = ' + repr(R) + '\n'); print('GEN_OK')
