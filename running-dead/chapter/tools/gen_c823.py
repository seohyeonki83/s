import pathlib, re
s = pathlib.Path('c822.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):                              # 그 글이 든 줄 전체 (한 줄뿐이어야 한다)
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor))
    i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def subs(anchor, pairs):
    L = line(anchor); N = L
    for x, y in pairs:
        assert N.count(x) == 1, (anchor[:60], x[:80], N.count(x)); N = N.replace(x, y)
    rep(L, N)
def sub(anchor, x, y): subs(anchor, [(x, y)])
def cut(a, z):
    assert s.count(a) == 1 and s.count(z) == 1, (a[:60], s.count(a), z[:60], s.count(z))
    i = s.index(a); j = s.index(z); assert i < j; return s[i:j]

# ══ c823: ① 연기 · 불 · 스파크 등 땅 이펙트는 어둠(안 보이는 곳) 위에 안 보이게 ② 산성이 벽 · 문 · 차 · 바리케이트 · 사물에도 묻어 도트 피해 (숫자는 바리케이트만)
#         ③ 산성 묻은 곳마다 부글부글 거품 + 작은 하얀 연기 ④ 자폭 돌진 좀비 머리 아이콘 = 녹색 폭발 ⑤ 산성 폭발 아이콘 = 녹색 액체 폭발 ══
rep("    const f = { s, t: -delay, life, s0, s1, vx, vy, vz, op };", "    const f = { s, t: -delay, life, s0, s1, vx, vy, vz, op, ox: x, oz: z, visT: 0 };   /* c823: 땅 자리 */")
rep("      const f = fx[i]; f.t += dt;\n      if (f.t < 0) continue;", "      const f = fx[i]; f.t += dt;\n      if (CHAPTER && !f.late && (f.visT -= dt) <= 0) { f.visT = 0.15; f.s.visible = chLitXZ(f.ox, f.oz); }   /* c823: 어둠 위엔 안 보인다 */\n      if (f.t < 0) continue;")
LIT = r'''
  const chLitC = new Map();   /* c823: 땅 한 칸이 밝은가 (나·동료 누구 하나가 인지거리 안에서 벽에 안 가리고 본다) — 0.2초 기억 */
  function chLitXZ(x, z) { if (!CHAPTER || typeof zCells === 'undefined' || !me) return true; const k = Math.round(x * 2) * 100003 + Math.round(z * 2), c = chLitC.get(k); if (c && clock - c.t < 0.2) return c.v;
    let v = false; for (const q of nearIn(zCells, x, z, eyeMaxR + RADIUS, viBuf)) { if (!isZombie(q) || Math.hypot(x - q.foot.x, z - q.foot.z) > q.sense) continue; if (!blocked(q.foot.x, q.foot.z, x, z)) { v = true; break; } }
    if (chLitC.size > 4000) chLitC.clear(); chLitC.set(k, { t: clock, v }); return v; }
  const chAcidObjL = [];   /* c823: 산성이 묻은 벽 · 문 · 차 · 바리케이트 · 사물 */
  function chAcidBub(x, z, k = 1) { if (!chLitXZ(x, z)) return; const a = Math.random() * Math.PI * 2, r = rand(0, 0.35) * k;   /* c823: 부글부글 — 연두 거품이 부풀다 터지고 작은 하얀 김 */
    const b = puff(x + Math.cos(a) * r, rand(0.2, 0.6), z + Math.sin(a) * r, Math.random() < 0.5 ? 0x9cff3a : 0x5fcf3a, 0.08 * k, rand(0.2, 0.3) * k, rand(0.25, 0.4), 0, rand(0.3, 0.7), 0, 0.95); b.s.material.map = flashTex; b.peak = true;
    if (Math.random() < 0.45) puff(x + Math.cos(a) * r, 0.5, z + Math.sin(a) * r, 0xeef8e8, 0.12 * k, rand(0.45, 0.7) * k, rand(0.6, 0.9), rand(-0.1, 0.1), rand(0.6, 1.0), rand(-0.1, 0.1), 0.45); }
  function chAcidObj(o, kind, T, x, z) { const e = chAcidObjL.find((q) => q.o === o); if (e) { e.T = Math.max(e.T, T); return; } chAcidObjL.push({ o, kind, T, t: 0, x, z, bt: 0, num: kind === 'obj' && !!(o.car && o.car.barr) }); }
  function chAcidObjTick(dt) { const d = (CH_ACID_DOT + chAcidB()) * CH_UPK.atk;
    for (let i = chAcidObjL.length - 1; i >= 0; i--) { const e = chAcidObjL[i], o = e.o;
      if (o.dead || o.off || (e.T -= dt) <= 0) { chAcidObjL.splice(i, 1); continue; }
      if (me && Math.hypot(e.x - me.foot.x, e.z - me.foot.z) < 26 && (e.bt -= dt) <= 0) { e.bt = rand(0.12, 0.3); chAcidBub(e.x, e.z, e.kind === 'obj' && o.car ? 1.4 : 1); }
      if ((e.t += dt) < CH_DOT_T) continue; e.t -= CH_DOT_T;
      if (e.kind === 'safe') { if (o.inv || !(o.hp > 0)) continue; o.hp -= d; if (o.hp <= 0) breakSafe(o); continue; }
      if (!(o.hp > 0)) continue; o.hp -= d; if (e.num) chDotPop(e.x + 0.6, e.z, CH_ACID_DOT + chAcidB());   // 숫자는 바리케이트만 (벽 · 차 · 문 · 사물은 중립)
      if (o.hp <= 0) breakObj(o); } }
  function chAcidSpread(x, zz, R, T, sp) {   /* c823: 산성피가 닿은 벽 · 문 · 차 · 바리케이트 · 사물 */
    const p = { foot: { x, z: zz }, r: BODY, space: sp };
    for (const L of [objs, chDecoObjs]) for (const o of L) { if (o.dead || o.off || o.type === 'table') continue; const ox = o.car ? o.car.x : o.foot ? o.foot.x : 0, oz = o.car ? o.car.z : o.foot ? o.foot.z : 0; if (Math.abs(ox - x) > R + 4 || Math.abs(oz - zz) > R + 4) continue; if (objGap(o, p) > R) continue; const [px, pz] = objPoint(o, p), dl = Math.hypot(x - px, zz - pz) || 1, qx = px + (x - px) / dl * Math.min(0.25, dl), qz = pz + (zz - pz) / dl * Math.min(0.25, dl); if (blocked(x, zz, qx, qz)) continue; chAcidObj(o, 'obj', T, px, pz); }
    for (const o of chWallObjs) { if (o.dead) continue; const q = o.seg; if (Math.min(q[0], q[2]) > x + R + 0.5 || Math.max(q[0], q[2]) < x - R - 0.5 || Math.min(q[1], q[3]) > zz + R + 0.5 || Math.max(q[1], q[3]) < zz - R - 0.5) continue; const n = nearestOn(q, x, zz); if (Math.hypot(n.x - x, n.y - zz) > R) continue; chAcidObj(o, 'wall', T, n.x, n.y); }
    for (const b of nearIn(cCells, x, zz, R + 1.5, chAcBuf)) { if (b.kind !== 'safe' || b.dead || b.inv || (b.space || null) !== (sp || null)) continue; if (Math.hypot(b.foot.x - x, b.foot.z - zz) - (b.r || 0.4) > R) continue; chAcidObj(b, 'safe', T, b.foot.x, b.foot.z); }
  }
'''
rep("  function chAcidOn(e, T) {", LIT + "  function chAcidOn(e, T) {")
rep("    if (!z.space) chDroneAcid(x, zz, R, T, true);", "    chAcidSpread(x, zz, R, T, z.space);   /* c823 */\n    if (!z.space) chDroneAcid(x, zz, R, T, true);")
rep("      if (gone || !e.acid.length) {", "      if (!gone && e.acid.length && me && (e.bubT = (e.bubT || 0) - dt) <= 0) { e.bubT = rand(0.15, 0.32); const ex = car ? e.x : e.foot.x, ez = car ? e.z : e.foot.z; if (Math.hypot(ex - me.foot.x, ez - me.foot.z) < 26) chAcidBub(ex, ez, car ? 1.6 : 0.9); }   /* c823: 부글부글 */\n      if (gone || !e.acid.length) {")
rep("  function chAcidTick(dt) {", "  function chAcidTick(dt) {\n    if (CHAPTER) chAcidObjTick(dt);   /* c823 */")
rep("    for (const f of fx) scene.remove(f.s);\n    fx.length = 0; if (CHAPTER) chEmit.length = 0;   /* c822 */", "    for (const f of fx) scene.remove(f.s);\n    fx.length = 0; if (CHAPTER) { chEmit.length = 0; chAcidObjL.length = 0; }   /* c822 · c823 */")
L = line("  const chBombTex = (() =>"); 
L2 = line("    g.beginPath(); g.moveTo(48, 16); g.bezierCurveTo(62, 36, 70, 46, 70, 58);")
rep(L2, "    { g.beginPath(); for (let i = 0; i < 16; i++) { const a = i / 16 * Math.PI * 2 - Math.PI / 2, r = i % 2 ? 17 : 34; g.lineTo(48 + Math.cos(a) * r, 50 + Math.sin(a) * r); } g.closePath(); g.fillStyle = '#7ed321'; g.fill(); g.beginPath(); for (let i = 0; i < 16; i++) { const a = i / 16 * Math.PI * 2 - Math.PI / 2 + 0.2, r = i % 2 ? 8 : 18; g.lineTo(48 + Math.cos(a) * r, 50 + Math.sin(a) * r); } g.closePath(); g.fillStyle = '#d8ff9a'; g.fill(); }   /* c823: 녹색 폭발 (물방울 대신) */")
rep("    g.beginPath(); g.arc(40, 60, 6, 0, Math.PI * 2); g.fillStyle = '#d8ff9a'; g.fill(); return new THREE.CanvasTexture(cv); })();", "    return new THREE.CanvasTexture(cv); })();")
rep("""    acid: svgI('<path d="M12 2C9 7 5 10.5 5 14.5a7 7 0 0 0 14 0C19 10.5 15 7 12 2z" fill="#7ed321"/><circle cx="9.5" cy="14" r="1.6" fill="#d8ff9a"/><circle cx="13.5" cy="17" r="1.1" fill="#d8ff9a"/><circle cx="20" cy="6" r="1.4" fill="#7ed321"/><circle cx="4" cy="7" r="1" fill="#7ed321"/>'),""",
    """    acid: svgI('<path d="M12 3.5c1 2.6 1.6 4 3.4 3.6 1.9-.4 3.2-1.8 4 .1.7 1.6-1.3 2.6-1 4.3.3 1.6 2.6 2 2 3.8-.6 1.7-2.7.7-3.9 1.9-1.1 1.1-.2 3.7-2 4-1.8.4-1.8-2.2-3.5-2.2s-1.7 2.6-3.5 2.2c-1.8-.3-.9-2.9-2-4-1.2-1.2-3.3-.2-3.9-1.9-.6-1.8 1.7-2.2 2-3.8.3-1.7-1.7-2.7-1-4.3.8-1.9 2.1-.5 4-.1C10.4 7.5 11 6.1 12 3.5z" fill="#7ed321"/><circle cx="12" cy="13" r="3.2" fill="#d8ff9a"/><circle cx="3" cy="4" r="1.3" fill="#7ed321"/><circle cx="21.2" cy="3.6" r="1.1" fill="#7ed321"/><circle cx="21.5" cy="21" r="1" fill="#7ed321"/>'),   /* c823: 녹색 액체 폭발 */""")
pathlib.Path('c823_patch.py').write_text('C823_R = ' + repr(R) + '\n')
print(len(R))
