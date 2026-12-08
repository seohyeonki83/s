import pathlib
s = pathlib.Path('c1196.mjs').read_text()
a = "* 0.97 /* c1033: 3% ↓ */ /* c1015:"
assert s.count(a)==1
R = [(a, "* 0.97 /* c1033: 3% ↓ */ * (1 + 0.13 * Math.max(0, CH_STG - 1)) /* c1197: 스테이지마다 +13% (1 · 1.13 · 1.26 · 1.39) — 맵은 같다 */ /* c1015:")]
pathlib.Path('c1197_patch.py').write_text('C1197_R = ' + repr(R) + '\n'); print('GEN_OK')
