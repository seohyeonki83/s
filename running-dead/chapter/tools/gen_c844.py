import pathlib, re
s = pathlib.Path('c843.mjs').read_text()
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

# ══ c844: 무기 능력치 효과 연결 ══
#   테이저: 판 안 감전 2초 + 감전 지속 0~3초 · 방전(감전된 적 → 주변 사람 초당 2 × 공격 성장, 거리 내 공격 거리의 70%~210%) · 오작동 2~20% (사각 로봇 · 드론, 터렛 · 보스 제외)
#           · 오작동 유지 30~120초 — 사각 로봇이 나를 따라 싸우다 끝나면 스스로 터짐 (동료 수에는 안 셈)
#   자폭: 산성 3초 + 0~6초 · 끈적임 10~90% · 새끼 번식(쓰러지면 5~50% 새끼 좀비) · 포식(무는 회복 +10~100%)
#   현금: 판 안 유혹 3초 → 6초 (+ 추가 유혹 0~6초) × 반응 비율 (사람 100 · 경찰 60 · 군인 50 · 저격수 30 · 기계 60 · 보스 50) · 기계 유혹 30~100% · 보스 유혹 30~100% · 집착(홀린 적 속도 · 미는 힘 1~3배)
#   변이 · 각성: 덩치 스플래시 · 히드라 사거리 · 덩치 힘 · 히드라 회피를 따로

# 현금
rep("const chLureT = () => chEuLin('cash_str', 3, 8) + 0.2 * Math.min(10, CHAPTER ? lv('cash') : 0);", "const chLureT = () => 3 + 0.3 * Math.min(10, CHAPTER ? lv('cash') : 0) + 0.6 * chEu('cash_str');   /* c844: 판 안 3초 → 6초 + 추가 유혹 0~6초 */")
L = line("  const chLureK = (c) => {"); rep(L, "  const chLureK = (c) => c.sniper ? 0.3 : c.robot ? 0.6 : c.military ? 0.5 : c.police ? 0.6 : 1;   /* c844: 반응 비율 — 사람 100 · 경찰 60 · 군인 50 · 저격수 30 · 기계 60 (보스 50은 따로) */")
rep("(c.robot ? (c.robotLure || 0) : 1) * (c.robot ? 1 : chLureT() * chLingK()) * (c.robot ? 1 : 1) * (c.robot ? 1 / 0.2 : 1) * chLureK(c)", "(c.robot ? (c.robotLure || 0) : chLureT() * chLingK()) * chLureK(c) /* c844 */")
rep("    const sp = PANIC_SPEED * (c.police ? POLICE_PACE : 1) * (c.guard ? GUARD_PACE : 1) * (c.soft ? CH_SOFT_MOVE : 1);   /* c84 */\n    steer(c.vel, toward(c, s.k.x, s.k.z, sp), ACCEL * dt);",
    "    const sp = PANIC_SPEED * (c.police ? POLICE_PACE : 1) * (c.guard ? GUARD_PACE : 1) * (c.soft ? CH_SOFT_MOVE : 1) * chCashF();   /* c844: 집착 */   /* c84 */\n    steer(c.vel, toward(c, s.k.x, s.k.z, sp), ACCEL * dt);")
rep("const yb = Math.min(1, give * a.force / b.force), ya = Math.min(1, give * b.force / a.force);", "const fa = a.force * (CHAPTER && a.state === 'lured' ? chCashF() : 1), fb = b.force * (CHAPTER && b.state === 'lured' ? chCashF() : 1), yb = Math.min(1, give * fa / fb), ya = Math.min(1, give * fb / fa);   /* c844: 홀린 적은 미는 힘도 세다 */")
rep("cn = CASH_N * (CHAPTER && chEu('cash_str') ? 2 : 1)", "cn = CASH_N /* c844: 추가 유혹은 시간만 */")
rep("if (CHAPTER && chEu('cash_mach')) chGoldMachines(fresh);", "if (CHAPTER && (chEu('cash_mach') || chEu('cash_boss'))) chGoldMachines(fresh);   /* c844 */")
rep("    const r = chEuNew('cash_mach', 2, 6) /* c713: 2초 ~ 6초 */; if (!r) return; const TM = r * chLingK();",
    "    const pm = chEu('cash_mach') ? (30 + 70 * (chEu('cash_mach') - 1) / 9) / 100 : 0, pb = chEu('cash_boss') ? (30 + 70 * (chEu('cash_boss') - 1) / 9) / 100 : 0, TM = chLureT() * chLingK();   /* c844: 기계 · 보스 유혹 확률 30~100% · 시간 = 사람 유혹 × 반응 비율 */")
