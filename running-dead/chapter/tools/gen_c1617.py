import pathlib
s = pathlib.Path('c1616.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("const CH_TC_ALLY = {", "const CH_TC_SUBT = { e: 290, n: 300, h: 310 } /* c1617: 타입 C 서브 미션 — 쉬움 · 보통 · 어려움 (초 안에 클리어) */, CH_TC_ALLY = {")
rep("CH_TC ? 'ally' /* c1515 */", "CH_TC ? 'time' /* c1617: 타입 C — 시간 안에 클리어 (전 c1515: 동료 모으기) */")
rep("if (CH_TB) return CH_TB_SUBT[d] + '초 안에 클리어';", "if (CH_TB) return CH_TB_SUBT[d] + '초 안에 클리어'; if (CH_TC) return CH_TC_SUBT[d] + '초 안에 클리어';   /* c1617 */")
rep("tc ? '동료 ' + CH_TC_ALLY[d] + '마리 모으기'", "tc ? CH_TC_SUBT[d] + '초 안에 클리어' /* c1617 */")
rep("function chMisKind(i) { return CH_TYPEB ? 'time'", "function chMisKind(i) { return CH_TYPEB || CH_TYPEC /* c1617 */ ? 'time'")
rep("  function chMisLeft(i) {                       // c662: 시간 미션 — 남은 초\n", "  function chMisLeft(i) {                       // c662: 시간 미션 — 남은 초\n    if (CH_TYPEC) return Math.max(0, CH_TC_SUBT[CH_DIF] - (chC ? chC.T : 0));   /* c1617: 타입 C — 클리어하면 시계가 멈춘다 */\n")
rep("      if (chMisKind(0) === 'nodie' && !chDieN && !me.dead) chMis[0].done = true;", "      if (chMisKind(0) === 'nodie' && !chDieN && !me.dead) chMis[0].done = true;\n      if (CH_TYPEC && chMisLeft(0) > 0) chMis[0].done = true;   /* c1617: 타입 C — 시간 안에 클리어 */")
rep("else if (CH_TYPEC && !CH_BR && win) { R.push(", "else if (CH_TYPEC && !CH_BR && win) { if (chMisLeft(0) > 0) chMis[0].done = true; /* c1617 */ R.push(")
pathlib.Path('c1617_patch.py').write_text('C1617_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
