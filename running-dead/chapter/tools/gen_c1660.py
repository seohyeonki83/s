import pathlib
s = pathlib.Path('c1659.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:110])
    R.append((old, new) if n == 1 else (old, new, n))
# ── c1660: 타입 E 출동 순서 1 · 2 → 1 · 1 · 2 ──
rep("disp: [1, 2] /* c1659:", "disp: [1, 1, 2] /* c1660: 1 · 1 · 2 · c1659:")
pathlib.Path('c1660_patch.py').write_text('C1660_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
