# c1746: 자동차 테스트 창고 — 맞은 벽이 어느 쪽에서도 보이게: 윗면 · 끝면까지 빨갛게, 지붕에 가려진 벽은 지붕 위로 비치고, 안에서 꺼 둔 앞쪽 벽은 바닥 선이 빨갛게
import io
S = io.open('c1745.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
rep("const sides = [], topM = mat({ color: mix('wall', 1) }), piece", "const sides = [], solid = (c) => { const m = mat({ color: c }); m.userData.c0 = m.color.clone(); return m; }, piece")
rep("at(b1, y1, -T), at(a1, y1, -T)], topM);", "at(b1, y1, -T), at(a1, y1, -T)], Ms[2]);")
rep("const Mo = mat({ map: S.out }), Mi = mat({ map: S.inn }), R =", "const Mo = mat({ map: S.out }), Mi = mat({ map: S.inn }), Ms = [Mo, Mi, solid(mix('wall', 1))], R =")
rep("mats: [Mo, Mi], dead: false,", "mats: Ms, dead: false,")
rep("mat({ color: mix('wall', lk(S.tx * s, 0, S.tz * s)) }));", "Ms[Ms.push(solid(mix('wall', lk(S.tx * s, 0, S.tz * s)))) - 1]);")
rep("S.nz * d - T, S.nz * d + T]), inkM, -0.5);", "S.nz * d - T, S.nz * d + T]), inkM.clone(), -0.5);")
rep("Mt = mat({ color: mix('door', 1) })", "Mt = solid(mix('door', 1))")
rep("  function chCtTint(o, c) { for (const m of o.ct.mats) m.color.set(c); }", """  function chCtTint(o, c) { for (const m of o.ct.mats) { m.color.set(c); if (m.userData.c0) m.color.multiply(m.userData.c0); } }
  function chCtFlash(o, on) {   // c1746: 맞는 순간 — 벽 토막 전체. 지붕에 가려진 벽이면 그동안만 지붕 위로 비친다
    const P = o.ct, up = on && !P.S.front && o.B.roof.visible, K = CH_CT_HIT; chCtTint(o, on ? K.col : 0xffffff); if (P.base) P.base.material.color.set(on ? K.col : CH_CT_INK.col);
    if (!!P.up === up) return; P.up = up; P.mats.forEach((m, i) => { m.opacity = up ? (i ? K.up : 0) : 1; });
    P.G.traverse((q) => { if (q.isMesh) { q.material.depthTest = !up; q.renderOrder = o.B.ctRo + (up ? 0.06 : 0) + (q.ctO || 0); } });
  }""")
rep("  function chCtHouse(", "  const CH_CT_HIT = { col: 0xff5a4a, up: 0.75 };   // c1746: 맞은 벽 색 · 지붕 위로 비칠 때 진하기\n  function chCtHouse(")
rep("{ o.flT = undefined; chCtTint(o, 0xffffff); }", "{ o.flT = undefined; chCtFlash(o, false); }")
rep("if (!o.dead) { chCtTint(o, 0xff5a4a); o.flT = clock + 0.12; }", "if (!o.dead) { chCtFlash(o, true); o.flT = clock + 0.12; }")
io.open('c1746_patch.py', 'w', encoding='utf-8').write('C1746_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
