# c1707: 불도저 삽날에 검은 테두리 (회색이라 도로에 묻히던 것)
import io
S = io.open('c1706.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
rep("car.g.add(mg(0.16, CAR_W * 1.18, Lb / 2 + 0.1, 0, 0x6d7279, 0)", "car.g.add(mg(0.295, CAR_W * 1.18 + 0.1, Lb / 2 + 0.1175, 0, 0x000000, -1) /* c1707: 삽날 검은 테두리 */, mg(0.16, CAR_W * 1.18, Lb / 2 + 0.1, 0, 0x6d7279, 0)")
io.open('c1707_patch.py', 'w', encoding='utf-8').write('C1707_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
