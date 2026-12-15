import pathlib
s = pathlib.Path('c1382.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("""CH_LIM_CIV = 6 /* c1355: 반으로 — 하양 2 + 노랑 4 (c1354: 하양 5 + 노랑 7) */, CH_LIM_CIVN = { '': 2, guard: 4 }, CH_LIM_CIVT = 16.8 /* c1355: 다시 채우기도 반으로 (8.4 → 16.8초에 한 명) */""",
    """CH_LIM_CIV = 3 /* c1383: 다시 반으로 — 하양 1 + 노랑 2 (c1355: 하양 2 + 노랑 4 · c1354: 하양 5 + 노랑 7) */, CH_LIM_CIVN = { '': 1, guard: 2 }, CH_LIM_CIVT = 33.6 /* c1383: 다시 채우기도 반으로 (16.8 → 33.6초에 한 명) · c1355: 8.4 → 16.8 */""")
import pathlib; pathlib.Path('c1383_patch.py').write_text('C1383_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