rep("for (const d of chDrones) { if (d.dead) continue; const k = chNearFresh(fresh, d.x, d.z, SIGHT * cashK() + 4, null, true);   /* c498 */ if (!k) continue; d.lureT = TM;",
    "for (const d of chDrones) { if (d.dead || !pm || Math.random() >= pm) continue; const k = chNearFresh(fresh, d.x, d.z, SIGHT * cashK() + 4, null, true);   /* c498 */ if (!k) continue; d.lureT = TM * 0.6;")
rep("for (const c of bodies) { if (!c.robot || c.turret || c.state === 'held' || c.state === 'lured') continue;", "for (const c of bodies) { if (!pm || !c.robot || c.turret || c.state === 'held' || c.state === 'lured' || Math.random() >= pm) continue;")
rep("for (const tk of chTanks) if (!tk.wreck) { const k = chNearFresh(fresh, tk.x, tk.z, SIGHT * cashK() + 4, null);   /* c454 */ if (k) { tk.lureT = TM;",
    "if (pb) for (const tk of chTanks) if (!tk.wreck && Math.random() < pb) { const k = chNearFresh(fresh, tk.x, tk.z, SIGHT * cashK() + 4, null);   /* c454 */ if (k) { tk.lureT = TM * 0.5;")
rep("chEuLin('cash_str', 3, 8) + 0.2 * Math.min(10, n)", "3 + 0.3 * Math.min(10, n) + 0.6 * chEu('cash_str')", 3)
rep("  const chLureT = () =>", "  const chCashF = () => 1 + 0.2 * chEu('cash_spd');   /* c844: 집착 — 홀린 적 속도 · 미는 힘 1~3배 */\n  const chLureT = () =>")

# 테이저
rep("T = (CHAPTER ? chEuLin('taser_dur', 1, 6) : CH_WV('taserT', lv('taser')))", "T = (CHAPTER ? 2 + 0.3 * chEu('taser_dur') /* c844: 판 안 2초 + 0~3초 */ : CH_WV('taserT', lv('taser')))")
rep("    const r = chEuNew('taser_mal', 0.05, 0.25); if (!r || c.tank || c.boss || c.bBoss || c.mad || !(c.drone || c.robot)) return false;",
    "    const r = 0.02 * chEu('taser_mal'); if (!r || c.tank || c.boss || c.bBoss || c.mad || c.turret || c.gtCar || !(c.drone || c.robot)) return false;   /* c844: 2~20% · 터렛 제외 */\n    const fl = chEu('taser_fol'), FT = fl ? 30 + 90 * (fl - 1) / 9 : CH_MAD_T;   /* c844: 오작동 유지 30~120초 */")
