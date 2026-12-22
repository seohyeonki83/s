# c1696: 화학자 너프 — 보호가스 안에서 다른 무기 쿨타임 회복 속도 +50% → +20% (사용자: "화학자가 너무 세다"). 값은 한 곳, 글자도 그 값에서
import io
S = io.open('c1695.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
rep("  const CH_CG_D = { wanted: ", "  const CH_CHEM_CD = 0.2;   /* c1696: 화학자 — 보호가스 안에 있는 동안 다른 무기 쿨타임 회복 속도 +20% (전 50%) · 설명 글자도 이 값 */\n  const CH_CG_D = { wanted: ")
rep("'보호가스 무기 강화 +1 · 보호가스 안에서 다른 무기 쿨타임 회복 속도 50% 상승'", "`보호가스 무기 강화 +1 · 보호가스 안에서 다른 무기 쿨타임 회복 속도 ${Math.round(CH_CHEM_CD * 100)}% 상승`")
rep("'보호가스에서 해금된 모든 무기 특성이 +1단계 올라갑니다.<br><br>보호가스 안에 있는 동안 다른 무기의 쿨타임 회복 속도가 50% 상승합니다.'", "`보호가스에서 해금된 모든 무기 특성이 +1단계 올라갑니다.<br><br>보호가스 안에 있는 동안 다른 무기의 쿨타임 회복 속도가 ${Math.round(CH_CHEM_CD * 100)}% 상승합니다.`")
rep("chChr.has('chemist') && me && chInGas(me) ? 1.5 : 1;", "chChr.has('chemist') && me && chInGas(me) ? 1 + CH_CHEM_CD : 1;")
io.open('c1696_patch.py', 'w', encoding='utf-8').write('C1696_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
