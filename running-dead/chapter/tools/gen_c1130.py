import pathlib
s = pathlib.Path('c1129.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, a
    R.append((a, b))
rep("const chFuryK = (n = lvW('fury')) => 2 /* c1028: 2배 → 3배 */ + 0.1 * Math.max(0, Math.min(10, n));",
    "const chFuryK = (n = lvW('fury')) => 1.5 + 0.15 * Math.max(0, Math.min(10, n));   /* c1130: 1.5배 → 3배 (c1028: 2배 → 3배) */")
rep("fury: '판 안: 공격 · 이동 · 덮치기 속도 2배 → 3배'", "fury: '판 안: 공격 · 이동 · 덮치기 속도 1.5배 → 3배'")
pathlib.Path('c1130_patch.py').write_text('C1130_R = ' + repr(R) + '\n'); print('GEN_OK')