rep("Object.assign(c, { mad: true, madIn: 2, madLeft: CH_MAD_T, stunT: 0, goo: 0,", "Object.assign(c, { mad: true, madIn: 2, madLeft: CH_MAD_T /* 드론은 그대로 */, stunT: 0, goo: 0,")
rep("Object.assign(c, { mad: true, madIn: 2, madLeft: CH_MAD_T, madCol: col,", "Object.assign(c, { mad: true, madIn: 2, madLeft: FT, madFol: !!fl, madCol: col,")
rep("    if ((z.madLeft -= dt) <= 0) { chMadEnd(z); return; }", "    if ((z.madLeft -= dt) <= 0) { if (z.madFol) chMadBoom(z); else chMadEnd(z); return; }   /* c844: 따라오던 기계는 스스로 터진다 */")
rep("    if (!z.fixed) { if ((z.madT -= dt) <= 0) {", "    if (!z.fixed && z.madFol && me && Math.hypot(me.foot.x - z.foot.x, me.foot.z - z.foot.z) > 3.2) { const dx = me.foot.x - z.foot.x, dz = me.foot.z - z.foot.z, d = Math.hypot(dx, dz) || 1, sp = SPEED * 1.7; steer(z.vel, wantV.set(dx / d * sp, dz / d * sp), ACCEL * 2 * dt); }   /* c844: 나를 따라온다 */\n    else if (!z.fixed) { if ((z.madT -= dt) <= 0) {")
rep("  function chMadEnd(z) {", "  function chMadBoom(z) {   /* c844: 오작동 유지가 끝난 기계 — 그 자리에서 터진다 */\n    const x = z.foot.x, zz = z.foot.z; if (z.madS) { scene.remove(z.madS); z.madS.material.dispose(); z.madS = null; }\n    for (const o of bodies) { if (o.target === z) { o.target = null; if (o.mode === 'pounce' || o.mode === 'bite') o.mode = 'free'; } if (o.foe === z) o.foe = null; if (o.engaging === z) o.engaging = null; }\n    chBTgone(z); boom(x, zz); dust(x, zz, 10, 1.4); debris(x, zz, 10, [0x2f5a1a, 0x2a2f35, 0x151515], 0.35, 6); chSparks(x, zz, 12, 0.7); chShake('s', x, zz);\n  }\n  function chMadEnd(z) {")
rep("    const allies = bodies.filter((b) => b.kind === 'ally');\n    const n = allyN = allies.length;", "    const allies = bodies.filter((b) => b.kind === 'ally' && !b.mad);   /* c844: 오작동 기계는 동료 수에 안 셈 */\n    const n = allyN = allies.length;")
TZ = r'''  const chTzBuf = [];
  function chTzAoeTick(dt) {   /* c844: 방전 — 테이저에 감전된 적이 1초마다 주변 사람에게 2 (공격 성장 적용) */
    const L = chEu('taser_aoe'); if (!L) return; const R = MELEE * 0.7 * (1 + 2 * (L - 1) / 9);
    for (const c of bodies) { if (c.kind !== 'citizen' || !c.tzAoe) continue; if (!(c.stunT > 0)) { c.tzAoe = false; continue; } if ((c.tzT = (c.tzT || 0) + dt) < 1) continue; c.tzT -= 1;
      for (const o of nearIn(cCells, c.foot.x, c.foot.z, R + 1, chTzBuf)) { if (o === c || o.kind !== 'citizen' || !(o.hp > 0) || o.robot || o.space !== c.space) continue; if (Math.hypot(o.foot.x - c.foot.x, o.foot.z - c.foot.z) > R + (o.r || BODY)) continue;
        o.hp = Math.max(0, o.hp - 2 * CH_UPK.atk); if (o.mesh.visible) { chDotPop(o.foot.x + 0.6, o.foot.z, 2); chSparks(o.foot.x, o.foot.z, 3, 0.6, 0.45); } if (o.hp <= 0 && !o.police && o.state !== 'held') enterPanic(o, null, true); } }
  }
'''
rep("  function gooTick(dt) {\n", TZ + "  function gooTick(dt) {\n    if (CHAPTER) chTzAoeTick(dt);   /* c844 */\n")
sub("for (const { c } of hit) { chTzK = c === tzHalf ? 0.5 : 1;", "c.stunT = chTaserT(c);   /* c431 */   /* c139 */ c.vel.set(0, 0);", "c.stunT = chTaserT(c);   /* c431 */   /* c139 */ c.tzAoe = true; /* c844: 방전 */ c.vel.set(0, 0);")

# 자폭
rep("const chGooT = () => (CHAPTER ? chEuLin('bomb_dur', 4, 7) :", "const chGooT = () => (CHAPTER ? 3 + 0.6 * chEu('bomb_dur') /* c844: 3초 + 0~6초 */ :")
rep("chEuNew('bomb_stk', 0.10, 0.80)", "chEuNew('bomb_stk', 0.10, 0.90) /* c844: 10~90% */")
rep("      if ((c.gooLeft -= dt) <= 0) {", "      if (CHAPTER && c.maxHp > 0 && c.hp <= 0 && !c.robot && !c.babyT && c.state !== 'held') { c.babyT = 1; if (Math.random() * 100 < 5 * chEu('bomb_baby')) chParasite(c); }   /* c844: 새끼 번식 5~50% */\n      if ((c.gooLeft -= dt) <= 0) {")
sub("/* c773: 한 번 다 물면 10% */", "/* c773: 한 번 다 물면 10% */", "/* c773: 한 번 다 물면 10% */ * (z.target && z.target.goo ? 1 + 0.1 * chEu('bomb_heal') : 1) /* c844: 포식 */")

