import pathlib
s = pathlib.Path('c1132.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, a
    R.append((a, b))
rep(" * 1.15 /* c1129: 진압 로봇 체력 15% ↑ */", " /* c1133: c1129 체력 15% 되돌림 */")
rep("/ 0.75 * 1.07 /* c1131: 진압 공속 7% 느리게 (c1129 15% 대신) */", "/ 0.75 /* c1133: 공속 되돌림 */")
rep("/ 0.75 * 1.07 /* c1131 */ : 1)", "/ 0.75 : 1)")
pathlib.Path('c1133_patch.py').write_text('C1133_R = ' + repr(R) + '\n'); print('GEN_OK')
