import pathlib
s = pathlib.Path('c1235.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
# ── 불도저만: 돌진 뒤 멈춤 4~6초 → 3~5초 (장갑차는 4~6초 그대로)
rep("car.tkPhT = rand(4, 6) /* c1232", "car.tkPhT = (car.dozer ? rand(3, 5) /* c1236: 불도저 3~5초 */ : rand(4, 6)) /* c1232")
# ── 재생가스 지속: 판 안 +0 → +2초 · 무기 강화(전설) +0 → +2초 (전 +4초) — 둘 다 끝이면 8초 그대로
rep("const chGasDur = (L = chEu('gas_rng')) => 4 + 0.4 * L;",
    "const chGasDur = (L = chEu('gas_rng'), n = lvW('gas')) => 4 + 0.2 * L + 0.2 * Math.max(0, Math.min(10, n));   /* c1236: 판 안 +2초 · 무기 강화 +2초 */")
rep("v: (L) => `지속 ${chEuF(4 + 0.4 * L)}초` }", "v: (L) => `지속 +${chEuF(0.2 * L)}초` } /* c1236 */")
rep("`받는 피해 ${chEuF(chGasRed(n) * 100)}% ↓ · 범위 ${chEuF(chGasR(n, SIGHT))}칸`]",
    "`받는 피해 ${chEuF(chGasRed(n) * 100)}% ↓ · 범위 ${chEuF(chGasR(n, SIGHT))}칸 · 지속 ${chEuF(chGasDur(undefined, n))}초`] /* c1236 */")
rep("'내가 선 자리에 가스가 퍼집니다. 가스 안의 나와 동료들은 받는 피해가 줄어듭니다. 강화하면 더 많이 줄고 가스가 더 넓게 퍼집니다.'",
    "'내가 선 자리에 가스가 퍼집니다. 가스 안의 나와 동료들은 받는 피해가 줄어듭니다. 강화하면 더 많이 줄고 가스가 더 넓게, 더 오래 퍼집니다.'")
pathlib.Path('c1236_patch.py').write_text('C1236_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
