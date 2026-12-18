import pathlib
s = pathlib.Path('c1471.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("const P = R.parent, kW = R.type === 'box' || P.type === 'labm' ? CH_WALL_T.house : CH_WALL_T[P.type];",
    "const P = R.parent, kW = R.type === 'box' ? CH_WALL_T.house / 3 /* c1472: 튜토리얼 처음 가두는 박스 벽 체력 1/3 */ : P.type === 'labm' ? CH_WALL_T.house : CH_WALL_T[P.type];")
pathlib.Path('c1472_patch.py').write_text('C1472_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
