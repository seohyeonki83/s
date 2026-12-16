import pathlib
s = pathlib.Path('c1389.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
# ── c1390: 한계 도전 — 웨이브마다 적 세기 +1 → +1.5 ──
rep(r"""((w - 1) * 0.01 /* c1374: 웨이브마다 +1 (c1363: +1.5 · c1355: +2) */""", r"""((w - 1) * 0.015 /* c1390: 웨이브마다 +1.5 (c1374: +1 · c1363: +1.5 · c1355: +2) */""")
import pathlib; pathlib.Path('c1390_patch.py').write_text('C1390_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
