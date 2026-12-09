import pathlib
s = pathlib.Path('c1224.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# ── 불도저 · 장갑차 체력 15% ↑ (건트럭 그대로)
rep("/* c1217: 불도저 1대 4500 */", "/* c1217: 불도저 1대 4500 */ * 1.15 /* c1225: 15% ↑ */")
rep("/* c1217: 장갑차 = 불도저 2배 (9000) */", "/* c1217: 장갑차 = 불도저 2배 (9000) */ * 1.15 /* c1225: 15% ↑ */")
pathlib.Path('c1225_patch.py').write_text('C1225_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
