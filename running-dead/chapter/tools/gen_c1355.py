import pathlib
s = pathlib.Path('c1354.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("const K = CH_SK0 * (1 + (w - 1) * 0.01 / 1.02); CH_SK = K;", "const K = CH_SK0 * (1 + (w - 1) * 0.02 / 1.02) /* c1355: 웨이브마다 +2 (전 +1) */; CH_SK = K;")
rep("CH_LIM_CIV = 12 /* c1354: 하양 5 + 노랑 7 (전 27명 반반 13.5 → 하양 1/3 · 노랑 1/2) */, CH_LIM_CIVN = { '': 5, guard: 7 }, CH_LIM_CIVT = 8.4 /* c1354: 다시 채우기도 같은 비율 (3.75초 × 27/12) */,",
    "CH_LIM_CIV = 6 /* c1355: 반으로 — 하양 2 + 노랑 4 (c1354: 하양 5 + 노랑 7) */, CH_LIM_CIVN = { '': 2, guard: 4 }, CH_LIM_CIVT = 16.8 /* c1355: 다시 채우기도 반으로 (8.4 → 16.8초에 한 명) */,")
import pathlib; pathlib.Path('c1355_patch.py').write_text('C1355_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
