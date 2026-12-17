import pathlib
s = pathlib.Path('c1425.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("const CH_TB_LIM = { e: 220, n: 310, h: 410 } /* c1397: 30초씩 더 */, CH_TB_SUB = 0.7,", "const CH_TB_LIM = { e: 250, n: 340, h: 440 } /* c1426: 30초씩 더 */ /* c1397: 30초씩 더 */, CH_TB_SUBT = { e: 220, n: 310, h: 410 } /* c1426: 서브 미션 = 그전 제한 시간 */,")
rep("if (CH_TB) return Math.round(CH_TB_LIM[d] * CH_TB_SUB) + '초 안에 클리어';", "if (CH_TB) return CH_TB_SUBT[d] + '초 안에 클리어';   /* c1426 */")
rep("if (CH_TYPEB) return Math.max(0, CH_TB_LIM[CH_DIF] * CH_TB_SUB - (chB ? chB.T : 0));", "if (CH_TYPEB) return Math.max(0, CH_TB_SUBT[CH_DIF] - (chB ? chB.T + (chB.mopE || 0) /* c1426: 잔당 처리 시간도 센다 */ : 0));")
rep("if ((chB.mopT -= dt) <= 0) { chB.mopT = 0; chMisHud(); chRunResult(false); }", "chB.mopE = (chB.mopE || 0) + dt;   /* c1426: 서브 미션용 — 잔당 처리에 쓴 시간 */\n        if ((chB.mopT -= dt) <= 0) { chB.mopT = 0; chMisHud(); chRunResult(false); }")
import pathlib; pathlib.Path('c1426_patch.py').write_text('C1426_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
