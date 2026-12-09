import pathlib
s = pathlib.Path('c1206.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# ── 부패가스: 처음 범위 10% 크게 (현금은 그대로)
#    범위 = 내 인지거리 70% × (처음 0.8 → 무기 강화 전설 10단계 1.5). 처음 배율만 0.8 → 0.88 (4.03칸 → 4.44칸).
#    10단계 (1.5 = 7.56칸) 는 그대로 두고 사이 단계는 고르게 — 한 단계 0.07 → 0.062 (c1106 현금 '처음 거리' 때와 같은 방식).
rep("const chGasR = () => ((me && me.sense) || SIGHT) * 0.7 * (0.8 + 0.07 * chEu('gas_rng'));",
    "const chGasR = () => ((me && me.sense) || SIGHT) * 0.7 * (0.88 + 0.062 * chEu('gas_rng'));   /* c1207: 처음 범위 10% ↑ (0.8 → 0.88) · 10단계 1.5 그대로 */")
rep("v: (L) => `범위 ${chEuF(SIGHT * 0.7 * (0.8 + 0.07 * L))}칸` }", "v: (L) => `범위 ${chEuF(SIGHT * 0.7 * (0.88 + 0.062 * L))}칸` }   /* c1207 */")
rep("· 전설 = 범위 (내 인지거리 70% × 0.8 → 1.5) ·", "· 전설 = 범위 (내 인지거리 70% × 0.88 → 1.5 — c1207: 처음 10% ↑) ·")

pathlib.Path('c1207_patch.py').write_text('C1207_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
