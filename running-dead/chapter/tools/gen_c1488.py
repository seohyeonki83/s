import pathlib
s = pathlib.Path('c1487.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("if (CHAPTER && !c.tbFac /* c1487: 공장 진압 무기 — 넉백 없음 (피해만) */ && ", "if (CHAPTER && ")
rep("c.tbFac ? 3 * 3 /* c1425: 넉백 강도 3배 */ : 3)", "c.tbFac ? 3 * 3 * 0.5 /* c1488: 원래(3배)의 절반 */ /* c1425: 넉백 강도 3배 */ : 3)")
pathlib.Path('c1488_patch.py').write_text('C1488_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
