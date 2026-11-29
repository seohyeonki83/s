import pathlib
s = pathlib.Path('c641.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c642: 처음 발견 보정 — 바뀐 경찰 3 → 4 (빨강 4 그대로)
rep("const CH_DISC_N = 4, CH_DISC_P = 3;", "const CH_DISC_N = 4, CH_DISC_P = 4;   /* c642: 경찰 3 → 4 */")
pathlib.Path('c642_patch.py').write_text('C642_R = ' + repr(R) + '\n')
print(len(R))
