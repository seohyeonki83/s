import pathlib, re
s = pathlib.Path('c821.mjs').read_text()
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

# ══ c822: 연출 — 카메라 흔들림(작게 · 보통 · 강하게) · 차 폭발 불길 5초 + 섬광 · 기계 적 전기 스파크 · 주유기 폭발 + 계속 타는 불 · 바리케이트 · 문 덩어리 · 전자기기 사물(서버 · 모니터) + 부서지면 스파크 후 지지직 ══
FX = r'''
  // ── c822: 연출 — 흔들림 · 불길 · 전기 스파크 ──
  let chShA = 0, chShT = 0;
  function chShake(k, x, z) { if (!CHAPTER || !me) return; if (x !== undefined && Math.hypot(x - me.foot.x, z - me.foot.z) > 14) return; const a = k === 's' ? 0.09 : k === 'b' ? 0.5 : 0.22; if (a > chShA) chShA = a; }   // 작게 s · 보통 n · 강하게 b
  const chEmit = [], CH_ELEC = new Set(['pc', 'tv', 'atm', 'radio', 'vending', 'scope', 'server', 'monitor']);
  function chFlame(x, z, k) { const a = Math.random() * Math.PI * 2, r = rand(0, 0.45) * k; puff(x + Math.cos(a) * r, 0.3, z + Math.sin(a) * r, Math.random() < 0.5 ? 0xff7a1a : 0xffc23a, rand(0.5, 0.8) * k, rand(1.2, 1.8) * k, rand(0.4, 0.65), rand(-0.3, 0.3), rand(1.6, 2.6), rand(-0.3, 0.3), 0.9); }
  function chSmoke(x, z, k) { puff(x + rand(-0.3, 0.3) * k, 0.9, z + rand(-0.3, 0.3) * k, 0x2e2e2e, rand(0.6, 0.9) * k, rand(2.2, 3.2) * k, rand(1.6, 2.4), rand(-0.3, 0.3), rand(0.8, 1.4), rand(-0.3, 0.3), 0.55); }
  function chFire(x, z, dur, k = 1) { chEmit.push({ x, z, t: 0, dur, k, acc: 0, sm: 0 }); }   // 불길 — dur초 동안 (끝 40%에서 사그라짐) · Infinity면 계속
  function chSparks(x, z, n, y = 0.6, k = 1) {   // 전기 스파크 — 하얀 파란 섬광 + 사방으로 튀는 불티
    const f = puff(x, y, z, 0xcff6ff, 0.6 * k, 3.2 * k, 0.14, 0, 0, 0, 1); f.s.material.map = flashTex; f.peak = true;
    for (let i = 0; i < n; i++) { const a = Math.random() * Math.PI * 2, sp = rand(4, 9) * k; const g = puff(x, y, z, Math.random() < 0.5 ? 0xffffff : 0x8fe3ff, 0.22 * k, 0.04, rand(0.16, 0.3), Math.cos(a) * sp, rand(1, 4), Math.sin(a) * sp, 1); g.s.material.map = flashTex; g.peak = true; }
  }
  function chCrackle(x, z) { if (chEmit.filter((e) => e.cr).length < 40) chEmit.push({ x, z, cr: true, nx: rand(0.3, 0.9) }); }   // 부서진 전자기기 — 계속 지지직
  function chElecBreak(x, z) { chSparks(x, z, 14, 0.7); chCrackle(x, z); }
  function chPumpBoom(b) { const x = b.foot.x, z = b.foot.z; boom(x, z); const f = puff(x, 0.7, z, 0xffffff, 2.4, 16, 0.2, 0, 0, 0, 1); f.s.material.map = flashTex; f.peak = true;
    for (let i = 0; i < 16; i++) { const a = i / 16 * Math.PI * 2 + rand(-0.2, 0.2), sp = rand(3, 6); puff(x, 0.5, z, i % 2 ? 0xff5a10 : 0xffb020, 1.4, rand(3.5, 5.5), rand(0.45, 0.7), Math.cos(a) * sp, rand(1.5, 3), Math.sin(a) * sp, 0.95, rand(0, 0.08)); }   // 불길 폭파
    chFire(x, z, Infinity, 1.3); chShake('n', x, z); }
  function chEmitTick(dt) {
    for (let i = chEmit.length - 1; i >= 0; i--) { const e = chEmit[i]; const near = me && Math.hypot(e.x - me.foot.x, e.z - me.foot.z) < 26;
      if (e.cr) { if ((e.nx -= dt) <= 0) { e.nx = rand(0.35, 1.3); if (near) chSparks(e.x, e.z, 4, rand(0.4, 0.9), 0.6); } continue; }
      e.t += dt; if (e.t >= e.dur) { chEmit.splice(i, 1); continue; }
      const q = e.dur === Infinity ? 1 : Math.min(1, (1 - e.t / e.dur) / 0.4); if (!near) continue;
      e.acc += dt * 14 * q; while (e.acc >= 1) { e.acc -= 1; chFlame(e.x, e.z, e.k * (0.6 + 0.4 * q)); }
      e.sm += dt * 3 * q; while (e.sm >= 1) { e.sm -= 1; chSmoke(e.x, e.z, e.k); }
    }
  }
'''
rep("  function breakSafe(b) {", FX + "  function breakSafe(b) {")
rep("if (b.prop === 'pump') boom(b.foot.x, b.foot.z);", "if (b.prop === 'pump') chPumpBoom(b); if (CH_ELEC.has(b.prop)) chElecBreak(b.foot.x, b.foot.z);   /* c822 */")
rep("dust(o.L.cx, o.L.cz, 18, 1.4); debris(o.L.cx, o.L.cz, 18, DOOR_BITS, 0.4, 6.5);", "dust(o.L.cx, o.L.cz, 18, 1.4); debris(o.L.cx, o.L.cz, 18, DOOR_BITS, 0.4, 6.5); if (CHAPTER) debris(o.L.cx, o.L.cz, 7, DOOR_BITS, 0.85, 5);   /* c822: 큰 덩어리 */")
rep("if (c.barr) { dust(c.x, c.z, 18, 1.8); c.wreckT = 9; } else { boom(c.x, c.z); dust(c.x, c.z, 14, 2);",
    "if (c.barr) { dust(c.x, c.z, 18, 1.8); c.wreckT = 9; if (CHAPTER) debris(c.x, c.z, 12, [0xd94a2b, 0xf2f2f2, 0x3a3a3a, 0x8a8f96], 0.7, 5.5);   /* c822: 바리케이트 덩어리 */ } else { boom(c.x, c.z); if (CHAPTER) { const fl = puff(c.x, 0.7, c.z, 0xffffff, 2, 13, 0.18, 0, 0, 0, 1); fl.s.material.map = flashTex; fl.peak = true; chFire(c.x, c.z, 5, c.tank ? 1.5 : 1); chShake(c.tank ? 'b' : 's', c.x, c.z); }   /* c822: 섬광 · 불길 5초 · 흔들림 (보스는 강하게) */ dust(c.x, c.z, 14, 2);")
