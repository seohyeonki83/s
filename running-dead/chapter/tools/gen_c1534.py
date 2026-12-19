import pathlib
s = pathlib.Path('c1533.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# ── 1. 타입 C — 보통 · 어려움도 지금은 쉬움 수치 그대로 (난이도별 밸런스는 나중에)
rep("(CH_DIF === 'h' ? 0.08 : CH_DIF === 'n' ? 0.04 : 0) + 0.04", "(CH_TYPEC ? 0 /* c1534: 타입 C는 아직 쉬움 수치만 */ : CH_DIF === 'h' ? 0.08 : CH_DIF === 'n' ? 0.04 : 0) + 0.04")
# ── 2. 공장에 붙은 기관포 셋 (앞 2 + 지붕 1) 공격력 2배
rep("c.turret ? 1.1 * 0.5608785607732548 * 30 / 50", "c.turret ? (c.tcTur || c.tcRoof ? 2 /* c1534: 공장 기관포 공격력 2배 */ : 1) * 1.1 * 0.5608785607732548 * 30 / 50", 2)

# ── 3. 공장 기관포 (앞 2문) — 납작하게 공장 그림에 붙인다 · 체력 = 터렛의 3배 · '터렛' 소개 없음
rep('chMakeTurret(t); for (const L of t.mesh.children.slice()) if (L.geometry === chTurLeg) t.mesh.remove(L); t.mesh.geometry = chSqGeo; if (t.turDome) t.turDome.scale.setScalar(0.8); t.mesh.material.color.setHex(0x4a4f57); t.baseCol = 0x4a4f57; add(F(0.86, 1.3, 0x1a1d21, -0.4375), H + 0.2, lz); add(F(0.72, 1.16, 0x5d4a36, -0.437), H + 0.2, lz); for (const q of [-0.46, 0.46]) add(F(0.72, 0.1, 0xb8893a, -0.4365), H + 0.2, lz + q); /* c1531: 몸체에 붙은 포좌 (녹슨 철판 + 황동 띠) 위에 기관포 */ ', 'chMakeTurret(t); t.hp = t.maxHp = t.maxHp * 3; /* c1534: 공장 기관포 — 터렛과 따로 · 체력 = 터렛의 3배 */ t.mesh.geometry = chREmpty; t.mesh.traverse((m) => { if (m !== t.mesh && m.isMesh) m.visible = false; }); /* 세운 몸 그림 없이 — 공장 지붕 그림처럼 바닥에 납작하게 */ { const G2 = new THREE.Group(), gun = new THREE.Group(); add(G2, lx - 0.1, lz); add(F(0.98, 1.2, 0x1a1d21, -0.4375), 0, 0, G2); const pl = add(F(0.84, 1.06, 0x5d4a36, -0.437), 0, 0, G2); for (const q of [-0.43, 0.43]) add(F(0.84, 0.09, 0xb8893a, -0.4365), 0, q, G2); add(D(0, 0.36, 18, 0x23272c, -0.436), 0.1, 0, G2); add(gun, 0.1, 0, G2); add(D(0, 0.27, 18, 0x4a4f57, -0.4355), 0, 0, gun); for (const q of [-0.09, 0, 0.09]) add(F(0.62, 0.055, 0x0d0f12, -0.435), 0.42, q, gun); add(F(0.1, 0.3, 0x0d0f12, -0.4345), 0.7, 0, gun); add(D(0, 0.12, 12, 0x6b7380, -0.434), 0, 0, gun); t.tcG = { gun, pl, G2 }; } ')
rep("for (const t of M.tur) if (t.kind === 'citizen' && t.hp > 0) { const [tx, tz] = chTcW(M, t.tcLx, t.tcLz); t.foot.x = tx; t.foot.z = tz; t.pin = [tx, tz]; }", "for (const t of M.tur) { const G3 = t.tcG, ok = t.kind === 'citizen' && t.hp > 0 && bodies.includes(t); if (G3 && !ok && !G3.off) { G3.off = true; G3.gun.visible = false; G3.pl.material.color.setHex(0x1c1a18); } if (!ok) continue; const [tx, tz] = chTcW(M, t.tcLx, t.tcLz); t.foot.x = tx; t.foot.z = tz; t.pin = [tx, tz]; if (G3) { const q = t.burstN > 0 && t.burstZ ? t.burstZ : t.foe; if (q && q.foot) G3.gun.rotation.y = -Math.atan2(q.foot.z - tz, q.foot.x - tx) - M.g.rotation.y; } }   /* c1534: 납작한 공장 기관포 — 노리는 쪽으로 돈다 · 부서지면 포좌만 그을려 남는다 */")
rep("if (b.kind !== 'citizen' || b.bBoss || b.dead || b.tcFac || ", "if (b.kind !== 'citizen' || b.bBoss || b.dead || b.tcFac || b.tcTur /* c1534: 공장 기관포는 터렛 소개 안 띄움 */ || ")
# ── 4. 방패 군인 — 정면 피해 1/3 없앰
rep('if (CHAPTER && v && v.tcSh && v.tcUp && a && a.foot && v.hp > 0 && (a.foot.x - v.foot.x) * Math.cos(v.shA) + (a.foot.z - v.foot.z) * Math.sin(v.shA) > 0) dmg /= 3;', '/* c1534: 방패 군인 정면 피해 1/3 없앰 */')

pathlib.Path('c1534_patch.py').write_text('C1534_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
