import pathlib
s = pathlib.Path('c1137.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, a
    R.append((a, b))
rep("    const kl = Math.hypot(kx, kz) || 1;\n    if (z === me && owned.absorb) {\n      const D = knockDist(v, T), left = D - absorbAmt();",
    "    const kl = Math.hypot(kx, kz) || 1;\n    if (CHAPTER) v *= 2 / 3;   // c1138: 모든 넉백 거리 3분의 1 ↓ (버티기 판정은 거리 · 방탄복을 같이 줄인 것과 같아 그대로)\n    if (z === me && owned.absorb) {\n      const D = knockDist(v, T), left = D - absorbAmt() * (CHAPTER ? 2 / 3 : 1) /* c1138 */;")
rep("absorb: () => `넉백 ${(SNIPER_KD / 4 * (1 + n)).toFixed(2)}칸 흡수",
    "absorb: () => `넉백 ${CHAPTER ? chEuF(SNIPER_KD / 4 * (1 + n) * 2 / 3) /* c1138 */ : (SNIPER_KD / 4 * (1 + n)).toFixed(2)}칸 흡수")
pathlib.Path('c1138_patch.py').write_text('C1138_R = ' + repr(R) + '\n'); print('GEN_OK')
