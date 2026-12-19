import pathlib
s = pathlib.Path('c1510.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# ── 한계 도전 — 웨이브마다 난이도 +1.5 → +1
rep("((w - 1) * 0.015 /* c1390: 웨이브마다 +1.5",
    "((w - 1) * 0.01 /* c1511: 웨이브마다 +1 (너무 가팔랐다) · c1390: 웨이브마다 +1.5")

pathlib.Path('c1511_patch.py').write_text('C1511_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
