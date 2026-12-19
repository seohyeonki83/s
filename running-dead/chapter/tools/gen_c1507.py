import pathlib
s = pathlib.Path('c1506.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# ── 1. 한계 도전 — 경계 없음 (보자마자 공격형은 덤비고, 시민은 도망)
rep("function enterAlert(c) { c.state = 'alert'; c.timer = CHAPTER && stars < 1",
    "function enterAlert(c) { c.state = 'alert'; c.timer = CH_LIM ? 0 /* c1507: 한계 도전 — 경계 없음 (다음 틱에 바로 덤비기 · 도망) */ : CHAPTER && stars < 1")

# ── 2. 한계 도전 웨이브 보상 — 보석 3 → 5 · 유전자 50 → 75 · 강화제 10 → 15 (시간 따라 3분의 1까지 줄어드는 건 그대로)
rep("const CH_LIM_RW = { gem: 3, genes: 50, enh: 10 };",
    "const CH_LIM_RW = { gem: 5, genes: 75, enh: 15 } /* c1507: 보석 3 → 5 · 나머지 1.5배 */;")

# ── 3. 줄어드는 끝값 — 3분의 1 → 보석은 1개 · 나머지는 20%
rep("const chLimRwMin = (k) => Math.round(CH_LIM_RW[k] / 3);",
    "const chLimRwMin = (k) => k === 'gem' ? 1 : Math.round(CH_LIM_RW[k] * 0.2) /* c1507: 보석 5 → 1 · 나머지 100% → 20% (전: 3분의 1) */;")

pathlib.Path('c1507_patch.py').write_text('C1507_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
