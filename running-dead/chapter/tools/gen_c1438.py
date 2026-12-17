import pathlib
s = pathlib.Path('c1437.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("chTbSkT = () => CH_TB_SK_T0 * (CH_DIF === 'h' ? 1.3 : CH_DIF === 'n' ? 1.2 : 1) /* c1437: 보통 20% · 어려움 30% 느리게 */", "chTbSkT = () => ({ e: 10, n: 8, h: 6 })[CH_DIF] * CH_TB_CORES[CH_DIF] /* c1438: 핵이 다 살아 있을 때 전체로 쉬움 10 · 보통 8 · 어려움 6초마다 하나 — 핵 하나 = 그 × 핵 수 (깨질수록 드물어진다) */ /* c1437: 보통 20% · 어려움 30% 느리게 */")
rep("c.skT = -i * chTbSkT() / n;", "c.skT = chTbSkT() * (1 - (i + 1) / n) /* c1438: 첫 핵은 전체 간격(쉬움 10 · 보통 8 · 어려움 6초) 뒤에 · 그 뒤로 같은 간격으로 번갈아 */;")
rep("    if (!chB.fx) chTbSkInit();\n    for (const c of chB.cores) { const G = c.skG; if (!G) continue;", "    if (!chB.fx) chTbSkInit();\n    { const A = chB.cores.filter((c) => chTbAlive(c)); if (chB.skA === undefined) chB.skA = A.length; if (A.length && A.length < chB.skA) { chB.skA = A.length; const T = chTbSkT(); A.sort((a, b) => b.skT - a.skT); if (chB.act && chB.skLast !== undefined) A[0].skT = T - Math.max(0, chB.skLast + T / A.length - clock); for (let k = 1; k < A.length; k++) A[k].skT = A[0].skT - k * T / A.length; } }   /* c1438: 핵이 깨지면 남은 핵끼리 차례를 다시 고르게 — 다음 스킬은 마지막 스킬 + 새 간격 */\n    for (const c of chB.cores) { const G = c.skG; if (!G) continue;")
rep("if (c.skT >= chTbSkT()) { c.skT -= chTbSkT(); chTbSkill(c,", "if (c.skT >= chTbSkT()) { c.skT -= chTbSkT(); chB.skLast = clock; chTbSkill(c,")
import pathlib; pathlib.Path('c1438_patch.py').write_text('C1438_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
