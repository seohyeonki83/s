# c1714: 군사기지 시작 연출 — 거점을 보여 주는 시간 1.5 → 2초 (세 마리가 그 시간에 고르게 나온다)
import io
S = io.open('c1713.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
rep("const CH_TB_SHOW = 1.5,", "const CH_TB_SHOW = 2 /* c1714: 1.5 → 2 */,")
rep("CH_TB_SHOWG = 0.42,", "CH_TB_SHOWG = CH_TB_SHOW * 0.28,")
io.open('c1714_patch.py', 'w', encoding='utf-8').write('C1714_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
