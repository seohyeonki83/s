# c1745: 자동차 테스트 창고 — 앞쪽 문 줄무늬는 원래대로 (안팎 다) · 뒤쪽 문만 안쪽에
import io
S = io.open('c1744.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
rep("sill: 0.4 /* c1744: 문턱 줄무늬 폭 — 문에서 안쪽으로만 */", "sill: [0.55, 0.4] /* c1745: 문턱 줄무늬 폭 — 앞쪽 문 (안팎에 걸침) · 뒤쪽 문 (안쪽만) */")
rep("const mt = tex(H.sill, H.door,", "const sw = H.sill[S.front ? 0 : 1], si = S.front ? 0 : sw / 2, mt = tex(sw, H.door,")
rep("strip(-H.sill / 2, H.sill / 2, -h2, h2,", "strip(-sw / 2, sw / 2, -h2, h2,")
rep("cx - S.fw[0] * H.sill / 2; q.position.z = cz - S.fw[1] * H.sill / 2;", "cx - S.fw[0] * si; q.position.z = cz - S.fw[1] * si;")
io.open('c1745_patch.py', 'w', encoding='utf-8').write('C1745_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
