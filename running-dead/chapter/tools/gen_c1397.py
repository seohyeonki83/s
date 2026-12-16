import pathlib
s = pathlib.Path('c1396.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("const CH_TB_LIM = { e: 190, n: 280, h: 380 }", "const CH_TB_LIM = { e: 220, n: 310, h: 410 } /* c1397: 30초씩 더 */")
rep("const CH_TB_SQ_T = 25, CH_TB_SQ_P = 90, CH_TB_SQ_0 = 5;", "const CH_TB_SQ_T = 40, CH_TB_SQ_P = 120, CH_TB_SQ_0 = 5;   /* c1397: 40초 · 120점 */")
# 진압대 — 방패 로봇이 앞장서고 나머지는 밧줄 피봇 둘레
rep("""      c.met = true; c.sleep = false; c.mopHunt = true; c.noMaster = true; c.master = null; c.tbSq = chB.sqN; c.tbT = t; });
  }""", """      c.met = true; c.sleep = false; c.noMaster = true; c.master = null; c.tbSq = chB.sqN; c.tbT = t; c.slotA = Math.random() * Math.PI * 2; c.slotK = rand(0.2, 0.75); Ld.tbF.push(c); c.tbLd = Ld; });   /* c1397: 방패 로봇 피봇을 따른다 (죽으면 자유 — 나를 쫓는다) */
  }
  const CH_TB_LD_RG = 2, CH_TB_LD_ROPE = 4, CH_TB_LD_SPD = 2.7 * 0.93, CH_TB_LD_FAR = 1.5;   // c1397: 진압대 방패 로봇 — 사거리 = 내 공격 거리 2배 · 밧줄 = 4배 · 속도 = 군인 · 내 시야 밖이면 내 속도 1.5배
  const CH_TB_SQ_DOM = DOMAIN / 2, CH_TB_SQ_DOMF = DOMAIN_FIGHT / 2;   //  피봇 둘레 지배 거리 = 내 지배 거리 절반 · 공격 지배 = 내 공격 지배 절반
  const chTbFar = (b) => !!(me && Math.hypot(b.foot.x - me.foot.x, b.foot.z - me.foot.z) > (me.sense || SIGHT));
  function chTbSqLeader(bx, bz) {
    const dx = me.foot.x - bx, dz = me.foot.z - bz, l = Math.hypot(dx, dz) || 1; let x = bx + dx / l * 1.8, z = bz + dz / l * 1.8; if (!freeSpot(x, z, null) || spaceOf(x, z)) { x = bx; z = bz; }
    const nm = chNoMix; chNoMix = true; const c = chTbShield(x, z, null); chNoMix = nm;
    c.tbLdr = true; c.tbF = []; c.shA = Math.atan2(dz, dx); c.tbPv = { x: bx, z: bz }; c.tbSq = chB.sqN; chTbShPlace(c); return c;
  }
  function chTbLdMove(c, dt) {                  // 나만 바라보고 다가온다 — 사거리에 들면 선다 (뒤로는 안 간다) · 다른 건 노리지 않는다
    const R = chReach(me), dx = me.foot.x - c.foot.x, dz = me.foot.z - c.foot.z, d = Math.hypot(dx, dz) || 1;
    if (isZombie(me)) { let da = Math.atan2(dz, dx) - c.shA; da = Math.atan2(Math.sin(da), Math.cos(da)); c.shA += Math.max(-3.5 * dt, Math.min(3.5 * dt, da)); }
    if (!isZombie(me) || d <= R * CH_TB_LD_RG) steer(c.vel, wantV.set(0, 0), ACCEL * dt);
    else {
      let F = 0; for (const z of zombies) { if ((z.foot.x - c.foot.x) * dx + (z.foot.z - c.foot.z) * dz <= 0) continue; for (const p of c.shParts) if (p.kind === 'citizen' && Math.hypot(z.foot.x - p.foot.x, z.foot.z - p.foot.z) < p.r + (z.r || BODY) + 0.12) { F += z.force || 1; break; } }   // 방패를 미는 좀비들
      toward(c, me.foot.x, me.foot.z, (chTbFar(c) ? me.speed * CH_TB_LD_FAR : CH_TB_LD_SPD) * (c.force / (c.force + F)));
      steer(c.vel, wantV, ACCEL * dt);
    }
    const P = c.tbPv, L = R * CH_TB_LD_ROPE, px = P.x - c.foot.x, pz = P.z - c.foot.z, pl = Math.hypot(px, pz);   // 밧줄 — 늘어나면 곧장 당겨 온다
    if (pl > L) { P.x = c.foot.x + px / pl * L; P.z = c.foot.z + pz / pl * L; }
  }
  function chTbSqLeash(c, dt) {                 // 진압대 — 피봇 둘레 지배 거리 (싸울 때는 공격 지배 거리) · 방패 로봇이 죽으면 자유
    const L = c.tbLd; if (!L || L.kind !== 'citizen' || !(L.hp > 0)) { c.tbLd = null; c.mopHunt = true; c.recall = false; return; }
    const P = L.tbPv, d = Math.hypot(c.foot.x - P.x, c.foot.z - P.z);
    if (c.recall) { if (d <= CH_TB_SQ_DOM) c.recall = false; return; }
    if (d <= (c.state === 'fight' ? CH_TB_SQ_DOMF : CH_TB_SQ_DOM) || c.state === 'normal') { c.outT = 0; return; }
    if (!c.outT) c.outLimit = rand(0, 1); c.outT = (c.outT || 0) + dt; if (c.outT < c.outLimit) return;
    c.outT = 0; c.recall = true; c.foe = null; c.inRange = false; enterNormal(c);
  }
  function chTbSqFollow(c) {                    // 피봇 둘레 자기 자리로 · 내 시야 밖이면 내 속도 1.5배
    const P = c.tbLd.tbPv, r = CH_TB_SQ_DOM * c.slotK; let tx = P.x + Math.cos(c.slotA) * r, tz = P.z + Math.sin(c.slotA) * r;
    if (!freeSpot(tx, tz, null)) { tx = P.x; tz = P.z; }
    if (Math.hypot(tx - c.foot.x, tz - c.foot.z) > 0.5) toward(c, tx, tz, chTbFar(c) ? me.speed * CH_TB_LD_FAR : copSpeed(c)); else wantV.set(0, 0);
  }""")
rep("    const T = CH_LIM_HUM.filter((k) => k !== 'orange' && k !== 'red' /* c1396 */).concat(CH_LIM_MAC.filter((k) => k !== 'drone')), G = chLimMakeG(T, null, CH_TB_SQ_P), [bx, bz] = chTbSquadAt(); chB.sqN++;",
    "    const T = CH_LIM_HUM.filter((k) => k !== 'orange' && k !== 'red' /* c1396 */).concat(CH_LIM_MAC.filter((k) => k !== 'drone')), G = chLimMakeG(T, null, CH_TB_SQ_P), [bx, bz] = chTbSquadAt(); chB.sqN++; const Ld = chTbSqLeader(bx, bz);   /* c1397: 방패 로봇 1 (0점) */")
rep("  function chTbShMove(c, dt) {                  // 자기 핵과 가장 큰 좀비 무리 사이에 선다 — 등은 핵, 앞은 무리 · 속도 = 내 이동 속도의 1/5\n",
    "  function chTbShMove(c, dt) {                  // 자기 핵과 가장 큰 좀비 무리 사이에 선다 — 등은 핵, 앞은 무리 · 속도 = 내 이동 속도의 1/5\n    if (c.tbLdr) { chTbLdMove(c, dt); return; }   /* c1397: 진압대 방패 로봇 */\n")
rep("    if (!c.mad) { const pool = CH_ITEMS.filter((q) => !chFull(q));", "    if (!c.mad && !c.tbLdr /* c1397: 진압대 방패 로봇은 안 떨군다 */) { const pool = CH_ITEMS.filter((q) => !chFull(q));")
rep("    if (CHAPTER && c.shR) { chTbShMove(c, dt * chSlowK(c)); return; }   /* c1387: 방패 로봇 — 공격 없음 */",
    "    if (CHAPTER && c.shR) { chTbShMove(c, dt * chSlowK(c)); return; }   /* c1387: 방패 로봇 — 공격 없음 */\n    if (CHAPTER && c.tbLd) chTbSqLeash(c, dt);   /* c1397: 진압대 — 피봇 지배 거리 */")
rep("    if (CHAPTER && c.mopHunt && isZombie(me) && c.state !== 'super' && !(c.limW",
    "    if (CHAPTER && c.tbLd && c.state === 'normal') chTbSqFollow(c);   /* c1397 */\n    else if (CHAPTER && c.mopHunt && isZombie(me) && c.state !== 'super' && !(c.limW")
# 맵 가로 3분의 1 줄임 (map_b4.py · 20.4칸)
import json as _j, re as _re
_m = _re.search(r"  const CH_B3SRC = (\{.*?\});   /\* c1385", s); assert _m
B4 = _j.dumps(_j.load(open('map_b4.json')), separators=(',', ':'), ensure_ascii=False)
rep(_m.group(0), "  const CH_B3SRC = " + B4 + ";   /* c1397: 가로 20.4 (map_b4.py) · c1385")
# 방패 — 120도 · 더 평평하게 (큰 원의 호) · 몸에 바짝
rep("const CH_TB_SH_R = 1.58, CH_TB_SH_ARC = 0.92, CH_TB_SH_D = 3.4, CH_TB_SH_HPK = 0.7;",
    "const CH_TB_SH_R = 0.5 + (1.58 - 0.5) * 0.3, CH_TB_SH_RS = 3.2, CH_TB_SH_D = 3.4, CH_TB_SH_HPK = 0.7;   /* c1397: 방패 — 몸과의 틈 70% 줄임 (가운데 0.82칸 앞) · 반지름 3.2 큰 원의 호 (전: 몸 둘레 1.58 원) · 몸에서 보면 좌우 60도씩 = 120도 */\n  const CH_TB_SH_C = CH_TB_SH_R - CH_TB_SH_RS, CH_TB_SH_ARC = (() => { const b = CH_TB_SH_C * Math.cos(Math.PI / 3), t = b + Math.sqrt(b * b - (CH_TB_SH_C * CH_TB_SH_C - CH_TB_SH_RS * CH_TB_SH_RS)); return Math.asin(t * Math.sin(Math.PI / 3) / CH_TB_SH_RS); })();   // 큰 원 중심 (몸 뒤쪽) · 큰 원에서 본 반각\n  const chTbShPt = (c, f) => { const lx = CH_TB_SH_C + Math.cos(f) * CH_TB_SH_RS, lz = Math.sin(f) * CH_TB_SH_RS, ca = Math.cos(c.shA), sa = Math.sin(c.shA); return [c.foot.x + lx * ca - lz * sa, c.foot.z + lx * sa + lz * ca]; };   // 방패 위 한 점 (f = 큰 원 각)")
rep("""    const R = CH_TB_SH_R, A = CH_TB_SH_ARC, M = new THREE.Group();
    M.add(chTbFlat(new THREE.RingGeometry(R - 0.17, R + 0.17, 24, 1, -A, A * 2).rotateX(-Math.PI / 2), 0x0e151c, 3));
    M.add(chTbFlat(new THREE.RingGeometry(R - 0.11, R + 0.11, 24, 1, -A + 0.03, A * 2 - 0.06).rotateX(-Math.PI / 2), 0x86a9c6, 3.01));
    M.add(chTbFlat(new THREE.RingGeometry(R - 0.03, R + 0.03, 24, 1, -A + 0.03, A * 2 - 0.06).rotateX(-Math.PI / 2), 0xd8ecfb, 3.02));
    for (const a of [-0.62, 0, 0.62]) { const r = chTbFlat(new THREE.CircleGeometry(0.055, 8).rotateX(-Math.PI / 2), 0x24323f, 3.03); r.position.set(Math.cos(a) * R, 0, -Math.sin(a) * R); M.add(r); }""",
    """    const R = CH_TB_SH_RS, A = CH_TB_SH_ARC, M = new THREE.Group(), M2 = new THREE.Group(); M2.position.x = CH_TB_SH_C; M.add(M2);   /* c1397: 큰 원의 호 — 원 중심은 몸 뒤쪽 */
    M2.add(chTbFlat(new THREE.RingGeometry(R - 0.17, R + 0.17, 24, 1, -A - 0.01, A * 2 + 0.02).rotateX(-Math.PI / 2), 0x0e151c, 3));
    M2.add(chTbFlat(new THREE.RingGeometry(R - 0.11, R + 0.11, 24, 1, -A + 0.02, A * 2 - 0.04).rotateX(-Math.PI / 2), 0x86a9c6, 3.01));
    M2.add(chTbFlat(new THREE.RingGeometry(R - 0.03, R + 0.03, 24, 1, -A + 0.02, A * 2 - 0.04).rotateX(-Math.PI / 2), 0xd8ecfb, 3.02));
    for (const a of [-A * 0.72, 0, A * 0.72]) { const r = chTbFlat(new THREE.CircleGeometry(0.055, 8).rotateX(-Math.PI / 2), 0x24323f, 3.03); r.position.set(Math.cos(a) * R, 0, -Math.sin(a) * R); M2.add(r); }""")
rep("    c.shParts = [-0.62, 0, 0.62].map((off) => {", "    c.shParts = [-CH_TB_SH_ARC * 0.7, 0, CH_TB_SH_ARC * 0.7].map((off) => {   /* c1397: 큰 원의 호 위 세 점 */")
rep("for (const p of c.shParts) { if (p.kind !== 'citizen') continue; const a = c.shA + p.shOff; p.foot.x = p.px = c.foot.x + Math.cos(a) * CH_TB_SH_R; p.foot.z = p.pz = c.foot.z + Math.sin(a) * CH_TB_SH_R;",
    "for (const p of c.shParts) { if (p.kind !== 'citizen') continue; const q = chTbShPt(c, p.shOff); p.foot.x = p.px = q[0]; p.foot.z = p.pz = q[1];")
rep("    for (let n = chPopN(24, 4); n > 0; n--) { let r = Math.random() * ws,", "    for (let n = SP.length ? chPopN(24, 4) : 0 /* c1397: 자리가 없는 맵 (타입 B 좁은 맵) */; n > 0; n--) { let r = Math.random() * ws,")
import pathlib; pathlib.Path('c1397_patch.py').write_text('C1397_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
