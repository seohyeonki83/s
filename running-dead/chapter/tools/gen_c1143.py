import pathlib
s = pathlib.Path('c1142.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, a
    R.append((a, b))
rep("* (z.bombing ? 3 : 1); }", "* (z.bombing ? 5 /* c1143: 자폭 중 5배 */ : 1); }")
rep("z.force = (z.force || 1) * 3; }", "z.force = (z.force || 1) * 5 /* c1143: 자폭 중 5배 */; }")
pathlib.Path('c1143_patch.py').write_text('C1143_R = ' + repr(R) + '\n'); print('GEN_OK')
