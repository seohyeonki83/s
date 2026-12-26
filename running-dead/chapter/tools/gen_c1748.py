# c1748: 자동차 테스트 창고 — 지붕에 가려진 벽이 맞으면 빨간 단색 면 하나만 깜빡인다 (창문 · 선 · 윗면 없이). 보이는 벽은 그대로
import io
S = io.open('c1747.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
rep("const CH_CT_HIT = { col: 0xff5a4a, up: 0.75 };   // c1746: 맞은 벽 색 · 지붕 위로 비칠 때 진하기", "const CH_CT_HIT = { col: 0xff5a4a, edge: -0.2 };   // c1746: 맞은 벽 색 · c1748: 벽이 이보다 옆을 보면 안쪽 면이 선으로만 보여서 두께 면을 쓴다")
rep("      S.P.push(P); return P; };", """      { const fl = P.flat = poly(rot, S.fw[1] > CH_CT_HIT.edge ? [at(a1, y1, T), at(b1, y1, T), at(b1, y1, -T), at(a1, y1, -T)] : [at(a2, y0, -T), at(b2, y0, -T), at(b2, y1, -T), at(a2, y1, -T)], mat({ color: CH_CT_HIT.col, depthTest: false, depthWrite: false })); fl.position.copy(G.position); fl.ctO = 0.06; fl.visible = false; }   // c1748: 지붕에 가려진 채 맞으면 이 면만
      S.P.push(P); return P; };""")
rep("""    const P = o.ct, up = on && !P.S.front && o.B.roof.visible, K = CH_CT_HIT; chCtTint(o, on ? K.col : 0xffffff); if (P.base) P.base.material.color.set(on ? K.col : CH_CT_INK.col);
    if (!!P.up === up) return; P.up = up; P.mats.forEach((m, i) => { m.opacity = up ? (i ? K.up : 0) : 1; });
    P.G.traverse((q) => { if (q.isMesh) { q.material.depthTest = !up; q.renderOrder = o.B.ctRo + (up ? 0.06 : 0) + (q.ctO || 0); } });
""", """    const P = o.ct, K = CH_CT_HIT; chCtTint(o, on ? K.col : 0xffffff); if (P.base) P.base.material.color.set(on ? K.col : CH_CT_INK.col); P.hot = on;
""")
rep("벽 토막 전체. 지붕에 가려진 벽이면 그동안만 지붕 위로 비친다", "벽 토막 전체. 지붕에 가려진 벽이면 그동안만 지붕 위에 빨간 면 하나 (c1748)")
rep("{ P.G.visible = vis(P); if (P.base)", "{ const up = !!P.hot && !P.dead && !P.S.front && B.roof.visible; P.flat.visible = up; P.G.visible = vis(P) && !up; if (P.base)")
io.open('c1748_patch.py', 'w', encoding='utf-8').write('C1748_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
