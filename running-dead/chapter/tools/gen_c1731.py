# c1731: 군수공장 추가 로봇 — 20마리부터 훈련 3번 · 군사 1번, 25마리부터 훈련 2번 · 군사 1번
import io, re
S = io.open('c1730.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
a = S.index("  const CH_TC_ADD = [["); b = S.index("  function chTcDispatch(M) {\n")
rep(S[a:b], """  const CH_TC_ADD = [[25, 2], [20, 3], [15, 0]];   /* c1731: [동료 수 이상, 훈련 로봇이 이만큼 나온 다음 군사 로봇 1마리 (0 = 훈련 로봇만)] — 무리마다 1마리 · 모든 공장을 합쳐서 센다 */
  function chTcAdd() { const n = chMisAllyN(), e = CH_TC_ADD.find((q) => n >= q[0]); if (!e) return []; if (!e[1]) return ['trbot']; const k = chC.addN || 0; if (k >= e[1]) { chC.addN = 0; return ['robot']; } chC.addN = k + 1; return ['trbot']; }
""")
io.open('c1731_patch.py', 'w', encoding='utf-8').write('C1731_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
