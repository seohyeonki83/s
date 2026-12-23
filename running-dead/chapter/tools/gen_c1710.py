# c1710: 군사기지(타입 B) — 공장 생산 쿨타임 10% 느리게 · 핵 스킬 쿨타임 10% 느리게 · 핵 체력 10% ↓
import io
S = io.open('c1709.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
rep("const chTbMkT = () => CH_TB_MK_T * 1.15;", "const chTbMkT = () => CH_TB_MK_T * 1.15 * 1.1 /* c1710: 10% 더 느리게 */;")
rep("({ e: 10, n: 8, h: 6 })[CH_DIF] * CH_TB_CORES[CH_DIF]", "({ e: 10, n: 8, h: 6 })[CH_DIF] * (CH_TYPEB ? 1.1 : 1) /* c1710: 군사기지 핵만 10% 느리게 (군수공장 보스는 그대로) */ * CH_TB_CORES[CH_DIF]")
rep("CH_TB_COREK = 24 * 0.95", "CH_TB_COREK = 24 * 0.9 /* c1710: 핵 체력 10% ↓ */ * 0.95")
io.open('c1710_patch.py', 'w', encoding='utf-8').write('C1710_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
