# c1737: 자동차 테스트 — 폭 5분의 1 줄이기 · 윗부분(창문 있는 곳) 높이 5분의 1 줄이기
import io
S = io.open('c1736.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
rep("[-0.356, 1.66], [0.534, 1.66],", "[-0.356, 1.52], [0.534, 1.52],")   # 0.96 + 0.70 × 0.8
rep("wh: [-0.704, 0.704] };", "wh: [-0.704, 0.704], wk: 0.8 /* c1737: 폭 배율 */ };")
rep("body = chCtBody(K); g.matrixAutoUpdate = false; body.scale.setScalar(s);", "body = chCtBody(K); g.matrixAutoUpdate = false; body.scale.set(s, s, s * K.wk); for (const o of body.children) if (o.ctN) { o.ctN.z /= K.wk; o.ctN.normalize(); }")
rep("K.w[i] * d * s]))", "K.w[i] * d * s * K.wk]))")
rep("hw: K.w[0] * s,", "hw: K.w[0] * s * K.wk,")
io.open('c1737_patch.py', 'w', encoding='utf-8').write('C1737_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
