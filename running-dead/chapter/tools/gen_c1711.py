# c1711: 군사기지(타입 B) 어려움 — 핵 3개 → 2개
import io
S = io.open('c1710.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
rep("CH_TB_CORES = { e: 1, n: 2, h: 3 }", "CH_TB_CORES = { e: 1, n: 2, h: 2 /* c1711: 3 → 2 */ }")
rep("(CH_TYPEB ? 1.1 : 1) /* c1710: 군사기지 핵만 10% 느리게 (군수공장 보스는 그대로) */ * CH_TB_CORES[CH_DIF]", "(CH_TYPEB ? 1.1 * CH_TB_CORES[CH_DIF] : { e: 1, n: 2, h: 3 }[CH_DIF]) /* c1710: 군사기지 핵만 10% 느리게 · c1711: 군수공장 보스는 핵 수가 바뀌어도 그대로 */")
io.open('c1711_patch.py', 'w', encoding='utf-8').write('C1711_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