rep("    boom(c.foot.x, c.foot.z); dust(c.foot.x, c.foot.z, 12, 1.6); debris(c.foot.x, c.foot.z, 12, [0x2f5a1a, 0x2a2f35, 0x151515], 0.35, 6);",
    "    boom(c.foot.x, c.foot.z); dust(c.foot.x, c.foot.z, 12, 1.6); debris(c.foot.x, c.foot.z, 12, [0x2f5a1a, 0x2a2f35, 0x151515], 0.35, 6); if (CHAPTER) { chSparks(c.foot.x, c.foot.z, 14, 0.7, c.turret ? 1.3 : 1); chShake('s', c.foot.x, c.foot.z); }   /* c822: 기계 — 전기 스파크 · 작게 흔들림 */")
rep("if (d.dead) return; d.dead = true;", "if (d.dead) return; d.dead = true; if (CHAPTER) { chSparks(d.x, d.z, 10, d.s.position.y); chShake('s', d.x, d.z); }   /* c822 */")
rep("  function landHit(a, v, dmg = DAMAGE) {\n", "  function landHit(a, v, dmg = DAMAGE) {\n    if (CHAPTER && v === me && a && a.sniper) chShake('n');   /* c822: 저격총에 맞으면 */\n")
rep("    if (same || sp < CH_VN_MIN || b.hitT || b.knockT > 0) return;\n", "    if (same || sp < CH_VN_MIN || b.hitT || b.knockT > 0) return;\n    if (b === me) chShake('n');   /* c822: 차 · 보스에 치이면 */\n")
rep("    if (v.hp <= 0 || v.mode === 'bite') return;\n    const T = ARMOR_KT * 6 / 12", "    if (v.hp <= 0 || v.mode === 'bite') return;\n    if (v === me) chShake('n');   /* c822: 보스 돌진 */\n    const T = ARMOR_KT * 6 / 12")
rep("    const f = puff(x, 0.5, zz, 0xd8ff9a, R * 0.8, R * 2.4, 0.22, 0, 0, 0, 0.9);", "    const f = puff(x, 0.5, zz, 0xd8ff9a, R * 0.8, R * 2.4, 0.22, 0, 0, 0, 0.9); chShake('s', x, zz);   /* c822 */")
rep("      if (!(kind === 'mutate' ? useMutate() : useBomb())) { toast('주변에 동료가 없습니다'); return; }", "      if (!(kind === 'mutate' ? useMutate() : useBomb())) { toast('주변에 동료가 없습니다'); return; } if (kind === 'bomb') chShake('n');   /* c822: 자폭 스위치 */")
rep("    camera.position.z += camOff.y;\n", "    camera.position.z += camOff.y;\n    if (chShA > 0.004) { const now = performance.now(), d = Math.min(0.05, Math.max(0, (now - (chShT || now)) / 1000)); chShT = now; chShA *= Math.exp(-d * 9); camera.position.x += (Math.random() * 2 - 1) * chShA; camera.position.z += (Math.random() * 2 - 1) * chShA * 0.7; } else { chShA = 0; chShT = 0; }   /* c822 */\n")
rep("    stepFx(dt); stepChips(dt);", "    stepFx(dt); stepChips(dt); if (CHAPTER) chEmitTick(dt);   /* c822 */")
rep("    for (const f of fx) scene.remove(f.s);\n    fx.length = 0;", "    for (const f of fx) scene.remove(f.s);\n    fx.length = 0; if (CHAPTER) chEmit.length = 0;   /* c822 */")
PROPS = r'''    server: { r: 0.45, w: 0.9, h: 1.8, hits: 4, f: 1, bits: 'steel', px: [116, 230], draw: (g, w, h) => { chBx(g, 8, 8, w - 16, h - 16, '#262a31'); for (let i = 0; i < 6; i++) { const y = 20 + i * 33; chFl(g, 16, y, w - 32, 24, '#3a404a'); chFl(g, 22, y + 8, 6, 6, i % 2 ? '#4cff7a' : '#ffb020'); chFl(g, 32, y + 8, 6, 6, '#4cc3ff'); chFl(g, 48, y + 10, w - 70, 3, '#1b1e23'); } } },   /* c822: 서버 랙 (전자기기) */
    monitor: { r: 0.4, w: 0.85, h: 1.5, hits: 2, f: 1 / 2, bits: 'steel', px: [108, 192], draw: (g, w, h) => { chFl(g, 50, 96, 8, 70, '#4a4f5c'); chBx(g, 22, 164, 64, 14, '#3a3f47'); chBx(g, 8, 12, w - 16, 86, '#1b1e23'); chFl(g, 16, 20, w - 32, 70, '#0f2a1c'); g.strokeStyle = '#4cff7a'; g.lineWidth = 4; g.beginPath(); g.moveTo(18, 56); g.lineTo(38, 56); g.lineTo(46, 34); g.lineTo(54, 74); g.lineTo(62, 56); g.lineTo(90, 56); g.stroke(); } },   /* c822: 모니터 (전자기기) */
'''
rep("  };\n  // ── c85: 길거리 사물", PROPS + "  };\n  // ── c85: 길거리 사물")
rep("case 'army': wall('prop', 'locker', 4, 0.02);", "case 'army': wall('prop', 'server', 2);   /* c822 */ wall('prop', 'locker', 4, 0.02);")
L = line("      case 'hospital': {"); i = L.index("wall('slab', 'counter', 1, 0.8);"); rep(L, L[:i] + "wall('prop', 'monitor', N(2, 3));   /* c822 */ " + L[i:])
rep("case 'police': deskSet('pc');", "case 'police': wall('prop', 'server', 1);   /* c822 */ deskSet('pc');")
rep("const PR = ['wcab', 'tubes', 'biodrum', 'chair', 'scope', 'jarEye', 'iv', 'jarBrain'];", "const PR = ['wcab', 'tubes', 'biodrum', 'chair', 'scope', 'jarEye', 'iv', 'jarBrain', 'monitor', 'server'];   /* c822: 튜토리얼 전자기기 */")
pathlib.Path('c822_patch.py').write_text('C822_R = ' + repr(R) + '\n')
print(len(R))
