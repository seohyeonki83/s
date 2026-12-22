import pathlib
s = pathlib.Path('c1660.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:110])
    R.append((old, new) if n == 1 else (old, new, n))
L = s.split('\n')
def ln(start):
    m = [x for x in L if x.startswith(start)]; assert len(m) == 1, (len(m), start); return m[0]
# ── c1661: 타입 E — 둘째 차례 불도저 2 + 박격포 2 · 보스 장갑차 3 + 박격포 2 + 건잭 2 · 저마다 랜덤 방향 ──
rep("dozN: 2, bossN: 4,", "wav: [{ d: 2 }, { d: 2, h: 2 }], boss: { t: 3, h: 2, j: 2 } /* c1661: 차례마다 오는 것 (d 불도저 · h 박격포 · j 건잭 · t 장갑차) */,")
i0 = s.index("  const CH_TE_BOSS = ["); i1 = s.index("\n", i0)
rep(s[i0:i1], "  const CH_TE_NM = { d: '불도저', h: '박격포', j: '건잭', t: '장갑차' }, chTeTxt = (o) => Object.keys(o).map((k) => CH_TE_NM[k] + ' ' + o[k] + '대').join(' · '), chTeWav = (n) => CH_TEC.wav[Math.min(CH_TEC.wav.length, n) - 1];   /* c1661 */\n  const CH_TE_BOSS = [chTeTxt(CH_TEC.boss), chTeTxt(CH_TEC.boss), 'tank'];")
# 묶음 — 타입 C는 chC 그대로 · 타입 E는 이 유닛들만 담는 작은 묶음
rep("  let chC = null;", "  let chC = null;\n  let chU = null;   /* c1661: 건잭 · 박격포가 쓰는 묶음 (박격포 · 포탄 · 고리 · 드롭) — 타입 C = chC · 타입 E = 이 유닛만 */")
i0 = s.index("bq: chTcShuf(['b', 'j', 'h'])"); i1 = s.index("};", i0) + 2
rep(s[i0:i1], s[i0:i1] + " chU = chC;")
rep("c.tcJack = true; if (chC) chC.dr.push(", "c.tcJack = true; if (chU) chU.dr.push(")
rep("  function chTcJackSplash(a, v, dmg) {\n    if (chC) {", "  function chTcJackSplash(a, v, dmg) {\n    if (chU) {")
rep("ring.position.set(hx, 0.07, hz); ring.scale.setScalar(0.2); scene.add(ring); chC.fx.push(", "ring.position.set(hx, 0.07, hz); ring.scale.setScalar(0.2); scene.add(ring); chU.fx.push(")
rep("    chC.hw.push(c); chC.dr.push({ c, w: true })", "    chU.hw.push(c); chU.dr.push({ c, w: true })")
rep("scene.add(ring); chC.fx.push({ m: ring, t: 0, r: 1.1 });", "scene.add(ring); chU.fx.push({ m: ring, t: 0, r: 1.1 });")
rep("if (!chC) return; for (const c of chC.hw) {", "if (!chU) return; for (const c of chU.hw) {")
rep("    chC.sh2.push({ c, x, z, r,", "    chU.sh2.push({ c, x, z, r,")
rep("ring.position.set(x, 0.06, z); ring.scale.setScalar(0.2); scene.add(ring); chC.fx.push({ m: ring, t: 0, r });", "ring.position.set(x, 0.06, z); ring.scale.setScalar(0.2); scene.add(ring); chU.fx.push({ m: ring, t: 0, r });")
# 매 틱 — 드롭 · 포탄 · 고리 · 자국을 함수로
a = s.index("    { const al = (c) => c.kind === 'citizen' && c.hp > 0 && !isZombie(c) && bodies.includes(c);   /* c1519: 중간 보스 드롭"); b = s.index("    for (let i = C.sh.length - 1; i >= 0; i--) { const c = C.sh[i], m = c.tcShM;")
blk = s[a:b]; assert blk.count('\n') == 5, blk.count('\n')
rep(blk, "    chTcUTick(C, dt);\n")
nb = blk.replace("if (d.w === true) chTcDrop2(", "if (CH_TYPEE) chTeKill(d.c.foot.x, d.c.foot.z, d.c); /* c1661 */ else if (d.w === true) chTcDrop2("); assert nb != blk
rep("  function chTcTick(dt) {\n", "  function chTcUTick(C, dt) {   /* c1661: 건잭 · 박격포 — 드롭 · 포탄 · 고리 · 땅 자국 (타입 C · E 같이) */\n" + nb + "  }\n  function chTcTick(dt) {\n")
rep("    if (CH_RUN) chRunTick(dt);\n", "    if (CH_RUN) chRunTick(dt);\n    if (CH_TYPEE && chU) chTcUTick(chU, dt);   /* c1661 */\n")
rep("chTcHowPin() /* c1531: 박힌 박격포 로봇 */; }", "chTcHowPin() /* c1531: 박힌 박격포 로봇 */; } if (CH_TYPEE) chTcHowPin();   /* c1661 */")
# 출동
a = s.index("  function chTeSegs(n) {"); b = s.index("  function chQueueTeam(i) {")
rep("  let chTeW = 0, chTeRe = false;", "  let chTeRe = false;")
rep(s[a:b], """  function chTeQ(o, base) { let i = 0; for (const k in o) for (let n = 0; n < o[k]; n++) teamWait.push(Object.assign({ teK: k, t: i++ * 1.5, seg: teamSeg(), hold: true }, base)); }   /* c1661: 내가 있는 단락 가장자리에서 저마다 랜덤 자리 */
  function chTeDozQ() {    // c1642: 특공대 차례 — 불도저 (행동 = 타입 A 보스 불도저) · c1661: 둘째 차례부터 박격포도
    teamsSpawned++; chBanner.push('tedz' + chSf.n); chTeQ(chTeWav(chSf.n), {});
  }
  function chTeBossQ() {   // c1642: 보스 차례 · c1661: 장갑차 + 박격포 + 건잭
    teamsSpawned++; chBanner.push('boss'); chTeQ(CH_TEC.boss, { boss: true });
  }
  function chTeSpawn(w) {   /* c1661 */
    if (w.boss) chSf.bossOut = true;
    if (w.teK === 'd' || w.teK === 't') { chBossSpawn(w.seg, w.teK === 't' ? 'tank' : undefined); return; }
    chU ??= { hw: [], sh2: [], fx: [], dr: [], fz: [] };
    const p = teamSpot(w.seg), c = w.teK === 'h' ? chTcHow(p.x, p.z) : chTcJack(p.x, p.z); c.mopHunt = true; c.teU = true;
  }
  const chTeUs = () => CH_TYPEE && chU ? bodies.filter((b) => b.teU && b.kind === 'citizen' && b.hp > 0) : [];   /* c1661: 살아 있는 건잭 · 박격포 */
  function chTeKill(x, z, self) {   /* c1661: 하나 잡을 때마다 — 맨 마지막에 잡은 하나는 타입 A 보스처럼 강화제만 · 나머지(중간 보스)는 무기나 장비 랜덤 1 ~ 2개 */
    chSf.chk = 1; if (chSf.bossOut && !teamWait.some((w) => w.boss && w.teK) && chTanks.every((t) => t.wreck || t === self) && !chTeUs().some((u) => u !== self)) { chBossEnh(x, z); return; }
    const n = 1 + (Math.random() < CH_TEC.drop2 ? 1 : 0); for (let i = 0; i < n; i++) chTcDrop(x + (n > 1 ? i * 1.6 - 0.8 : 0), z, false);
  }
""")
i0 = s.index("if (w.teDz) { chBossSpawn(w.seg); cars[cars.length - 1].teW = w.teDz; }"); 
rep("if (w.teDz) { chBossSpawn(w.seg); cars[cars.length - 1].teW = w.teDz; }", "if (w.teK) chTeSpawn(w);")
rep("    if (car.gbike) return;   /* c1562: 건바이크 — 증원 없음 */", "    if (CH_TYPEE) { chTeKill(car.x, car.z, car); return; }   /* c1661 */\n    if (car.gbike) return;   /* c1562: 건바이크 — 증원 없음 */")
rep("!(CH_TYPEE && c.teW) /* c1642: 타입 E 불도저(중간 보스)는 강화제 없음 */", "!CH_TYPEE /* c1661: 타입 E는 chTeKill에서 */")
rep("(CH_TYPEE && car.teW ? chTanks.every((t) => t.teW !== car.teW || t.wreck || t === car) /* c1642: 타입 E — 같은 차례의 불도저를 다 잡으면 */ : chTanks.every((t) => t.wreck || t === car))", "chTanks.every((t) => t.wreck || t === car)")
# 살아 있는지 · 남은 적 · 미니맵 · 알림
rep("    return chTanks.some((t) => !t.wreck);\n  }\n  const chMisQ", "    return chTanks.some((t) => !t.wreck) || chTeUs().length > 0 /* c1661 */;\n  }\n  const chMisQ")
rep("+ chTanks.filter((t) => !t.wreck && !fr(t)).length +", "+ chTanks.filter((t) => !t.wreck && !fr(t)).length + chTeUs().length /* c1661 */ +")
rep("for (const t of chTanks) if (!t.wreck) P.push([t.x, t.z]);   /* c1642: 타입 E — 보스 전에 온 불도저 */", "for (const t of chTanks) if (!t.wreck) P.push([t.x, t.z]); for (const b of chTeUs()) P.push([b.foot.x, b.foot.z]);   /* c1642: 타입 E — 보스 전에 온 불도저 · c1661: 박격포 */")
rep("      for (const t of chTanks) if (!t.wreck) P.push([t.x, t.z]);\n", "      for (const t of chTanks) if (!t.wreck) P.push([t.x, t.z]); for (const b of chTeUs()) P.push([b.foot.x, b.foot.z]);   /* c1661 */\n")
rep("tez = bk === 'tedz' /* c1642 */", "tez = typeof bk === 'string' && bk.startsWith('tedz') ? +bk.slice(4) : 0 /* c1642 · c1661: 몇째 차례 */")
rep("'불도저 ' + CH_TEC.dozN + '대가 이쪽으로 온다'", "chTeTxt(chTeWav(tez)) + '가 이쪽으로 온다'")
# 시간 · 인구
rep("/* c1661: 차례마다 오는 것 (d 불도저 · h 박격포 · j 건잭 · t 장갑차) */," if False else "crowd: 1.3 ", "drop2: 0.5 /* c1661: 중간 보스가 2개 떨굴 확률 (아니면 1개) */, late: { first: 20, boss: 30 } /* c1661: 첫 불도저 · 보스를 타입 A 시간보다 늦추는 초 */, crowd: 1.3 * 1.25 /* c1661: 25% 더 */ ")
rep("  const chSfAt = (n) => ", "  const chSfAt = (n) => chSfAt0(n) + (CH_TYPEE ? (n === 1 ? CH_TEC.late.first : n === chBossN() ? CH_TEC.late.boss : 0) : 0);   /* c1661 */\n  const chSfAt0 = (n) => ")
rep('cars: 3 /* c1644', 'cars: 3 * 1.5 /* c1661: 50% 더 · c1644')
import re
print([x[:100] for x in L if 'chTeW' in x and 'let' in x])
pathlib.Path('c1661_patch.py').write_text('C1661_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
