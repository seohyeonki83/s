# c1736: 자동차 테스트 — 전체 채도 조금 올리기 (차체 · 유리 · 전조등 · 바퀴)
import io
S = io.open('c1735.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
a = S.index("body: ['#f0654f'"); b = S.index(" /* c1735: [빛 받을 때, 그늘] */", a)
rep(S[a:b], "body: ['#f5523a', '#c41d20'], glass: ['#72b4f0', '#1c69ab'] /* 앞 · 뒤 · 옆 모두 */, trim: ['#4c5874', '#351e2b'], lamp: ['#ffea86', '#f5b22e'], tail: ['#bd1524', '#8c1022'], tire: ['#444b66', '#2b202d'], rim: ['#f5eff2', '#b6afc8'], hub: ['#838caa', '#535a7c'] /* c1736: 채도 조금 ↑ */")
io.open('c1736_patch.py', 'w', encoding='utf-8').write('C1736_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
