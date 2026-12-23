# c1729: 군수공장 — 내 동료 수에 맞춰 출동 무리마다 로봇 1마리 추가
import io
S = io.open('c1728.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
rep("  function chTcDispatch(M) {\n", """  const CH_TC_ADD = [[25, ['robot']], [20, ['trbot', 'robot']], [15, ['trbot']]];   /* c1729: [동료 수 이상, 무리마다 하나씩 섞이는 로봇 — 여럿이면 번갈아 (모든 공장을 합쳐서 센다)] */
  function chTcAdd() { const n = chMisAllyN(), e = CH_TC_ADD.find((q) => n >= q[0]); if (!e) return []; const L = e[1]; if (L.length < 2) return L; const i = chC.addN || 0; chC.addN = i + 1; return [L[i % L.length]]; }
  function chTcDispatch(M) {
""")
rep("F0 = chTcOutPick(M, CH_TC_LV[chTcStg()]);", "F0 = chTcOutPick(M, CH_TC_LV[chTcStg()]).concat(chTcAdd()) /* c1729 */;")
io.open('c1729_patch.py', 'w', encoding='utf-8').write('C1729_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
