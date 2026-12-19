import pathlib
s = pathlib.Path('c1502.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# ── 막혀서 느려진 동료는 손 닿는 적부터 — 타입 A에도 (동료 행동은 공통)
rep("    if (CH_TYPEB && z !== me && chRealSlow(z)) { const e = chTouchFoe(z); if (e) return e; }   /* c1446: 타입 B",
    "    if (CHAPTER && z !== me && chRealSlow(z)) { const e = chTouchFoe(z); if (e) return e; }   /* c1503: 타입 A에도 · c1446: 타입 B")
pathlib.Path('c1503_patch.py').write_text('C1503_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
