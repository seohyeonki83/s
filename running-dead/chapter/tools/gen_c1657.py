import pathlib
s = pathlib.Path('c1656.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:110])
    R.append((old, new) if n == 1 else (old, new, n))
# ── c1657: 타입 C 서브 미션 — 쉬운 쪽(보통) 400 → 500초 ──
rep("const CH_TC_SUBT = { e: 400,", "const CH_TC_SUBT = { e: 500 /* c1657: 400 → 500 */,")
pathlib.Path('c1657_patch.py').write_text('C1657_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