# 변이 · 각성
rep("const r = chEuZ(z, '_mon'); return r ? { id: 'monster', r } : null; }", "const r = chEuZ(z, '_pow'); return r ? { id: 'monster', r } : null; }   /* c844: 덩치 힘 */")
rep("(7 + (CHAPTER && z ? 0.3 * chEuZ(z, '_mon') : 0)", "(7 + (CHAPTER && z ? 0.3 * chEuZ(z, '_pow') /* c844 */ : 0)")
rep("1 + 0.05 * chEuZ(z, '_mon') : 1; }", "1 + 0.05 * chEuZ(z, '_rng') /* c844 */ : 1; }")
rep("0.2 * chEuZ(z, '_mut') : 0; }", "0.2 * chEuZ(z, '_spl') /* c844 */ : 0; }")
rep("chEuNew((v === me ? 'awaken' : 'mutate') + '_mut', 0.05, 0.30)", "chEuNew((v === me ? 'awaken' : 'mutate') + '_eva', 0.05, 0.30) /* c844 */")

# 판 안 무기 설명 (강화제 효과 줄)
rep("if (k === 'bomb') t = `산성 지속 ${chEuF(chEuLin('bomb_dur', 4, 7))}초` + (chEu('bomb_stk') ? ` · 느려짐 ${chEuF(chEuNew('bomb_stk', 10, 80))}%` : '');",
    "if (k === 'bomb') t = `산성 ${chEuF(3 + 0.6 * chEu('bomb_dur'))}초` + (chEu('bomb_stk') ? ` · 느려짐 ${chEuF(chEuNew('bomb_stk', 10, 90))}%` : '') + (chEu('bomb_baby') ? ` · 새끼 ${5 * chEu('bomb_baby')}%` : '') + (chEu('bomb_heal') ? ` · 포식 +${10 * chEu('bomb_heal')}%` : '');   /* c844 */")
rep("else if (k === 'taser') t = `감전 시간 ${chEuF(chEuLin('taser_dur', 1, 6))}초` + (chEu('taser_mal') ? ` · 오작동 확률 ${chEuF(chEuNew('taser_mal', 5, 25))}%` : '');",
    "else if (k === 'taser') t = `감전 ${chEuF(2 + 0.3 * chEu('taser_dur'))}초` + (chEu('taser_aoe') ? ' · 방전' : '') + (chEu('taser_mal') ? ` · 오작동 ${2 * chEu('taser_mal')}%` : '') + (chEu('taser_fol') ? ` · ${Math.round(30 + 90 * (chEu('taser_fol') - 1) / 9)}초 따라옴` : '');   /* c844 */")
rep("else if (k === 'cash') t = `유혹 ${chEuF(chEuLin('cash_str', 3, 8))}초` + (chEu('cash_mach') ? ` · 기계 유혹 ${chEuF(chEuNew('cash_mach', 2, 6))}초` : '');",
    "else if (k === 'cash') t = `추가 유혹 ${chEuF(0.6 * chEu('cash_str'))}초` + (chEu('cash_mach') ? ' · 기계 유혹' : '') + (chEu('cash_spd') ? ` · 집착 ×${(1 + 0.2 * chEu('cash_spd')).toFixed(1)}` : '') + (chEu('cash_boss') ? ' · 보스 유혹' : '');   /* c844 */")
L = line("else if (k === 'mutate' || k === 'awaken') { const a = chEu(k + '_mon'), b = chEu(k + '_mut');")
i = L.index("else if (k === 'mutate' || k === 'awaken')")
rep(L, L[:i] + "else if (k === 'mutate' || k === 'awaken') { const S = chEu(k + '_spl'), Rg = chEu(k + '_rng'), P = chEu(k + '_pow'), E = chEu(k + '_eva'); t = [S ? `덩치 범위 ×${(0.2 * S).toFixed(1)}` : '', Rg ? `히드라 사거리 ×${(1 + 0.05 * Rg).toFixed(2)}` : '', P ? `덩치 힘 +${chEuF(0.3 * P)}` : '', E ? `히드라 회피 ${chEuF(chEuNew(k + '_eva', 5, 30))}%` : ''].filter(Boolean).join(' · '); }   /* c844 */")
pathlib.Path('c844_patch.py').write_text('C844_R = ' + repr(R) + '\n')
print(len(R))
