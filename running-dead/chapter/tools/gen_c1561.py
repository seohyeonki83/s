import pathlib
s = pathlib.Path('c1560.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("CH_TC_D0 = CH_TC_L - 1.9 - 2 * CH_TC_FAC_S /*", "CH_TC_D0 = CH_TC_L - 1.9 - 1 * CH_TC_FAC_S /* c1561: 몸 하나만큼 뒤에서 출발 (속도는 그대로 — 다 오는 데 더 걸린다) */ /*")
pathlib.Path('c1561_patch.py').write_text('C1561_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
