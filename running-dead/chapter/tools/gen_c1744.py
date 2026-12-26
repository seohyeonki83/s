# c1744: 자동차 테스트 창고 — 문턱 노란 · 검은 줄무늬는 건물 안쪽에만
import io
S = io.open('c1743.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
rep("front: 0.06 };", "front: 0.06, sill: 0.4 /* c1744: 문턱 줄무늬 폭 — 문에서 안쪽으로만 */ };")
rep("const mt = tex(0.55, H.door,", "const mt = tex(H.sill, H.door,")
rep("strip(-0.275, 0.275, -h2, h2,", "strip(-H.sill / 2, H.sill / 2, -h2, h2,")
rep("q.position.x = cx; q.position.z = cz;", "q.position.x = cx - S.fw[0] * H.sill / 2; q.position.z = cz - S.fw[1] * H.sill / 2;")
io.open('c1744_patch.py', 'w', encoding='utf-8').write('C1744_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
