import pathlib
s = pathlib.Path('c1210.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# ── 무기 강화 고급 '쿨타임': 산성 자폭 스위치 10단계 −20% → −15% (단계마다 1.5%) · 분노 바이러스 10단계 −50% → −20% (단계마다 2%)
rep("1 - 0.02 * chEu('bomb_dur') /* c1111: 쿨타임은 아웃게임 강화로 (10단계 -20%) */", "1 - 0.015 * chEu('bomb_dur') /* c1211: 10단계 -15% (전 -20%) */ /* c1111: 쿨타임은 아웃게임 강화로 */")
rep("v: (L) => `쿨타임 -${chEuF(2 * L)}%` }", "v: (L) => `쿨타임 -${chEuF(1.5 * L)}%` }   /* c1211 */")
rep("(1 - 0.05 * chEu('fury_cd'));", "(1 - 0.02 * chEu('fury_cd'));   /* c1211: 10단계 -20% (전 -50% — 백과사전까지 겹치면 너무 줄어서) */")
rep("v: (L) => `쿨타임 -${5 * L}%` }", "v: (L) => `쿨타임 -${2 * L}%` }   /* c1211 */")
pathlib.Path('c1211_patch.py').write_text('C1211_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
