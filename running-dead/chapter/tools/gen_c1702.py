# c1702: 화학자 — 가스 안 쿨타임 능력 삭제 · 대신 보호가스가 나를 따라다닌다 (보호가스 무기 특성 +1은 그대로)
import io, re
S = io.open('c1701.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
def line(key):
    L = [l for l in S.split('\n') if key in l]; assert len(L) == 1, (key, len(L)); return L[0] + '\n'
rep(line('const CH_CHEM_CD = '), '')
rep("`보호가스 무기 강화 +1 · 보호가스 안에서 다른 무기 쿨타임 회복 속도 ${Math.round(CH_CHEM_CD * 100)}% 상승`", "'보호가스 무기 강화 +1 · 보호가스가 나를 따라다님'")
rep("보호가스 안에 있는 동안 다른 무기의 쿨타임 회복 속도가 ${Math.round(CH_CHEM_CD * 100)}% 상승합니다.`", "보호가스가 나를 따라다닙니다.`")
rep("+ dt * chChemK(it) * m /", "+ dt * m /")
rep("(it.t += dt * chChemK(it))", "(it.t += dt)")
rep(line('const chChemK = '), '')
rep("      const g = chGases[i]; g.t += dt;\n", "      const g = chGases[i]; g.t += dt; if (me && me.hp > 0 && chChr.has('chemist')) { g.x = me.foot.x; g.z = me.foot.z; g.space = me.space || null; g.grp.position.set(g.x, 0.03, g.z); }   /* c1702: 화학자 — 가스가 나를 따라다닌다 */\n")
io.open('c1702_patch.py', 'w', encoding='utf-8').write('C1702_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
