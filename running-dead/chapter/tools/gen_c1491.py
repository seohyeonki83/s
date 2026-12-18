import pathlib
s = pathlib.Path('c1490.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("* 0.85 /* c1485: 15% ↓ */;   /* c1487: c1486의 15% 더 깎기 되돌림 */", "* 0.85 /* c1485: 15% ↓ */ * 0.85 /* c1491: 지금에서 15% ↓ */;")
pathlib.Path('c1491_patch.py').write_text('C1491_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
