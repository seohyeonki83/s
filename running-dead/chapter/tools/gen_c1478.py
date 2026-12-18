import pathlib
s = pathlib.Path('c1477.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# --- 0. 판 안 캐릭터 상태 + 무기 강화 보너스 (판 안에서만 더해진다 · 아웃게임 비용 · 표시엔 안 섞인다)
rep("  const chEu = (id) => Math.max(0, Math.min(10, (CH_SV.eu || {})[id] || 0));",
    "  let chEuB = {}, chChr = new Set(), chGainQ = false;   /* c1478: 이번 판 캐릭터 직업 · 직업이 주는 무기 강화 보너스 (판 시작에 정하고 아웃게임에 오면 비운다) */\n"
    "  const chEu = (id) => Math.max(0, Math.min(10, ((CH_SV.eu || {})[id] || 0) + (chEuB[id] || 0)));")
rep("  function chOutgame(go, tut, anim) {",
    "  function chOutgame(go, tut, anim) {\n    chEuB = {}; chChr = new Set();   /* c1478 */")
rep("    me.attack = ATTACK;",
    "    me.attack = ATTACK; if (CHAPTER) chChrInit();   /* c1478 */")

# --- 1. 화학자: 내 보호가스 안이면 다른 무기 쿨타임 1.5배 빠르게 (각성 충전 포함)
rep("(it.acc || 0) + dt * m / (50", "(it.acc || 0) + dt * chChemK(it) * m / (50")
rep("if ((it.t += dt) >= itemReload(it.kind))", "if ((it.t += dt * chChemK(it)) >= itemReload(it.kind))")

# --- 2. 재벌: 현금을 뿌리면 10% 보석
rep("if (CHAPTER && fresh.length) chCashZone(fresh);",
    "if (CHAPTER && fresh.length) chCashZone(fresh); if (CHAPTER && fresh.length && chChr.has('tycoon') && !CH_LIM && Math.random() < 0.1) chGemDrop(me.foot.x, me.foot.z, me.space);   /* c1478: 재벌 */")
rep("map: chWhiteOf(chEnhTex(p.ek))", "map: chWhiteOf(p.gem ? chGemTex() : chEnhTex(p.ek))")
rep("else if (p.kind === 'enh') chEnhEat(p);", "else if (p.kind === 'enh') (p.gem ? chGemEat : chEnhEat)(p);")

# --- 3. 미친 과학자
rep("Math.random() < gE('parasite') / 100", "Math.random() < (gE('parasite') + (chChr.has('madsci') ? 20 : 0)) / 100")
rep("if (Math.random() >= gE('acid') / 100", "if (Math.random() >= (gE('acid') + (chChr.has('madsci') && z.mini ? 20 : 0)) / 100")

# --- 4. 괴짜 발명가: 판 안에서 무기를 얻으면 50% 0 · 30% 1 · 15% 2 · 5% 3단계
rep("items.push(it); addActiveBadge(kind); el = it.el;",
    "items.push(it); addActiveBadge(kind); el = it.el;\n"
    "      if (CHAPTER && chChr.has('inventor') && !chGainQ) { const r = Math.random(), n = r < 0.05 ? 3 : r < 0.2 ? 2 : r < 0.5 ? 1 : 0; if (n) { ilv[kind] = Math.min(chLvMax(kind), lv(kind) + n); toast(`괴짜 발명가! 강화 ${n}단계로 획득`); } }   /* c1478 */")
rep("const give = (k, n) => { if (!n || !ITEM[k]) return; if (!chHas(k)) chGain(k);",
    "const give = (k, n) => { if (!n || !ITEM[k]) return; if (!chHas(k)) { chGainQ = true; chGain(k); chGainQ = false; }   /* c1478: 한계 도전 세팅은 정한 단계 그대로 */")

# --- 5. 챔피언 (내 일반 공격 10% 2초 기절) · 육상선수 (적 근접 공격 10% 회피)
rep("(b.dmgK || 1)   /* c235 */); b.lungeVictim = null; }",
    "(b.dmgK || 1)   /* c235 */); if (CHAPTER && b === me && chChr.size) chChrMelee(b.lungeVictim); b.lungeVictim = null; }")
rep("if (before < LUNGE_IN && b.lungeT >= LUNGE_IN && b.lungeVictim) { landHit(b, b.lungeVictim,",
    "if (before < LUNGE_IN && b.lungeT >= LUNGE_IN && b.lungeVictim && CHAPTER && b.lungeVictim === me && b.kind === 'citizen' && !b.mad && !b.conf && chChr.has('shoes') && Math.random() < 0.1) { me.missAt = clock; chMissPop(me); b.lungeVictim = null; }   /* c1478: 육상선수 — 적이 직접 때리는 근접 공격만 */\n"
    "        if (before < LUNGE_IN && b.lungeT >= LUNGE_IN && b.lungeVictim) { landHit(b, b.lungeVictim,")
rep("if (live) { landHit(p.z, p.t, p.dmg);", "if (live) { landHit(p.z, p.t, p.dmg); if (CHAPTER && p.z === me && chChr.size) chChrMelee(p.t);   /* c1478: 히드라 침도 일반 공격 */")
rep("b.mesh.material.color.setHex(b.stunShown && Math.floor(clock * 14) % 2 ? 0xc8f0ff : base);",
    "b.mesh.material.color.setHex(b.stunShown && !b.cpStun /* c1478: 기절은 별만 */ && Math.floor(clock * 14) % 2 ? 0xc8f0ff : base);")
rep("    if (car.stunT > 0) {                       // c191",
    "    if (car.stunT > 0 && car.cpStun && car.tkPh === 'dash') car.stunT -= dt;   /* c1478: 돌진 중 기절 — 돌진은 마저 하고 (별이 돈다) 남은 기절만큼 뒤에 선다 */\n"
    "    else if (car.stunT > 0) {                       // c191")
rep("if (chB.act && !chSf.won && !chRunOver) { c.skT += dt;", "if (chB.act && !chSf.won && !chRunOver && !(c.stunT > 0 && c.cpStun) /* c1478: 기절한 핵은 스킬 쿨타임도 멈춘다 */) { c.skT += dt;")
rep("if (CHAPTER) chDizzySweep();", "if (CHAPTER) { chCpDraw(); chDizzySweep(); }")

# --- 6. 총잡이 레이저 그리기 · 매 걸음 능력 틱
rep("draw(dt); if (CHAPTER) chLzTick();", "draw(dt); if (CHAPTER) { chLzTick(); chGunDraw(); }")
rep("gooTick(dt); if (CHAPTER) { chAcidTick(dt); chSpikeTick(dt); }", "gooTick(dt); if (CHAPTER) { chAcidTick(dt); chSpikeTick(dt); chChrTick(dt); }")

# --- 7. 능력 함수들
FN = r"""  // ── c1478: 캐릭터 능력 (판 안) ──
  const CH_GUN_IV = 20, CH_GUN_AIM = 2;   // 총잡이 — 20초마다 · 2초 조준
  let chGunT = 0, chGunTg = null, chGunFl = 0, chHomT = 0, chRunGem = 0, chGemShow = 0, chGemEl = null, chGemTexC = null, chGunL = null;
  const chCpL = [];
  const chChemK = (it) => CHAPTER && it.kind !== 'gas' && chChr.has('chemist') && me && chInGas(me) ? 1.5 : 1;
  function chChrInit() {                        // 판 시작 — 지금 캐릭터의 직업들 (융합하면 전부)
    const c = chCharUse(); chChr = new Set(c && c.g ? c.g : []); chEuB = {};
    const B = { taser: chChr.has('gun') ? 1 : 0, cash: chChr.has('tycoon') ? 1 : 0, gas: chChr.has('chemist') ? 1 : 0, fury: chChr.has('fighter') ? 2 : 0 };
    for (const k of Object.keys(B)) if (B[k]) (CH_EU[k] || []).forEach((u, i) => { if (chEuOpen(k, i)) chEuB[u.id] = B[k]; });   // 고른(열린) 능력만
    if (chChr.has('wrestler')) (CH_EU.awaken || []).forEach((u, i) => { if (chEuOpen('awaken', i) && /_(spl|pow)$/.test(u.id)) chEuB[u.id] = 2; });   // 덩치일 때 쓰는 각성 능력 (스플래시 · 힘)
    if (chChr.has('shoes')) me.attack = ATTACK * 1.5;   // 육상선수 — 덮치는 거리
    chGunT = 0; chGunTg = null; chGunFl = 0; chHomT = 0; chRunGem = 0; chGemShow = 0; chCpL.length = 0; if (chGemEl) chGemEl.style.display = 'none';
  }
  function chChrTick(dt) {
    if (!chChr.size || !me || chRunOver || !(me.hp > 0)) { chGunTg = null; return; }
    if (chChr.has('homeless')) chHomTick(dt);
    if (chChr.has('gun')) chGunTick(dt);
  }
  // 노숙자 — 1초마다 내 공격거리 안 모두에게 부식 1 (공격력 성장 · 사람 · 기계 · 건물 · 사물)
  function chHomTick(dt) {
    if ((chHomT += dt) < CH_DOT_T) return; chHomT -= CH_DOT_T;
    const d = 1 * HPK * CH_UPK.atk, R = chReach(me), mx = me.foot.x, mz = me.foot.z;
    for (const c of bodies) {
      if (c.kind !== 'citizen' || c.hp <= 0 || c.dead || c.mad || isZombie(c) || c.space !== me.space) continue;
      const dx = c.foot.x - mx, dz = c.foot.z - mz; if (Math.abs(dx) > 6 || Math.abs(dz) > 6 || Math.hypot(dx, dz) - (c.r || BODY) > R) continue;
      c.hp = Math.max(0, c.hp - d);
      if (c.hp <= 0 && !c.police && !c.robot && c.state !== 'held') enterPanic(c, null, true);
      if (c.mesh.visible) chDotPop(c.foot.x + 0.6, c.foot.z, 1);
    }
    if (!me.space) for (const q of chDrones) { if (q.dead || q.mad || Math.hypot(q.x - mx, q.z - mz) - (q.r || 0.4) > R) continue; chDroneDmg(q, d); chDotPop(q.x + 0.6, q.z, 1); }
    const hitO = (o) => { o.hp = Math.max(0, o.hp - d);
      if (o.kind === 'obj') { if (o.type === 'wall') { chWallWarp(o); chWallFlash(o); } if (o.hp <= 0) breakObj(o); } else if (o.kind === 'safe' && o.hp <= 0) breakSafe(o);
      const p = o.foot || (o.car ? { x: o.car.x, z: o.car.z } : null); if (p) chDotPop(p.x + 0.6, p.z, 1); };
    for (const L of [objs, chWallObjs, chDecoObjs]) for (const o of L) { if (!o || o.dead || !(o.hp > 0)) continue; const p = o.type === 'wall' ? null : o.foot || (o.car ? { x: o.car.x, z: o.car.z } : o.L ? { x: o.L.cx, z: o.L.cz } : null); if (p && (Math.abs(p.x - mx) > 6 || Math.abs(p.z - mz) > 6)) continue; if (objGap(o, me) <= R) hitO(o); }
    for (const o of bodies) { if (o.kind !== 'safe' || o.dead || !(o.hp > 0) || o.space !== me.space || Math.abs(o.foot.x - mx) > 4 || Math.abs(o.foot.z - mz) > 4) continue; if (Math.hypot(o.foot.x - mx, o.foot.z - mz) - (o.r || BODY) <= R) hitO(o); }
  }
  // 총잡이 — 20초마다 한 발. 18초부터 조준 (레이저) — 한 번 정한 대상은 죽거나 · 사라지거나 · 시야 밖으로 나갈 때만 바뀐다. 20초에 대상이 없으면 그 발은 취소
  const chGunPos = (t) => t.foot && t.kind !== 'drone' ? t.foot : t;   // 탱크는 foot · 드론은 x, z
  function chGunOk(t) {
    if (!t) return false;
    if (t.kind === 'drone') { if (t.dead || t.mad || me.space) return false; const q = Math.hypot(t.x - me.foot.x, t.z - me.foot.z); return q <= me.sense && !fireBlocked(me.foot.x, me.foot.z, t.x, t.z); }
    if (t.kind !== 'citizen' && t.tank) { if (t.wreck || !t.obj || t.obj.dead) return false; const q = Math.max(0, Math.hypot(t.x - me.foot.x, t.z - me.foot.z) - CAR_L * CH_TK_KL / 2); return q <= me.sense && !fireBlocked(me.foot.x, me.foot.z, t.x, t.z); }
    if (t.kind !== 'citizen' || t.dead || !(t.hp > 0) || t.mad || isZombie(t) || t.tbFac || !bodies.includes(t)) return false;
    if (t.space !== me.space && !linked(me.space, t.space)) return false;
    return Math.hypot(t.foot.x - me.foot.x, t.foot.z - me.foot.z) <= me.sense && !fireBlocked(me.foot.x, me.foot.z, t.foot.x, t.foot.z);
  }
  function chGunPick() {                        // 테이저와 같은 우선순위 — 드론 > 보스 차량 > 보스 > 위험도, 같으면 가까운 순
    const cand = [];
    for (const c of bodies) { if (c.kind !== 'citizen' || c.shP || !chGunOk(c)) continue; cand.push({ c, k: c.marked || c.state === 'held' ? -1 : c.boss ? 99 : DANGER(c), d: Math.hypot(c.foot.x - me.foot.x, c.foot.z - me.foot.z) }); }
    for (const T of chTanks) if (chGunOk(T)) cand.push({ c: T, k: 98, d: Math.hypot(T.x - me.foot.x, T.z - me.foot.z) });
    for (const q of chDrones) if (chGunOk(q)) cand.push({ c: q, k: 999, d: Math.hypot(q.x - me.foot.x, q.z - me.foot.z) });
    cand.sort((a, b) => b.k - a.k || a.d - b.d); return cand.length ? cand[0].c : null;
  }
  function chGunTick(dt) {
    chGunT += dt; if (chGunFl > 0) chGunFl -= dt;
    if (chGunT < CH_GUN_IV - CH_GUN_AIM) { chGunTg = null; return; }
    if (chGunTg && !chGunOk(chGunTg)) chGunTg = null;
    if (!chGunTg) chGunTg = chGunPick();
    if (chGunT >= CH_GUN_IV) { if (chGunTg) chGunFire(chGunTg); chGunT = 0; chGunTg = null; }
  }
  function chGunFire(t) {
    const dmg = zDamage(me) * 3, P = chGunPos(t);
    me.splashing = true;   // 덩치 범위 공격 · 흡혈 · 치명타 없이 한 발만
    if (t.kind !== 'citizen' && t.tank) landHit(me, t.obj, dmg); else landHit(me, t, dmg);
    me.splashing = false;
    if (t.kind === 'citizen' && t.robot && t.hp <= 0) chRobotDie(t);
    chGunFl = 0.12; chGunShot = { x: P.x, z: P.z, y: t.kind === 'drone' ? (t.air ?? t.h ?? 1) + 0.35 : null, t };
    sniperFx(me, { foot: { x: P.x, z: P.z }, hp: t.kind === 'citizen' ? t.hp : 0, kind: 'x' });
    for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2; puff(P.x, 0.7, P.z, i % 2 ? 0xfff2a0 : 0xffffff, 0.25, 0.8, 0.3, Math.cos(a) * 2.2, 0.6, Math.sin(a) * 2.2, 0.85); }
  }
  let chGunShot = null;
  const chGunA = new THREE.Vector3(), chGunB = new THREE.Vector3();
  function chGunEnd(t, v) {                     // 대상 몸 가운데
    if (t.kind === 'drone') return v.set(t.x, (t.air ?? t.h ?? 1) + 0.35, t.z);
    if (t.kind !== 'citizen' && t.tank) return v.set(t.x, 0, t.z).addScaledVector(UP, 0.6);
    return chMid(t, v);
  }
  function chGunDraw() {
    if (!chGunL) { chGunL = { core: chLzMesh(1, 1001), glow: chLzMesh(0.35, 1000), dot: new THREE.Sprite(new THREE.SpriteMaterial({ map: diamondMat.map, transparent: true, blending: THREE.AdditiveBlending, depthTest: false, depthWrite: false })) }; chGunL.dot.renderOrder = 1002; chGunL.dot.scale.set(0.42, 0.42, 1); scene.add(chGunL.dot); }
    const L = chGunL, aim = chGunTg && chGunOk(chGunTg), fl = chGunFl > 0 && chGunShot && me;
    if (!(aim || fl) || !me || !me.mesh || !me.mesh.visible) { L.core.visible = L.glow.visible = L.dot.visible = false; return; }
    chMid(me, chGunA);
    if (aim) chGunEnd(chGunTg, chGunB); else if (chGunShot.t && (chGunShot.t.kind !== 'citizen' || bodies.includes(chGunShot.t))) chGunEnd(chGunShot.t, chGunB); else chGunB.set(chGunShot.x, 0, chGunShot.z).addScaledVector(UP, RADIUS);
    chLzF.set(0, 0, -1).applyQuaternion(camera.quaternion); chLzS.subVectors(chGunB, chGunA).cross(chLzF); if (chLzS.lengthSq() < 1e-8) { L.core.visible = L.glow.visible = L.dot.visible = false; return; } chLzS.normalize();
    const col = aim ? 0xff2a2a : 0xfff2a0, W = aim ? [0.05, 0.2] : [0.12, 0.4];
    L.core.material.color.setHex(col); L.glow.material.color.setHex(col); L.dot.material.color.setHex(col);
    L.dot.visible = !!aim; L.dot.position.copy(chGunB);
    for (const [m, w] of [[L.core, W[0]], [L.glow, W[1]]]) {
      const p = m.geometry.attributes.position, h = w / 2;
      p.setXYZ(0, chGunA.x + chLzS.x * h, chGunA.y + chLzS.y * h, chGunA.z + chLzS.z * h); p.setXYZ(1, chGunA.x - chLzS.x * h, chGunA.y - chLzS.y * h, chGunA.z - chLzS.z * h);
      p.setXYZ(2, chGunB.x + chLzS.x * h, chGunB.y + chLzS.y * h, chGunB.z + chLzS.z * h); p.setXYZ(3, chGunB.x - chLzS.x * h, chGunB.y - chLzS.y * h, chGunB.z - chLzS.z * h);
      p.needsUpdate = true; m.visible = true;
    }
  }
  // 챔피언 — 내 일반 공격 10%로 2초 기절 (보스 · 차량 · 드론 · 핵 모두 2초 · 공장 같은 건물은 안 걸린다)
  function chChrMelee(v) { if (v && chChr.has('champ') && Math.random() < 0.1) chCpStun(v); }
  function chCpStun(v) {
    if (!v || v.dead) return; let o = v, t = 'c';
    if (v.kind === 'citizen') { o = v.shP || v; if (o.kind !== 'citizen' || o.dead || o.tbFac || o.mad || isZombie(o)) return; o.stunT = Math.max(o.stunT || 0, 2); if (o.vel) o.vel.set(0, 0); o.lungeT = -1; o.lungeVictim = null; }
    else if (v.kind === 'drone') { if (v.mad) return; t = 'd'; v.stunT = Math.max(v.stunT || 0, 2); }
    else if (v.kind === 'obj' && v.car && v.car.tank) { o = v.car; if (o.wreck) return; t = 'k'; o.stunT = Math.max(o.stunT || 0, 2); }
    else return;
    o.cpStun = true; if (!chCpL.some((e) => e.o === o)) chCpL.push({ o, t });
  }
  function chCpDraw() {                         // 기절한 동안 머리 위에 별이 뱅뱅
    for (let i = chCpL.length - 1; i >= 0; i--) {
      const e = chCpL[i], o = e.o, gone = e.t === 'k' ? o.wreck : o.dead;
      if (gone || !(o.stunT > 0)) { o.cpStun = false; chCpL.splice(i, 1); continue; }
      if (e.t === 'c') { if (o.mesh && o.mesh.visible) chDizzy(o); continue; }
      const p = e.p || (e.p = { foot: new THREE.Vector3(), halfH: e.t === 'k' ? RADIUS * 1.6 : RADIUS * 0.8 });
      p.foot.set(o.x, e.t === 'd' ? (o.air ?? 0) + 0.35 : 0, o.z);
      if (e.t === 'k' ? !o.g || o.g.visible !== false : !o.s || o.s.visible !== false) chDizzy(p);
    }
  }
  // 재벌 — 보석 (팡 튀어나와 땅에 떨어지고 → 나한테 끌려와 먹히면 왼쪽 위 보석 숫자로 날아가 박힌다 · 바로 저장)
  const chGemTex = () => chGemTexC || (chGemTexC = chTexOf(96, 96, (g) => {
    const P = [[24, 12], [72, 12], [88, 36], [48, 86], [8, 36]], path = () => { g.beginPath(); P.forEach(([x, y], i) => i ? g.lineTo(x, y) : g.moveTo(x, y)); g.closePath(); };
    g.lineJoin = 'round'; path(); g.lineWidth = 9; g.strokeStyle = '#0b3550'; g.stroke(); g.fillStyle = '#4fd6ff'; g.fill();
    g.beginPath(); g.moveTo(36, 36); g.lineTo(60, 36); g.lineTo(48, 86); g.closePath(); g.fillStyle = '#b8f4ff'; g.fill();
    g.beginPath(); g.moveTo(24, 12); g.lineTo(36, 36); g.lineTo(60, 36); g.lineTo(72, 12); g.moveTo(8, 36); g.lineTo(88, 36); g.lineWidth = 3; g.strokeStyle = '#156d96'; g.stroke();
    g.beginPath(); g.moveTo(30, 18); g.lineTo(40, 18); g.lineWidth = 4; g.strokeStyle = '#ffffff'; g.stroke(); }));
  function chGemDrop(x, z, space) {
    const a = Math.random() * 6.283, r = rand(1.2, 2); let tx = x + Math.cos(a) * r, tz = z + Math.sin(a) * r;
    if (spaceOf(tx, tz) !== (space || null) || blocked(x, z, tx, tz)) { tx = x + Math.cos(a) * 0.25; tz = z + Math.sin(a) * 0.25; }
    const p = { kind: 'enh', ek: 'cash', gem: true, x: tx, z: tz, x0: x, z0: z, space, t: -0.05 };
    p.s = new THREE.Sprite(new THREE.SpriteMaterial({ map: chGemTex(), transparent: true, depthTest: false, depthWrite: false })); p.s.renderOrder = UI - 1; p.s.scale.set(1.11, 1.11, 1); p.s.position.set(x, 0.7, z); scene.add(p.s);
    pickups.push(p);
    for (let i = 0; i < 10; i++) { const b = i / 10 * Math.PI * 2; puff(x, 0.5, z, i % 2 ? 0x4fd6ff : 0xffffff, 0.4, 1.2, 0.5, Math.cos(b) * 2.5, 0.7, Math.sin(b) * 2.5, 0.85); }
  }
  function chGemHud() {
    if (!chGemEl) { chGemEl = document.createElement('div'); chGemEl.id = 'gemh'; chGemEl.style.cssText = 'position:absolute;z-index:4;pointer-events:none;display:flex;align-items:center;gap:3px;font:800 11px/1 system-ui,sans-serif;color:#c9f3ff;text-shadow:0 1px 3px rgba(0,0,0,0.85)'; stage.appendChild(chGemEl); }
    chGemEl.style.display = chRunGem ? 'flex' : 'none'; chGemEl.style.left = (chGeneEl.offsetLeft + chGeneEl.offsetWidth + 12) + 'px'; chGemEl.style.top = chGeneEl.offsetTop + 'px'; chGemEl.style.height = chGeneEl.offsetHeight + 'px';   // 유전자 숫자 바로 옆 (같은 줄)
    chGemEl.innerHTML = CH_GEM_I(13) + '<b style="font-weight:800">' + chGemShow + '</b>';
  }
  function chGemEat(p) {
    if (chRunOver) return;
    CH_SV.gem = (CH_SV.gem || 0) + 1; chRunGem++; chSave(); chGemHud();   // 저장은 바로
    const [sx, sy] = toStage(new THREE.Vector3(p.x, 0, p.z).addScaledVector(UP, 0.7)), sr = stage.getBoundingClientRect();
    const f = document.createElement('div'); f.innerHTML = CH_GEM_I(18); f.style.cssText = `position:absolute;left:${sx - 9}px;top:${sy - 9}px;z-index:30;pointer-events:none;filter:drop-shadow(0 0 6px #4fd6ff)`; stage.appendChild(f);
    const done = () => { f.remove(); chGemShow++; chGemHud(); if (chGemEl.animate) chGemEl.animate([{ transform: 'scale(1.8)' }, { transform: 'scale(1)' }], { duration: 300, easing: 'ease-out' });
      const b = chGemEl.getBoundingClientRect(), cx = b.left - sr.left + 8, cy = b.top - sr.top + b.height / 2; for (let i = 0; i < 10; i++) { const q = document.createElement('div'), a = i / 10 * 6.283, d = 14 + Math.random() * 12; q.style.cssText = `position:absolute;left:${cx - 3}px;top:${cy - 3}px;width:6px;height:6px;border-radius:50%;z-index:31;pointer-events:none;background:${i % 2 ? '#4fd6ff' : '#fff'};box-shadow:0 0 6px #4fd6ff`; stage.appendChild(q); if (!q.animate) { q.remove(); continue; } const an = q.animate([{ transform: 'translate(0,0) scale(1)', opacity: 1 }, { transform: `translate(${Math.cos(a) * d}px,${Math.sin(a) * d}px) scale(.3)`, opacity: 0 }], { duration: 420, easing: 'ease-out' }); an.onfinish = () => q.remove(); } };
    if (!f.animate) done(); else { const b = chGemEl.getBoundingClientRect(), dx = b.left - sr.left + 8 - sx, dy = b.top - sr.top + b.height / 2 - sy; const an = f.animate([{ transform: 'translate(0,0) scale(1)' }, { transform: `translate(${dx * 0.35}px,${dy * 0.35 - 40}px) scale(1.4)`, offset: 0.4 }, { transform: `translate(${dx}px,${dy}px) scale(.6)` }], { duration: 520, easing: 'cubic-bezier(.45,0,.55,1)', fill: 'forwards' }); an.onfinish = done; }
    for (let i = 0; i < 6; i++) { const a = i / 6 * Math.PI * 2; puff(p.x, 0.7, p.z, i % 2 ? 0x4fd6ff : 0xffffff, 0.3, 0.9, 0.4, Math.cos(a) * 1.4, 1.0, Math.sin(a) * 1.4, 0.8); }
  }
  function chSpikeTick(dt) {"""
rep("  function chSpikeTick(dt) {", FN)
pathlib.Path('c1478_patch.py').write_text('C1478_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
