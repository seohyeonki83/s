# c1715: 군사기지 시작 연출 — 카메라가 내려오는 시간 0.6 → 1.2초 (맵을 훑어 보게)
import io
S = io.open('c1714.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
rep("const CH_TB_INTRO = 0.6; ", "const CH_TB_INTRO = 1.2 /* c1715: 0.6 → 1.2 */; ")
io.open('c1715_patch.py', 'w', encoding='utf-8').write('C1715_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
