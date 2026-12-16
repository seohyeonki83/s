import pathlib
s = pathlib.Path('c1384.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
import json
B3 = json.dumps(json.load(open('map_b3.json')), separators=(',', ':'), ensure_ascii=False)
# ── c1385: 타입 B 1단계 — 맵 · 진입 · 핵 · 제한 시간 ──
rep(r"""  let CH_STG = +window.__stg || 2,""",
    r"""  let CH_TB = !!window.__tb; const CH_TB_LIM = { e: 190, n: 280, h: 380 }, CH_TB_SUB = 0.7, CH_TB_CORES = { e: 1, n: 2, h: 3 };   /* c1385: 타입 B — 제한 시간 = A형 보스 시간 + 30초 · 서브 미션 70% · 핵 수 */
  let CH_STG = +window.__stg || 2,""")
rep(r"""    if (nm.startsWith('rd-run:')) {""",
    r"""    if (nm.startsWith('rd-tb:') && CH_DIF_NM[nm.slice(6)]) { CH_TB = true; CH_STG = 1; CH_DIF = nm.slice(6); res('m'); return; }   /* c1385: 타입 B '다시 하기' */
    if (nm.startsWith('rd-run:')) {""")
rep(r"""const CH_TYPEB = CH_RUN && CH_STG === CH_B_STG;""", r"""const CH_TYPEB = CH_RUN && CH_TB && !CH_LIM;   /* c1385 */""")
rep(r"""CH_TYPEB ? chWorldGenB(CH_BSRC, CH_SEED)""", r"""CH_TYPEB ? chWorldGenB3(CH_B3SRC, CH_SEED)   /* c1385 */""")
rep(r"""  function chWorldGenB(M, seed0) {""",
    r"""  const CH_B3SRC = """ + B3 + r""";   /* c1385: 타입 B 단락 원본 (map_b3.py · 가로 30.6) */
  function chWorldGenB3(M, seed0) {             // c1385: 타입 B — 남쪽 큰 단락(2)에서 시작해 북쪽으로. 쉬움 = 큰 단락 · 보통 = 작은 단락 + 건널목 + 큰 단락 · 어려움 = 작은 + 건널목 + 작은 + 건널목 + 큰. 맨 북쪽 단락 끝에 보스 공간(0.5)이 바로 붙는다
    let st = seed0 >>> 0; const rnd = () => { st = (st + 0x6D2B79F5) >>> 0; let t = st; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
    const ri = (n) => Math.floor(rnd() * n), GAP = M.gap;
    const SRC = M.zones.map(([x0, z0, x1, z1], zi) => ({ zi, x0, z0, w: x1 - x0, h: z1 - z0, big: z1 - z0 > 60 }));
    const mk = (si) => { const S = SRC[si], k = ri(2) * 2, f = ri(2); return { si, k, f, W: S.w, H: S.h, g: 0 }; };
    const big = mk(ri(2)), sm = ri(2) ? [2, 3] : [3, 2], nS = CH_DIF === 'e' ? 0 : CH_DIF === 'n' ? 1 : 2, smalls = sm.slice(0, nS).map(mk);
    const W = big.W, N = { custom: true, si: -1, W, H: 20.4, g: 0 }, list = [N].concat(smalls, [big]);
    let z = 0; list.forEach((Z, i) => { Z.x0 = 0; Z.x1 = W; Z.z0 = z + (i >= 2 ? GAP : 0); Z.z1 = Z.z0 + Z.H; z = Z.z1; }); big.g = 4;
    const cx = W / 2, cz = z / 2; for (const Z of list) { Z.x0 -= cx; Z.x1 -= cx; Z.z0 -= cz; Z.z1 -= cz; }
    const cross = []; for (let i = 1; i + 1 < list.length; i++) cross.push({ pi: i, qi: i + 1, x: 0, u: 0, g: GAP, wk: 1.5 });   // 건널목 = 단락 한가운데 · 폭 1.5배 · 길이는 A형과 같다
    const lmPick = [], used = new Set(list.map((Z) => Z.si));
    if (M.slots) {
      const T = Object.keys(M.slots[0].v); for (let i = T.length - 1; i > 0; i--) { const j = ri(i + 1); [T[i], T[j]] = [T[j], T[i]]; }
      const b2 = M.b.slice(), p2 = M.props.slice(); let k = 0;
      for (const S of M.slots) { if (!used.has(S.zone)) continue; const t = T[k++ % T.length], V = S.v[t], base = b2.length; lmPick.push(t);
        for (const q of V.b) b2.push(q.parent !== undefined ? Object.assign({}, q, { parent: base + q.parent }) : q);
        for (const p of V.p) p2.push(p); }
      M = Object.assign({}, M, { b: b2, props: p2 });
    }
    const out = chWorldBuild(M, SRC, list, cross, seed0, rnd);
    if (cross.length) out.passW = M.passW * 1.5; out.startZ = [list.length - 1]; out.lm = lmPick;
    out.typeB = { nz: 0 };
    return out;
  }
  function chWorldGenB(M, seed0) {""")
rep(r"""const CH_BAR_ROW0 = CH_MAIN ||""", r"""const CH_BAR_ROW0 = CH_TYPEB ? 3.9 /* c1385: 타입 B — 남→북 5분의 4 지점 */ : CH_MAIN ||""")
rep(r"""if (CH_TYPEB) chTypeBSetup();""", r"""if (CH_TYPEB) chTbSetup();   /* c1385 */""")
rep(r"""  let chB = null;
""",
    r"""  let chB = null;
  const CH_TB_COREK = 12;   /* c1385: 핵 체력 = 저격수의 12배 */
  function chTbCore(c) {                        // c1385: 핵 — 안 움직이는 기계 · 저격수와 같은 공격 (공격력 · 간격 · 넉백) · 사거리 1.8배
    c.core = true; c.robot = c.turret = true; chRobotAny = true; c.noLure = true; c.fixed = true; c.met = true; c.sleep = false; c.evadeR = 0; c.tick = 0;
    c.sight = SIGHT * 1.1 * 1.8; c.sense = c.sight;
    c.hp = c.maxHp = c.maxHp * CH_TB_COREK;
    c.r = BODY * 1.9; c.halfH = RADIUS * 1.9; c.mesh.scale.setScalar(1.9); c.mesh.geometry = chSqGeo; c.mesh.material.color.setHex(0x2b1140); c.baseCol = 0x2b1140;
    if (c.snRim) { c.mesh.remove(c.snRim); c.snRim = null; }
    const eye = new THREE.Mesh(chSqGeo, new THREE.MeshBasicMaterial({ color: 0xff3df0, transparent: true, depthTest: false, depthWrite: false })); eye.scale.setScalar(0.42); eye.rotation.z = Math.PI / 4; eye.position.z = 0.003; eye.renderOrder = c.mesh.renderOrder + 0.01; c.mesh.add(eye); c.coreEye = eye;
  }
  function chTbBar(X) {                         // c1385: 타입 B 건널목 — 북쪽 끝(5분의 4 지점)에 바리케이드 4 + 경찰차 1~2 · 그 뒤(북쪽)에 고정 수비대: 경찰 4 · 진압 로봇 2 · 군사 로봇 2 · 터렛 2 (양쪽 벽) · 저격수 1. 경보가 올라도 안 는다
    X.side = 0;
    const kinds = [true, true, true, true].concat(Array(1 + Math.floor(Math.random() * 2)).fill(false)); for (let i = kinds.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [kinds[i], kinds[j]] = [kinds[j], kinds[i]]; }
    chBarRow0(X, 0, kinds);
    const nm = chNoMix; chNoMix = true;
    const seat = (c, sn) => {
      for (let t = 0; t < 30; t++) { const l = sn ? rand(-1.8, 1.8) : rand(-(CH_BAR_HALF - 1.2), CH_BAR_HALF - 1.2), [x, z] = chBarXZ(X, -(CH_BAR_ROW0 + (sn ? rand(3.2, 3.8) : rand(1.3, 2.6))), l);
        if (t < 29 && X.units.some((o) => o !== c && o.hold && Math.hypot(o.hold.x - x, o.hold.z - z) < 0.95)) continue; c.hold = { x, z }; break; }
      c.post = c.area = { x0: c.hold.x - 0.7, z0: c.hold.z - 0.7, x1: c.hold.x + 0.7, z1: c.hold.z + 0.7 }; c.recall = false; c.outT = 0; c.master = null; c.foot.x = c.hold.x; c.foot.z = c.hold.z; c.vel.set(0, 0); c.goal = null; };
    for (const [type, n] of [['police', 4], ['sg', 2], ['robot', 2], ['sniper', 1]]) for (let i = 0; i < n; i++) { const c = addCitizen(X.cx, X.cz, square(X.cx, X.cz), type === 'sg' ? 'police' : type); if (type === 'sg') chMakeSg(c); c.gar = X; X.units.push(c); seat(c, type === 'sniper'); }
    X.tur = []; for (const sgn of [-1, 1]) { const [x, z] = chBarXZ(X, -(CH_BAR_ROW0 + 1.5), sgn * (CH_BAR_HALF - 0.75)), t = addCitizen(x, z, square(x, z), 'soldier'); chMakeTurret(t); t.met = true; t.sleep = false; X.tur.push(t); }
    chNoMix = nm;
  }
  function chTbSetup() {                        // c1385: 타입 B — 보스 공간의 핵 · 건널목 수비
    const T = CH_MAP.typeB, R = CH_MAP.zones[T.nz], base = { x0: R[0], z0: R[1], x1: R[2], z1: R[3] }, inN = (x, z) => x >= R[0] && x <= R[2] && z >= R[1] && z <= R[3];
    { const cut = bodies.filter((b) => b.kind === 'citizen' && inN(b.foot.x, b.foot.z)); for (const b of cut) { for (const o of [b.mesh, b.hpBar, b.icon, b.gauge, b.mark, b.tracer, b.tracer2]) if (o && o.parent) o.parent.remove(o); b.kind = 'gone'; } bodies.splice(0, bodies.length, ...bodies.filter((b) => b.kind !== 'gone')); }
    const n = CH_TB_CORES[CH_DIF], cx = (R[0] + R[2]) / 2, cz = R[1] + 5.5, cores = [], nm = chNoMix; chNoMix = true;
    for (let i = 0; i < n; i++) { const x = cx + (i - (n - 1) / 2) * 5, c = addCitizen(x, cz, square(x, cz), 'sniper'); chTbCore(c); cores.push(c); }
    chNoMix = nm;
    if (chBar) for (const X of chBar.X) chTbBar(X);
    updateCarObs();
    chB = { base, inside: cores, cores, cz, entered: false, inN, T: 0, lim: CH_TB_LIM[CH_DIF] };
  }
  const chTbAlive = (c) => c.kind === 'citizen' && chExists(c);
  const chTbLeft = () => chB ? Math.max(0, chB.lim - chB.T) : CH_TB_LIM[CH_DIF];   // 제한 시간 — 남은 초
  function chTbTick(dt) {
    if (!chB) return;
    if (!chB.entered && chB.inN(me.foot.x, me.foot.z)) chB.entered = true;
    if (!chSf.won && chB.cores.every((c) => !chTbAlive(c))) chSf.won = true;   // 핵을 다 부수면 클리어
    if (chSf.on && !chSf.won && !chRunOver) { chB.T += dt; if (chB.T >= chB.lim) { chB.T = chB.lim; chMisHud(); chRunResult(false); } }   // 제한 시간 — 경계부터 흐른다 (A형 보스 시계와 같은 시작) · 0이면 실패
  }
""")
rep(r"""if (CH_TYPEB) { chTypeBTick(dt); chSfHud(); return; }""",
    r"""if (CH_TYPEB) { if (!chSf.on) { if (stars >= 2) chSf.on = true; else if (stars >= 1 && (chSf.susT += dt) >= CH_SF_FORCE) chSf.on = true; } chTbTick(dt); chSfHud(); return; }   /* c1385: 타입 B — 특공대 · 보스 출동 없음. 시계는 A형과 같은 때 시작 */""")
rep(r"""function chBarTick(dt) {
    if (!chBar || !isZombie(me)) return;""",
    r"""function chBarTick(dt) {
    if (!chBar || !isZombie(me)) return;
    if (CH_TYPEB) return;   /* c1385: 타입 B 건널목은 처음 그대로 */""")
rep(r"""if (chSf.on && !chSf.boss && !chSf.hide) {""", r"""if (chSf.on && !chSf.boss && !chSf.hide && !CH_TYPEB /* c1385 */) {""")
rep(r"""    else if (CH_RUN && win) {
      const key = CH_STG + CH_DIF;""",
    r"""    else if (CH_TYPEB && win) { R.push(['★', CH_DIF_NM[CH_DIF] + ' 클리어 (테스트 맵 · 클리어 보상 없음)', 0, false]); if (chMisLeft(0) > 0) chMis[0].done = true; R.push([`<span style="display:inline-flex">${CH_DIA(chMis[0].done, 18)}</span>`, '서브 미션 ' + (chMis[0].done ? '달성' : '실패'), 0, false]); (CH_SV.tbc = CH_SV.tbc || {})[CH_DIF] = 1; }   /* c1385: 타입 B 테스트 맵 */
    else if (CH_RUN && win) {
      const key = CH_STG + CH_DIF;""")
rep(r"""function chMisKind(i) { return chMisK(CH_STG, CH_DIF); }""", r"""function chMisKind(i) { return CH_TYPEB ? 'time' : chMisK(CH_STG, CH_DIF); }   /* c1385 */""")
rep(r"""const lim = CH_TYPEB ? CH_MIS_B[CH_DIF][i] * 60 : CH_MIS[0][1] * 60;
    return Math.max(0, lim - chRunT);""",
    r"""if (CH_TYPEB) return Math.max(0, CH_TB_LIM[CH_DIF] * CH_TB_SUB - (chB ? chB.T : 0));   /* c1385: 제한 시간의 70% */
    const lim = CH_MIS[0][1] * 60;
    return Math.max(0, lim - chRunT);""")
rep(r"""const chMisTxt = (d, i, n = CH_STG) => { const k = chMisK(n, d); return""",
    r"""const chMisTxt = (d, i, n = CH_STG) => { if (CH_TB) return Math.round(CH_TB_LIM[d] * CH_TB_SUB) + '초 안에 클리어';   /* c1385 */ const k = chMisK(n, d); return""")
rep(r"""p = CH_RUN && !!S[CH_STG + CH_DIF + '0']""", r"""p = CH_RUN && !CH_TB && !!S[CH_STG + CH_DIF + '0']""")
rep(r"""if (CH_TYPEB) { if (!chB) return '메인 기지 점령하기'; if (!chB.entered) return '메인 기지 점령하기';""",
    r"""if (CH_TYPEB) return chB ? `핵 파괴 · 남은 ${chB.cores.filter(chTbAlive).length}` : '핵 파괴하기';   /* c1385 */
    if (CH_TYPEB) { if (!chB) return '메인 기지 점령하기'; if (!chB.entered) return '메인 기지 점령하기';""")
rep(r"""CH_TYPEB ? '메인 기지 점령' : CH_RUN ?""", r"""CH_TYPEB ? '핵 ' + CH_TB_CORES[CH_DIF] + '개 파괴' : CH_RUN ?""")
rep(r"""(CH_TUT ? 'rd-run:t' : 'rd-run:' + CH_STG + ':' + CH_DIF)""", r"""(CH_TUT ? 'rd-run:t' : CH_TYPEB ? 'rd-tb:' + CH_DIF : 'rd-run:' + CH_STG + ':' + CH_DIF)""")
rep(r"""const on = CH_RUN && !CH_TYPEB && chSf.bossOut && !chSf.won && !chRunOver && !chBossAlive();""",
    r"""const on = CH_TYPEB ? !!chB && !chSf.won && !chRunOver /* c1385: 타입 B — 늘 북쪽(보스)을 가리킨다 */ : CH_RUN && chSf.bossOut && !chSf.won && !chRunOver && !chBossAlive();""")
rep(r"""if (chMopFar({ x, z })) continue;""", r"""if (!CH_TYPEB && chMopFar({ x, z })) continue;""")
rep(r"""if (CH_TYPEB) { if (chB) P.push([(chB.base.x0 + chB.base.x1) / 2, (chB.base.z0 + chB.base.z1) / 2]); return P; }""",
    r"""if (CH_TYPEB) { if (chB) { if (mmBig || chB.inN(me.foot.x, me.foot.z)) { for (const c of chB.cores) if (chTbAlive(c)) P.push([c.foot.x, c.foot.z]); } else P.push([me.foot.x, chB.cz]); } return P; }   /* c1385: 보스 공간 밖 = 정북쪽 · 안(큰 지도 포함) = 핵 하나하나 */""")
rep(r"""if (!CH_RUN || CH_LIM /* c1320 */ || chRunOver || chSf.won) return 0;""", r"""if (!CH_RUN || CH_TYPEB /* c1385: 테스트 맵 — 에너지 안 씀 */ || CH_LIM /* c1320 */ || chRunOver || chSf.won) return 0;""")
rep(r"""(CH_STG === CH_B_STG ? '메인 기지 점령' : chBossI(CH_STG, CH_DIF)[0] + ' 물리치기')""", r"""(CH_TB ? '핵 ' + CH_TB_CORES[CH_DIF] + '개 파괴' : chBossI(CH_STG, CH_DIF)[0] + ' 물리치기')""")
rep(r"""((B) => '<img class="bi" src="' + (B[2] === 'bbot' ? CH_BBOT_IMG : CH_BOSS_IMG[B[2]] || CH_BOSS_IMG.tank) + '" alt="">')(chBossI(CH_STG, CH_DIF))""",
    r"""(CH_TB ? '<div class="m">제한 시간 ' + CH_TB_LIM[CH_DIF] + '초 (경계부터)</div>' : ((B) => '<img class="bi" src="' + (B[2] === 'bbot' ? CH_BBOT_IMG : CH_BOSS_IMG[B[2]] || CH_BOSS_IMG.tank) + '" alt="">')(chBossI(CH_STG, CH_DIF)))""")
rep(r"""(CH_STORY[k] && !CH_LIM ? '<div class="st">' + CH_STORY[k] + '</div>' : '')""",
    r"""(CH_TB ? '<div class="st">모든 병력은 북쪽의 핵에서 나온다. 길목을 뚫고 북쪽 끝까지 올라가, 시간이 다 되기 전에 핵을 부숴라.</div>' : CH_STORY[k] && !CH_LIM ? '<div class="st">' + CH_STORY[k] + '</div>' : '')""")
# 왼쪽 위 — 제한 시간 줄
rep(r"""chMisEl.innerHTML = '<div class="rs"><div class="r"></div></div>';""",
    r"""chMisEl.innerHTML = '<div class="rs"><div class="r"></div>' + (CH_TYPEB ? '<div class="r tl" style="order:-1"></div>' : '') + '</div>';   /* c1385: 타입 B — 위에 제한 시간 줄 */""")
rep(r"""    for (let i = 0; i < 1; i++) { const r = chMisEl.lastChild.children[i], on""",
    r"""    if (CH_TYPEB) { const r = chMisEl.lastChild.children[1], v = chTbLeft(), c = Math.floor(v * 100 + 1e-6), t = String(Math.floor(c / 6000)).padStart(2, '0') + ':' + String(Math.floor(c / 100) % 60).padStart(2, '0') + ':' + String(c % 100).padStart(2, '0'), run = chSf.on ? '1' : '0';
      if (r.dataset.k !== t) { r.dataset.k = t; r.innerHTML = '<span class="mi me">💀</span><span>' + t + '</span>'; r.classList.toggle('bad', v <= 30); }
      if (r.dataset.run !== run) { r.dataset.run = run; if (run === '1') { r.classList.remove('pop'); void r.offsetWidth; r.classList.add('pop'); } } }
    for (let i = 0; i < 1; i++) { const r = chMisEl.lastChild.children[i], on""")
# 지도 화면 — 둘째 줄 (타입 B 테스트)
rep(r"""h += `</div></div><div class="pn"></div><div class="gof"></div></div>""",
    r"""h += `<div class="nd tbn" data-tb="1" style="left:${NODES[1][0]}%;top:20px;flex-direction:row;align-items:center;gap:5px;padding:3px 6px;background:rgba(0,0,0,0.62);border-radius:16px;border:1px solid rgba(255,255,255,0.25)"><div style="font:900 12px system-ui,sans-serif;white-space:nowrap;color:#ffd34d">타입 B</div>${['e', 'n', 'h'].map((q) => `<i class="tbd" data-tbd="${q}" style="width:28px;height:28px;border-radius:50%;box-sizing:border-box;border:2px solid ${(CH_SV.tbc || {})[q] ? '#ffd34d' : '#9aa3b0'};background:${(CH_SV.tbc || {})[q] ? '#6b5200' : 'rgba(0,0,0,0.6)'};display:flex;align-items:center;justify-content:center;font:900 12px system-ui,sans-serif;font-style:normal;color:#fff;cursor:pointer">${{ e: '쉬', n: '보', h: '어' }[q]}</i>`).join('')}</div>`;   /* c1385: 둘째 줄 — 타입 B (테스트 · 에너지 안 씀) */
      h += `</div></div><div class="pn"></div><div class="gof"></div></div>""")
rep(r"""      if (nd.dataset.tn) { pick(0); return; }""",
    r"""      if (nd.dataset.tb) { const cb = e.target.closest('.tbd'); if (!cb) return; CH_UPK.hp = 1 + CH_UP_K * chUpLv('hp'); CH_UPK.ahp = 1 + CH_UP_K * chUpLv('ahp'); CH_UPK.atk = 1 + CH_UP_K * chUpLv('atk'); CH_TB = true; ov.remove(); go(1, cb.dataset.tbd); return; }   /* c1385 */
      if (nd.dataset.tn) { pick(0); return; }""")
rep(r"""${CH_TUT ? '튜토리얼 · 생체 연구소' : '스테이지 ' + CH_STG + ' · ' + CH_STG_INFO[CH_STG].nm + ' · ' + CH_DIF_NM[CH_DIF]}""",
    r"""${CH_TUT ? '튜토리얼 · 생체 연구소' : CH_TYPEB ? '타입 B (테스트) · ' + CH_DIF_NM[CH_DIF] : '스테이지 ' + CH_STG + ' · ' + CH_STG_INFO[CH_STG].nm + ' · ' + CH_DIF_NM[CH_DIF]}""")
rep("지도로</button>${CH_TUT ? `<button data-a=\"again\"", "지도로</button>${CH_TUT || CH_TYPEB /* c1385: 테스트 맵은 에너지 안 씀 */ ? `<button data-a=\"again\"")
import pathlib; pathlib.Path('c1385_patch.py').write_text('C1385_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
