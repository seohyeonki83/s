import pathlib
s = pathlib.Path('c1562.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("const h = k / 4 /* c1546", "const h = k / 4 * 1.5 /* c1563: 1.5배 */ /* c1546")
rep("n0 = 2 /* c1547: 집 밖 인원 절반 — 구역마다 3~4명 (전 6~7) */, n = n0 + 1 + (Math.random() < 1 / 3 ? 1 : 0)", "n0 = 3 /* c1563: 1.5배 — 구역마다 4~6명 (평균 5 · 전 3~4) */, n = n0 + 1 + (Math.random() < 0.5 ? 1 : 0) + (Math.random() < 0.5 ? 1 : 0)")
pathlib.Path('c1563_patch.py').write_text('C1563_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
