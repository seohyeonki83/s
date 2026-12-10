import pathlib
s = pathlib.Path('c1261.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("const chEuCost = (lv) => 10 + 2 * lv;", "const chEuCost = (lv) => 10 + 3 * lv;   /* c1262: 단계마다 +3 (10 · 13 · … · 37) */")
pathlib.Path('c1262_patch.py').write_text('C1262_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
