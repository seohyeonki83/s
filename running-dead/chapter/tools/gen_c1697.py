# c1697: 장갑차 체력 10% 낮추기 (사용자: "장갑차 HP 10% 낮추죠. 모든 등장하는 장갑차 전부 다야"). 탱크는 같은 식을 나눠 쓰지만 따로 정한 값이라 그대로
import io
S = io.open('c1696.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
rep("* 1.2 /* c1257: 장갑차 20% 더 ↑ */; }", "* 1.2 /* c1257: 장갑차 20% 더 ↑ */ * (car.big ? 1 : 0.9) /* c1697: 장갑차 체력 10% ↓ (탱크는 따로 정한 값 그대로) */; }")
io.open('c1697_patch.py', 'w', encoding='utf-8').write('C1697_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
