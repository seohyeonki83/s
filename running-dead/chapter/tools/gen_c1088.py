import pathlib, re
s = pathlib.Path('c1087.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor))
    i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def subs(anchor, pairs):
    L = line(anchor); N = L
    for x, y in pairs:
        assert N.count(x) == 1, (anchor[:60], x[:80], N.count(x)); N = N.replace(x, y)
    rep(L, N)
def sub(anchor, x, y): subs(anchor, [(x, y)])
def after(anchor, new):
    L = line(anchor); rep(L + '\n', L + '\n' + new.strip('\n') + '\n')
def before(anchor, new):
    L = line(anchor); rep(L + '\n', new.strip('\n') + '\n' + L + '\n')

# ═══════════════════════════════════════════════════════════════════════════
# A. 현금 연출 — 1.5배 · 이펙트 층(몸 위) · 펄럭이며 떨어진다 · 비트코인은 동전처럼 튄다 · 살짝 더 넓게
# ═══════════════════════════════════════════════════════════════════════════
sub("  const STUN_T = 3, CASH_N = 3,", "CASH_R = [1, 2],", "CASH_R = [1, 2.5] /* c1088: 살짝 더 넓게 (1~2 → 1~2.5칸) */,")
sub("  const chBtcGeo = new THREE.CircleGeometry(0.5, 28)", "chBtcMat = new THREE.MeshBasicMaterial({ map: chBtcTex, transparent: true, depthWrite: false });",
    "chBtcMat = new THREE.MeshBasicMaterial({ map: chBtcTex, transparent: true, depthTest: false, depthWrite: false, side: THREE.DoubleSide /* c1088: 이펙트 층 · 뒤집히며 튄다 */ });")
after("  const cashBandMat = new THREE.MeshBasicMaterial({ color: 0x1b7a43, transparent: true, depthWrite: false });", r'''
  // c1088: 현금 연출 — 1.5배 · 이펙트 층(몸 위) · 뿌리면 내 손에서 펄럭이며 떨어진다 (둘레에 작은 지폐 3장이 같이 흩날린다) · 비트코인은 동전처럼 통통 튄다
  const CH_CASH_RO = 6, CH_CASH_K = 1.5;
  const chBillTex = (() => { const cv = document.createElement('canvas'); cv.width = 160; cv.height = 92; const g = cv.getContext('2d');
    const rr = (x, y, w, h, r) => { g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r); g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath(); };
    g.fillStyle = '#12572f'; rr(1, 1, 158, 90, 9); g.fill(); g.fillStyle = '#2ecc71'; rr(6, 6, 148, 80, 6); g.fill();
    g.strokeStyle = '#1b7a43'; g.lineWidth = 3; rr(13, 13, 134, 66, 4); g.stroke();
    g.fillStyle = '#1b7a43'; g.beginPath(); g.arc(80, 46, 25, 0, 6.283); g.fill();
    g.fillStyle = '#d9ffe6'; g.font = '900 40px system-ui, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('$', 80, 49);
    const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t; })();
  const chBillMat = new THREE.MeshBasicMaterial({ map: chBillTex, transparent: true, depthTest: false, depthWrite: false, side: THREE.DoubleSide });
  const CH_COIN_HOP = [[0, 0.44, 0, 0.7, 1.15, 2], [0.44, 0.72, 0.7, 0.9, 0.55, 1], [0.72, 0.9, 0.9, 1, 0.22, 0]];   // 동전이 튀는 구간 [언제부터, 언제까지, 자리(처음 → 끝), 높이, 도는 바퀴 수]
  function chCashFly(mesh, x1, z1, coin, delay, sc) {   // 내 손 → 떨어질 자리
    mesh.rotation.order = 'YXZ'; mesh.scale.setScalar(sc); mesh.visible = false;
    return { mesh, t: -delay, T: coin ? 1.05 : rand(0.85, 1.1), coin, x0: me.foot.x, z0: me.foot.z, x1, z1, yaw: mesh.rotation.y, ph: Math.random() * 6.283, side: Math.random() < 0.5 ? 1 : -1, hop: 0 };
  }
  function chCashPose(a, dt) {                 // 날아가는 한 장 (true = 다 떨어졌다)
    a.t += dt; if (a.t < 0) return false;
    const m = a.mesh, u = Math.min(1, a.t / a.T), dx = a.x1 - a.x0, dz = a.z1 - a.z0;
    if (u >= 1) { m.position.set(a.x1, 0.03, a.z1); m.rotation.set(0, a.yaw, 0); return true; }
    if (a.coin) {                              // 동전 — 세 번 튀고 눕는다 (튈 때마다 먼지)
      let p = 1, y = 0, rx = 0, n = 0;
      for (let i = 0; i < CH_COIN_HOP.length; i++) { const h = CH_COIN_HOP[i]; if (u >= h[1]) { n++; continue; } if (u < h[0]) continue; const w = (u - h[0]) / (h[1] - h[0]); p = h[2] + (h[3] - h[2]) * w; y = h[4] * 4 * w * (1 - w) + (i ? 0 : 1 - w); rx = h[5] * 6.283 * w; }
      if (n > a.hop) { const h = CH_COIN_HOP[n - 1]; a.hop = n; puff(a.x0 + dx * h[3], 0.1, a.z0 + dz * h[3], 0xd8cfb8, 0.3, 1.1 - 0.25 * n, 0.3, 0, 0.2, 0, 0.6); }
      m.position.set(a.x0 + dx * p, 0.03 + y, a.z0 + dz * p); m.rotation.set(rx, a.yaw, 0);
    } else {                                   // 지폐 — 휙 뿌려졌다가 좌우로 흔들리며 펄럭펄럭 내려앉는다
      const e = 1 - Math.pow(1 - u, 2.2), k = 1 - u * u, d = Math.hypot(dx, dz) || 1, sw = Math.sin(u * 9.4 + a.ph) * 0.22 * (1 - u) * a.side;
      m.position.set(a.x0 + dx * e - dz / d * sw, 0.03 + Math.pow(1 - u, 1.3) + 0.9 * Math.sin(Math.PI * u) * (1 - u), a.z0 + dz * e + dx / d * sw);
      m.rotation.set(Math.sin(a.t * 14 + a.ph) * 1.05 * k, a.yaw + a.side * 2.2 * (1 - e), Math.cos(a.t * 10 + a.ph * 1.7) * 0.6 * k);
    }
    return false;
  }
  function chCashThrow(k, i) {                 // 뿌린 돈다발 하나의 연출을 시작한다 (유혹은 뿌린 순간 바로 — 연출만 늦게 따라간다)
    const coin = k.mesh.geometry === chBtcGeo;
    k.mesh.traverse((m) => { m.renderOrder = CH_CASH_RO + (m.isSprite ? 0.2 : m === k.mesh ? 0 : 0.1); });
    k.an = chCashFly(k.mesh, k.x, k.z, coin, i * 0.06, CH_CASH_K); k.ex = []; k.visT = 0; k.lit = true;
    if (k.mesh.material === chBillMat) for (let j = 0; j < 3; j++) {   // 둘레에 작은 지폐 3장 (보이기만 한다)
      let x = k.x, z = k.z; for (let t = 0; t < 6; t++) { const a = Math.random() * 6.283, r = rand(0.4, 0.85), qx = k.x + Math.cos(a) * r, qz = k.z + Math.sin(a) * r; if (spaceOf(qx, qz) === k.space && freeSpot(qx, qz, k.space)) { x = qx; z = qz; break; } }
      const m = new THREE.Mesh(cashGeo, chBillMat); m.rotation.y = Math.random() * Math.PI; m.renderOrder = CH_CASH_RO - 0.1; scene.add(m);
      k.ex.push(chCashFly(m, x, z, false, i * 0.06 + rand(0.03, 0.2), 1));
    }
  }
  function chCashAnim(k, dt) {                 // 매 걸음 — 날아가는 중이면 자세, 어둠 속이면 숨김, 사라지기 직전엔 줄어든다
    if (!k.ex) return;
    if (k.an && chCashPose(k.an, dt)) k.an = null;
    for (const e of k.ex) if (!e.done && chCashPose(e, dt)) e.done = true;
    if ((k.visT -= dt) <= 0) { k.visT = 0.15; k.lit = chLitXZ(k.x, k.z); }
    const out = k.t < 0.22 ? Math.max(0.01, k.t / 0.22) : 1;
    k.mesh.visible = k.lit && !(k.an && k.an.t < 0); k.mesh.scale.setScalar(CH_CASH_K * out);
    for (const e of k.ex) { e.mesh.visible = k.lit && e.t >= 0; e.mesh.scale.setScalar(out); }
    if (k.mesh.glint) k.mesh.glint.visible = !k.an;
  }
''')
sub("          if (!mesh) { mesh = new THREE.Mesh(cashGeo, cashMat); const band = new THREE.Mesh(new THREE.PlaneGeometry(0.12, 0.38)",
    "          if (!mesh) { mesh = new THREE.Mesh(cashGeo, cashMat);", "          if (!mesh && CHAPTER) mesh = new THREE.Mesh(cashGeo, chBillMat);   /* c1088: 지폐 그림 */\n          if (!mesh) { mesh = new THREE.Mesh(cashGeo, cashMat);")
rep("          fresh.push(cashes[cashes.length - 1]);\n", "          fresh.push(cashes[cashes.length - 1]); if (CHAPTER) chCashThrow(cashes[cashes.length - 1], fresh.length - 1);   // c1088: 펄럭이며 떨어지는 연출\n")
sub("    for (const k of cashes.slice()) { if ((k.t -= dt) <= 0) { removeCash(k); continue; } const gl = k.mesh.glint;",
    "{ removeCash(k); continue; } const gl = k.mesh.glint;", "{ removeCash(k); continue; } if (CHAPTER) chCashAnim(k, dt);   /* c1088 */ const gl = k.mesh.glint;")
rep("  function removeCash(k) { const i = cashes.indexOf(k); if (i >= 0) { cashes.splice(i, 1); scene.remove(k.mesh); } }",
    "  function removeCash(k) { const i = cashes.indexOf(k); if (i >= 0) { cashes.splice(i, 1); scene.remove(k.mesh); if (k.ex) for (const e of k.ex) scene.remove(e.mesh);   /* c1088: 같이 흩날린 지폐 */ } }")

# ═══════════════════════════════════════════════════════════════════════════
# B. 새 무기 — 부패가스 (gas · 사용 무기 · 갈색)
#    내가 선 자리에 가스 (그 자리에 남는다) · 가스 안의 적은 맞는 공격에 더 큰 피해 (가운데일수록 · 네 겹)
#    판 안 = 지속 4 → 10초 · 쿨타임 = 현금 · 고급 = 가운데 배수 ×2 → ×5 · 전설 = 범위 · 신화 = 혼란 · 초월 = 부패 좀비
# ═══════════════════════════════════════════════════════════════════════════
def both(anchor, new, pairs):   # 그 줄 앞에 끼워 넣으면서 그 줄도 고친다 (한 줄은 한 번만 고칠 수 있어서)
    L = line(anchor); N = L
    for x, y in pairs:
        assert N.count(x) == 1, (anchor[:60], x[:80], N.count(x)); N = N.replace(x, y)
    rep(L + '\n', new.strip('\n') + '\n' + N + '\n')
def allsub(anchor, pairs):     # 그 줄 안의 x를 전부 바꾼다 (여러 쌍)
    L = line(anchor); N = L
    for x, y in pairs:
        assert x in N, (anchor[:60], x[:60]); N = N.replace(x, y)
    rep(L, N)

# ── 저장 · 강화제 · 무기 목록 ──
rep("o.enh = Object.assign({ awaken: 0, mutate: 0, taser: 0, cash: 0, bomb: 0, fury: 0 /* c1018 */ }, o.enh || {});",
    "o.enh = Object.assign({ awaken: 0, mutate: 0, taser: 0, cash: 0, bomb: 0, fury: 0 /* c1018 */, gas: 0 /* c1088 */ }, o.enh || {});")
rep("const CH_ENH_K = ['awaken', 'mutate', 'taser', 'cash', 'bomb', 'fury'];   /* c1018: 분노 바이러스 */",
    "const CH_ENH_K = ['awaken', 'mutate', 'taser', 'cash', 'bomb', 'fury', 'gas'];   /* c1088: 부패가스 */   /* c1018: 분노 바이러스 */")
after("    fury:   { nm: '바이러스 원액', wp: '분노 바이러스',",
      "    gas:    { nm: '가스통', wp: '부패가스', col: '#a8703a', hi: '#e2c298', hex: 0xa8703a,   /* c1088: 갈색 */ box: ['#8a5a2e', '#55371a', '#d9b98a'], bits: [0x8a5a2e, 0x55371a, 0xffffff, 0x3a3f47] },")
sub("const CH_WP_K = ['taser', 'cash', 'bomb', 'mutate', 'awaken', 'fury' /* c1018 */]", "'fury' /* c1018 */]", "'fury' /* c1018 */, 'gas' /* c1088 */]")
GAS_SVG = ('<path d="M7 7.8q-1.7-1.5 0-3t0-3M12 6.2q-1.7-1.5 0-3t0-3M17 7.8q-1.7-1.5 0-3t0-3" fill="none" stroke="#d6b083" stroke-width="1.5"/>'
           '<circle cx="7" cy="15.4" r="4.7" fill="#7a4e26"/><circle cx="17" cy="15.6" r="4.9" fill="#7a4e26"/><circle cx="12" cy="13.2" r="5.7" fill="#a8703a"/>'
           '<circle cx="9.3" cy="18.4" r="3.9" fill="#8f5e30"/><circle cx="14.9" cy="18.6" r="3.9" fill="#8f5e30"/><circle cx="10.3" cy="11.7" r="1.8" fill="#dcb98f"/>')
after("    fury: '<path d=\"M12 1.8v3.4M12 18.8v3.4", "    gas: '" + GAS_SVG + "',   // c1088: 부패가스 — 갈색 가스 구름 + 피어오르는 냄새 줄")
rep("const CH_EU_TABS = ['cash', 'taser', 'bomb', 'awaken', 'mutate', 'fury' /* c1018 */];", "const CH_EU_TABS = ['cash', 'taser', 'bomb', 'awaken', 'mutate', 'fury' /* c1018 */, 'gas' /* c1088 */];")
after("    fury: [{ id: 'fury_cd', nm: '쿨타임' }, { id: 'fury_dur', nm: '지속시간' },",
      "    gas: [{ id: 'gas_dmg', nm: '농도' }, { id: 'gas_rng', nm: '범위' }, { id: 'gas_conf', nm: '혼란' }, { id: 'gas_rot', nm: '부패 좀비' }],   /* c1088 */")
sub("const de = D.k === 'wpn' ?", "['cash', 'taser', 'bomb', 'awaken', 'mutate', 'fury']", "['cash', 'taser', 'bomb', 'awaken', 'mutate', 'fury', 'gas']")
rep("wpn: { ds: '6종류의 무기를", "wpn: { ds: '7종류의 무기를")
after("        { ds: '분노 중의 공격이 확률로 2배 피해를 줍니다.', v: (L) => L ? `치명타 ${chEuF(5 + 15 * (L - 1) / 9)}%` : '치명타 없음' }],",
      "      gas: [{ ds: '가스가 짙어져 적이 더 큰 피해를 입습니다.', v: (L) => `가운데 피해 ×${chEuF(2 + 0.3 * L)}` },   /* c1088 */\n"
      "        { ds: '가스가 더 넓게 퍼집니다.', v: (L) => `범위 ${chEuF(SIGHT * 0.7 * (0.8 + 0.07 * L))}칸` },\n"
      "        { ds: '가스 안의 적들이 일정 확률로 혼란에 빠져 서로 공격합니다.', v: (L) => L ? `혼란 확률 ${chEuF(5 + 15 * (L - 1) / 9)}%` : '혼란 없음' },\n"
      "        { ds: '가스 안에서 감염된 인간이 확률로 가스를 쏘는 부패 좀비가 됩니다.', v: (L) => L ? `부패 좀비 확률 ${chEuF(5 + 15 * (L - 1) / 9)}%` : '부패 좀비 없음' }],")
sub("const CH_WP_BASE = {", "fury: '판 안: 공격 · 이동 · 덮치기 속도 2배 → 3배' };", "fury: '판 안: 공격 · 이동 · 덮치기 속도 2배 → 3배', gas: '판 안: 가스 지속 4초 → 10초' };")
sub("chLimK = () => { const w = chLimWk(); return [CH_WP_K[w % 6], CH_WP_K[(w + 2) % 6]]; }", "chLimK = () => { const w = chLimWk(); return [CH_WP_K[w % 6], CH_WP_K[(w + 2) % 6]]; }",
    "chLimK = () => { const w = chLimWk() + 5 /* c1088: 무기 7종 — 앞으로 4주는 예전 순서 그대로 (0·2 → 1·3 → 2·4 → 3·5), 그다음부터 부패가스가 돈다 */, n = CH_WP_K.length; return [CH_WP_K[w % n], CH_WP_K[(w + 2) % n]]; }")

# ── 판 안 — 아이콘 · 아이템 · 목록 · 문구 ──
after("    fury: svgI(CH_WPN_SVG.fury),   // c1018", "    gas: svgI(CH_WPN_SVG.gas),   // c1088")
after("    fury: { max: 1, reload: 48, icon: IC.fury, name: '분노 바이러스',",
      "    gas: { max: 1, reload: 37.5 * 1.3, icon: IC.gas, name: '부패가스', col: '#b98045' },   // c1088: 내가 선 자리에 가스 — 가스 안의 적은 맞는 피해가 커진다 (쿨타임 = 현금 48.75초)")
sub("const chLvMax = (k) =>", "k === 'awaken' || k === 'fury' ?", "k === 'awaken' || k === 'fury' || k === 'gas' ?")
sub("const CH_ITEMS = ['bomb', 'mutate', 'taser', 'awaken', 'cash', 'fury' /* c1018 */,", "'fury' /* c1018 */,", "'fury' /* c1018 */, 'gas' /* c1088 */,")
rep("CH_WPN5 = ['bomb', 'mutate', 'taser', 'awaken', 'cash', 'fury'];", "CH_WPN5 = ['bomb', 'mutate', 'taser', 'awaken', 'cash', 'fury', 'gas'];")
rep("for (const k of ['taser', 'cash', 'bomb', 'mutate', 'awaken', 'fury']) { if (CH_STAT[k])", "for (const k of ['taser', 'cash', 'bomb', 'mutate', 'awaken', 'fury', 'gas']) { if (CH_STAT[k])")
rep("const CH_ET_W = ['taser', 'bomb', 'cash', 'mutate', 'awaken', 'fury'];", "const CH_ET_W = ['taser', 'bomb', 'cash', 'mutate', 'awaken', 'fury', 'gas'];")
sub("    fury: ['속도', (n) =>", "    fury: ['속도',", "    gas: ['지속', (n) => `${chEuF(chGasDur(n))}초`],   /* c1088 */ fury: ['속도',")
sub("    fury: '내 공격·이동 속도 증가', bomb: '동료 하나가 자폭',", "    fury: '내 공격·이동 속도 증가',", "    gas: '가스 안의 적이 더 큰 피해', fury: '내 공격·이동 속도 증가',")
after("      fury: ['내가 분노합니다.',",
      "      gas: ['부패가스를 뿌립니다.', '가스 안의 적들이 더 많은 피해를 입습니다.', '내가 선 자리에 가스가 퍼집니다. 가스 안의 적은 때리는 공격에 더 큰 피해를 입고, 가운데일수록 피해가 커집니다. 산성 · 폭발 · 감전 피해는 그대로입니다.', (n) => `가스 지속 ${chEuF(chGasDur(n))}초`],   /* c1088 */")
allsub("      linger: ['지속 시간 증가',", [("테이저건, 현금, 산성 자폭 스위치, 산성 폭발의 효과가", "테이저건, 현금, 부패가스, 산성 자폭 스위치, 산성 폭발의 효과가"), ("감전·산성·유혹 시간", "감전·산성·유혹·가스 시간")])
after("    if (k === 'fury') { R.push(['지속', s(chFuryDur())]);",
      "    if (k === 'gas') { R.push(['범위', chEuF(chGasR()) + '칸'], ['가운데 피해', '×' + chEuF(chGasM())]); if (E('gas_conf')) R.push(['혼란', P('gas_conf', 5, 20) + '%']); if (E('gas_rot')) R.push(['부패 좀비', P('gas_rot', 5, 20) + '%']); }   // c1088")

# ── 사용 · 걸음마다 · 새 판 ──
after("    if (kind === 'fury') { if (chFuryT > 0) {", "    if (kind === 'gas') { chGasOn(); it.ammo--; refreshItems(); return; }   // c1088: 부패가스 — 쿨타임은 뿌린 순간부터 (현금과 같다)")
after("    if (CHAPTER) chFuryTick(dt);   // c1018", "    if (CHAPTER) chGasTick(dt);   // c1088")
sub("reviveT = 0; chRevN = 0; chInvT = 0; chFuryT = 0;", "chInvT = 0; chFuryT = 0;", "chInvT = 0; chFuryT = 0; chGasClear();   /* c1088 */")

# ── 판 안 강화제 수 · 수송차 (가스 수송차 = 갈색 · 지붕에 가스통 셋) ──
rep("const chRunEnh = { awaken: 0, mutate: 0, taser: 0, cash: 0, bomb: 0, fury: 0 }, chEnhTexC = {};", "const chRunEnh = { awaken: 0, mutate: 0, taser: 0, cash: 0, bomb: 0, fury: 0, gas: 0 /* c1088 */ }, chEnhTexC = {};")
rep("const chEnhShow = { awaken: 0, mutate: 0, taser: 0, cash: 0, bomb: 0, fury: 0 };", "const chEnhShow = { awaken: 0, mutate: 0, taser: 0, cash: 0, bomb: 0, fury: 0, gas: 0 /* c1088 */ };")
sub("  const CH_LOOT_WHO = {", "fury: () => ['soldier', ''] /* c1018: 군인 호위 */ };", "fury: () => ['soldier', ''] /* c1018: 군인 호위 */, gas: () => ['guard', 'attacker'] /* c1088: 노랑 + 주황 */ };")
after("    xfury:   { name: '바이러스 수송차',", "    xgas:    { name: '가스 수송차', kl: 1.3, kw: 1.3, hp: 1.3, mass: 1.4, col: [0x7a5230] },   // c1088: 부패가스 통을 싣고 다닌다 — 갈색")
sub("    if (type !== 'moto') rr(2, 4, 252, 120,", "type === 'xfury' ? 10 : 24", "type === 'xfury' || type === 'xgas' ? 10 : 24")
before("    } else if (type === 'xfury') {   // c1018:", r'''
    } else if (type === 'xgas') {   // c1088: 가스 수송차 — 갈색 장갑 몸통 · 지붕에 가스통 셋
      rr(6, 8, 244, 112, 8, mix(col, 0)); g.fillStyle = mix(col, -0.42); g.fillRect(8, 14, 240, 6); g.fillRect(8, 108, 240, 6);
      rr(20, 26, 156, 76, 6, mix(col, 0.14));
      for (const y of [32, 55, 78]) { rr(30, y, 136, 18, 9, '#d9b98a'); g.fillStyle = '#55371a'; g.fillRect(54, y, 6, 18); g.fillRect(136, y, 6, 18); g.fillStyle = 'rgba(255, 255, 255, 0.4)'; g.fillRect(40, y + 3, 116, 3); }
      rr(196, 22, 36, 84, 6, GL); rr(202, 30, 12, 68, 3, mix(col, 0.1)); g.fillStyle = '#d9b98a'; g.fillRect(182, 54, 8, 20); lamps(16, 92);
''')

# ── 본체 ──
before("  function chMissPop(v) {   // c595:", r'''
  // ══ c1088: 부패가스 ═══════════════════════════════════════════════════════════
  //   내가 선 자리에 갈색 가스 (그 자리에 남는다). 가스 안의 적은 맞는 공격(나 · 동료 · 변이 · 히드라 침 · 덩치 범위 · 오작동 기계의 총)에 더 큰 피해 — 가운데일수록 (네 겹).
  //   산성 · 폭발 · 감전 피해는 그대로. 판 안 강화 = 지속 4 → 10초 (잔류제가 더 늘린다) · 고급 = 가운데 배수 ×2 → ×5 · 전설 = 범위 (내 인지거리 70% × 0.8 → 1.5) · 신화 = 혼란 · 초월 = 부패 좀비
  const chGases = [], chGasBuf = [], chConfL = [], chConfBuf = [], chDzL = [];
  const CH_GAS_COL = [0x8a5a2e, 0x6e4a26, 0xa9783f];
  const chGasDur = (n = lv('gas')) => 4 + 0.6 * Math.max(0, Math.min(10, n));
  const chGasR = () => ((me && me.sense) || SIGHT) * 0.7 * (0.8 + 0.07 * chEu('gas_rng'));
  const chGasM = () => 2 + 0.3 * chEu('gas_dmg');
  const chGasConfP = () => chEuNew('gas_conf', 0.05, 0.20), chGasRotP = () => chEuNew('gas_rot', 0.05, 0.20);
  const chGasGeo = new THREE.CircleGeometry(1, 64).rotateX(-Math.PI / 2);
  const chGasTex = (() => { const cv = document.createElement('canvas'); cv.width = cv.height = 256; const g = cv.getContext('2d'), C = 128;   // 깔린 면적 — 한 톤 (겹 · 선 · 테두리 없음 — 피해 배수의 네 겹은 화면에 안 그린다). 가장자리만 살짝 풀린다
    const q = g.createRadialGradient(C, C, 0, C, C, 127); q.addColorStop(0, 'rgba(116, 72, 32, 0.36)'); q.addColorStop(0.9, 'rgba(116, 72, 32, 0.36)'); q.addColorStop(1, 'rgba(116, 72, 32, 0)'); g.fillStyle = q; g.fillRect(0, 0, 256, 256);
    const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t; })();
  const chGasFogTex = (() => { const cv = document.createElement('canvas'); cv.width = cv.height = 256; const g = cv.getContext('2d'); let s = 11; const rnd = () => (s = s * 16807 % 2147483647) / 2147483647;   // 얼룩덜룩한 연기 (천천히 돈다)
    for (let i = 0; i < 54; i++) { const a = rnd() * 6.2832, r = Math.sqrt(rnd()) * 104, x = 128 + Math.cos(a) * r, y = 128 + Math.sin(a) * r, q = 14 + rnd() * 24, dk = rnd() < 0.55, c = dk ? '74, 44, 16' : '206, 164, 110', gr = g.createRadialGradient(x, y, 0, x, y, q);
      gr.addColorStop(0, `rgba(${c}, ${dk ? 0.36 : 0.3})`); gr.addColorStop(1, `rgba(${c}, 0)`); g.fillStyle = gr; g.fillRect(x - q, y - q, q * 2, q * 2); }
    g.globalCompositeOperation = 'destination-in'; const m = g.createRadialGradient(128, 128, 70, 128, 128, 126); m.addColorStop(0, 'rgba(0, 0, 0, 1)'); m.addColorStop(1, 'rgba(0, 0, 0, 0)'); g.fillStyle = m; g.fillRect(0, 0, 256, 256);
    const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t; })();
  const chGasSp = (g, sp) => g.space === sp || linked(g.space, sp);   // 같은 공간 · 문으로 이어진 공간
  function chGasAt(x, z, sp) {                 // 그 자리의 피해 배수 (가스 밖 = 1) — 바깥 겹부터 1/4 · 2/4 · 3/4 · 가운데 4/4
    let k = 1;
    for (const g of chGases) { const d = Math.hypot(x - g.x, z - g.z); if (d >= g.R || !chGasSp(g, sp)) continue; const m = 1 + (g.M - 1) * (4 - Math.min(3, Math.floor(d / g.R * 4))) / 4; if (m > k) k = m; }
    return k;
  }
  const chGasK = (v) => !chGases.length || !v ? 1 : v.kind === 'obj' ? (v.car ? chGasAt(v.car.x, v.car.z, null) : 1) : v.drone ? chGasAt(v.x, v.z, null) : v.foot ? chGasAt(v.foot.x, v.foot.z, v.space || null) : 1;
  const chInGas = (v) => chGasK(v) > 1;
  function chGasWisp(x, z, top) {              // 피어오르는 가스 한 줌 (top = 몸 위로 옅게)
    const f = puff(x, 0.25, z, CH_GAS_COL[Math.floor(Math.random() * 3)], rand(0.8, 1.2), rand(2.0, 2.9), rand(1.3, 1.9), rand(-0.3, 0.3), rand(0.12, 0.35), rand(-0.3, 0.3), top ? rand(0.1, 0.16) : rand(0.3, 0.42));
    f.s.renderOrder = top ? 4.5 : -0.43; return f;
  }
  function chGasOn() {                         // 내가 선 자리에 뿌린다
    const R = chGasR(), T = chGasDur() * chLingK(), x = me.foot.x, z = me.foot.z;
    const mk = (tex, ro, k) => { const m = new THREE.Mesh(chGasGeo, new THREE.MeshBasicMaterial({ map: tex, transparent: true, opacity: 0, depthTest: false, depthWrite: false })); m.renderOrder = ro; m.scale.setScalar(k); return m; };
    const grp = new THREE.Group(), parts = [mk(chGasTex, -0.455, 1), mk(chGasFogTex, -0.454, 1), mk(chGasFogTex, -0.453, 0.82)]; parts[2].rotation.y = 2.1;
    grp.add(...parts); grp.position.set(x, 0.03, z); grp.scale.setScalar(R * 0.15); scene.add(grp);
    const g = { x, z, space: me.space || null, R, M: chGasM(), t: 0, T, cf: 2, pf: 0, grp, parts };
    chGases.push(g);
    for (let i = 0; i < 22; i++) { const a = i / 22 * 6.2832 + rand(-0.1, 0.1), v = R * 2.2 * rand(0.45, 1), f = puff(x, 0.4, z, CH_GAS_COL[i % 3], 0.9, rand(2.2, 3.0), rand(0.8, 1.1), Math.cos(a) * v, 0.3, Math.sin(a) * v, 0.5, rand(0, 0.05)); f.s.renderOrder = 4.5; }   // 퍼지는 순간 — 사방으로 확
    if (chGasConfP() > 0) chGasConf(g);        // 혼란 — 뿌리는 순간 한 번, 그 뒤 2초마다
  }
  function chGasDrop(g) { scene.remove(g.grp); for (const m of g.parts) m.material.dispose(); }
  function chGasTick(dt) {
    for (let i = chGases.length - 1; i >= 0; i--) {
      const g = chGases[i]; g.t += dt;
      if (g.t >= g.T) { chGasDrop(g); chGases.splice(i, 1); continue; }
      const k = Math.min(1, g.t / 0.35), e = 1 - (1 - k) * (1 - k), out = Math.min(1, (g.T - g.t) / 0.6);   // 0.35초에 퍼지고 · 끝나기 0.6초 전부터 옅어진다
      g.grp.scale.setScalar(g.R * (0.15 + 0.85 * e));
      g.parts[0].material.opacity = out * k; g.parts[1].material.opacity = out * k; g.parts[2].material.opacity = out * k;
      g.parts[1].rotation.y += dt * 0.17; g.parts[2].rotation.y -= dt * 0.12;
      if ((g.pf -= dt) <= 0 && out >= 1) { g.pf = 0.1; const n = Math.max(1, Math.round(g.R * g.R / 22));
        for (let j = 0; j < n; j++) { const a = Math.random() * 6.2832, r = g.R * 0.95 * Math.pow(Math.random(), 0.7) * e; chGasWisp(g.x + Math.cos(a) * r, g.z + Math.sin(a) * r, Math.random() < 0.3); } }
      if (chGasConfP() > 0 && (g.cf -= dt) <= 0) { g.cf += 2; chGasConf(g); }
    }
    if (chConfL.length) chConfTick(dt);
  }
  function chGasClear() {                      // 새 판
    for (const g of chGases) chGasDrop(g); chGases.length = 0;
    while (chConfL.length) chConfOff(chConfL[0]);
    for (const b of chDzL) { for (const s of b.dzS) scene.remove(s); b.dzS = null; } chDzL.length = 0;
  }
  function chGasHitFx(v) {                     // 가스 속에서 크게 맞았다 — 갈색 가스가 퍽
    if (clock - (v.gasFx || 0) < 0.12) return; v.gasFx = clock;
    const x = v.drone ? v.x : v.kind === 'obj' ? v.car.x : v.foot.x, z = v.drone ? v.z : v.kind === 'obj' ? v.car.z : v.foot.z, y = v.drone && v.s ? v.s.position.y : 0.6;
    for (let i = 0; i < 3; i++) { const a = Math.random() * 6.2832, sp = rand(0.8, 1.8), f = puff(x, y, z, CH_GAS_COL[i], rand(0.3, 0.42), rand(0.9, 1.25), rand(0.28, 0.4), Math.cos(a) * sp, rand(0.3, 0.8), Math.sin(a) * sp, 0.75); f.s.renderOrder = UI - 0.5; f.peak = true; }
  }
  // ── 신화: 혼란 — 가스 안의 적이 확률(5 → 20%)로 제 편을 친다. 뿌릴 때 한 번 + 2초마다 · 가스를 벗어나면 바로 풀린다 (다시 들어오면 또 판정) · 현금에 홀린 적 · 보스 · 터렛은 안 걸린다
  const chConfLive = (t) => t.kind === 'citizen' && t.hp > 0 && t.state !== 'held' && !t.sleep && bodies.includes(t);
  function chConfCan(c) {
    if (c.drone) return !c.dead && !c.conf && !c.mad && !c.ride && !c.cvy && !(c.lureT > 0);
    return c.kind === 'citizen' && !c.conf && c.maxHp > 0 && (c.hp > 0 || !!c.police) && !c.bBoss && !c.turret && !c.gtCar && !c.fixed && !c.sleep && c.state !== 'held' && c.state !== 'lured' && !c.lureAlert && !(c.madIn > 0);
  }
  function chGasConf(g) {                      // 가스 안의 적마다 따로 굴린다
    const p = chGasConfP(); if (!p) return;
    for (const c of nearIn(cCells, g.x, g.z, g.R, chGasBuf)) { if (!chConfCan(c) || Math.hypot(c.foot.x - g.x, c.foot.z - g.z) >= g.R || !chGasSp(g, c.space || null)) continue; if (Math.random() < p) chConfOn(c); }
    if (chGasSp(g, null)) for (const d of chDrones) { if (!chConfCan(d) || Math.hypot(d.x - g.x, d.z - g.z) >= g.R) continue; if (Math.random() < p) chConfOn(d); }
  }
  function chConfOn(e) {
    e.conf = true; e.confS = chMadIcon(); e.confS.visible = false; chConfL.push(e);
    const x = e.drone ? e.x : e.foot.x, z = e.drone ? e.z : e.foot.z;
    for (let i = 0; i < 6; i++) { const a = i / 6 * 6.2832, f = puff(x, 0.6, z, 0xffe14a, 0.25, 0.7, 0.35, Math.cos(a) * 1.8, 0.4, Math.sin(a) * 1.8, 0.85); f.s.renderOrder = UI - 0.5; }
    if (e.drone) { e.tg = null; e.burst = 0; return; }
    e.burstN = 0; e.cnfN = 0; e.cnfZ = null; e.foe = null; e.locked = false; e.notice = 0; e.lzZ = null; e.atkT = Math.max(e.atkT || 0, 0.3);
  }
  function chConfOff(e) {
    const i = chConfL.indexOf(e); if (i >= 0) chConfL.splice(i, 1);
    if (e.confS) { scene.remove(e.confS); e.confS.material.dispose(); e.confS = null; }
    e.conf = false;
    if (e.drone) { e.tg = null; e.burst = 0; e.atkT = HIT_EVERY; return; }
    e.cnfN = 0; e.cnfZ = null; e.foe = null; e.locked = false; e.tick = 0;
    if (e.lungeVictim && !isZombie(e.lungeVictim)) e.lungeVictim = null;   // 휘두르던 주먹은 거둔다 (풀린 뒤에 제 편을 치지 않게)
  }
  function chConfTick(dt) {                    // 풀릴 때를 본다 + 머리 위 빙빙 표시
    for (let i = chConfL.length - 1; i >= 0; i--) {
      const e = chConfL[i];
      const gone = e.drone ? e.dead || e.mad || e.lureT > 0 || !chDrones.includes(e) : e.kind !== 'citizen' || e.state === 'lured' || e.lureAlert || e.state === 'held' || (e.hp <= 0 && !e.police) || !bodies.includes(e);
      if (gone || !chInGas(e)) { chConfOff(e); continue; }
      const s = e.confS; s.material.rotation += dt * 7;
      if (e.drone) { s.visible = e.s.visible; s.position.set(e.s.position.x, e.s.position.y + 0.8, e.s.position.z); }
      else { s.visible = e.mesh.visible; s.position.copy(e.foot).addScaledVector(UP, (e.halfH || RADIUS) * 2 + 0.75 + (chDzOn(e) ? 0.55 : 0)); }
    }
  }
  function chConfStep(c, dt) {                 // 혼란에 빠진 사람 · 로봇 — 가장 가까운 제 편을 친다 (근접 = 다가가 때림 · 총 = 서서 쏜다). 칠 상대가 없으면 비틀거린다
    if (c.atkT > 0) c.atkT -= dt * chDownA(c);
    if (c.cnfN > 0 && (c.cnfT -= dt) <= 0) { c.cnfN--; c.cnfT += BURST_GAP; const q = c.cnfZ; if (q && chConfLive(q)) shoot(c, q); else c.cnfN = 0; }   // 군인 4발 연사
    const rng = !!c.police, R = rng ? c.sight * (c.sg ? 0.5 * 0.85 * 0.85 : 1) : c.sense;
    let t = null, bd = R;
    for (const o of nearIn(cCells, c.foot.x, c.foot.z, R, chConfBuf)) { if (o === c || o.kind !== 'citizen' || !(o.hp > 0) || o.state === 'held' || o.sleep || !chSameSp(o.space, c.space)) continue; const d = Math.hypot(o.foot.x - c.foot.x, o.foot.z - c.foot.z); if (d < bd && !(rng ? fireBlocked : blocked)(c.foot.x, c.foot.z, o.foot.x, o.foot.z)) { bd = d; t = o; } }
    if (!t) { if ((c.cnfW = (c.cnfW || 0) - dt) <= 0) { c.cnfW = rand(0.5, 1.1); c.cnfA = Math.random() * 6.2832; } steer(c.vel, wantV.set(Math.cos(c.cnfA) * WALK_SPEED * 0.5, Math.sin(c.cnfA) * WALK_SPEED * 0.5), ACCEL * dt); return; }
    if (rng) {
      steer(c.vel, wantV.set(0, 0), accelOf(c) * dt);
      if (c.atkT <= 0 && !(c.cnfN > 0)) { if (c.soldier) { c.cnfN = 4; c.cnfT = 0; c.cnfZ = t; } else if (c.sg) chShotgun(c, t); else shoot(c, t); c.atkT = HIT_EVERY * (c.sniper ? 4 : c.sg ? 1 / HIT_EVERY / 0.75 / 1.2 / 0.75 : 1); }
      return;
    }
    if (bd > MELEE + Math.max(0, (t.r || 0) - BODY)) { steer(c.vel, toward(c, t.foot.x, t.foot.z, PANIC_SPEED * (c.guard ? GUARD_PACE : 1) * (c.soft ? CH_SOFT_MOVE : 1)), ACCEL * dt); return; }
    steer(c.vel, wantV.set(0, 0), ACCEL * dt);
    if (c.atkT <= 0) { strike(c, t); c.atkT = HIT_EVERY / 1.15; }
  }
  function chConfSg(c, ux, uz, R, cs, dmg) {   // 혼란에 빠진 진압 로봇의 산탄 — 부채꼴 안의 제 편이 맞는다
    for (const t of nearIn(cCells, c.foot.x, c.foot.z, R + 1, chConfBuf)) {
      if (t === c || t.kind !== 'citizen' || !(t.hp > 0) || t.space !== c.space) continue;
      const ex = t.foot.x - c.foot.x, ez = t.foot.z - c.foot.z, e = Math.hypot(ex, ez);
      if (e > R + (t.r || BODY) || e < 1e-3 || (ex * ux + ez * uz) / e < cs || fireBlocked(c.foot.x, c.foot.z, t.foot.x, t.foot.z)) continue;
      landHit(c, t, dmg); chBloodHit(t.foot.x - (ex / e) * RADIUS * 0.5, t.foot.z - (ez / e) * RADIUS * 0.5, Math.atan2(ez, ex), 0.5, t);
    }
  }
  function chConfDrone(d, dt) {                // 혼란에 빠진 드론 — 그 둘레를 맴돌며 가장 가까운 사람 · 로봇을 쏜다
    if ((d.cnfW = (d.cnfW || 0) - dt) <= 0) { d.cnfW = rand(0.4, 1.0); d.cnfA = Math.random() * 6.2832; }
    const sp = CH_DRONE_SPEED * 0.6 * dt, nx = d.x + Math.cos(d.cnfA) * sp, nz = d.z + Math.sin(d.cnfA) * sp; if (chDroneFree(nx, nz)) { d.x = nx; d.z = nz; } else d.cnfW = 0;
    d.foot.set(d.x, 0, d.z);
    let t = d.tg;
    if (!t || !chConfLive(t) || t.space) { t = null; let bd = CH_DRONE_RANGE; for (const c of nearIn(cCells, d.x, d.z, CH_DRONE_RANGE, chConfBuf)) { if (c.kind !== 'citizen' || c.space || !(c.hp > 0) || c.state === 'held' || c.sleep) continue; const q = Math.hypot(c.foot.x - d.x, c.foot.z - d.z); if (q < bd && !fireBlocked(d.x, d.z, c.foot.x, c.foot.z)) { bd = q; t = c; } } d.tg = t; }
    if (d.burst > 0) { if ((d.burstT -= dt) <= 0) { d.burstT = 0.09; d.burst--; if (t && chConfLive(t)) chDroneShot(d, t); } }
    else if ((d.atkT -= dt) <= 0 && t && Math.hypot(t.foot.x - d.x, t.foot.z - d.z) <= CH_DRONE_RANGE) { d.atkT = HIT_EVERY; d.burst = 3; d.burstT = 0; }
  }
  function chConfHit(a, v, dmg) {              // 혼란에 빠진 적이 제 편을 맞혔다 — 평소 제 공격력 그대로 (가스 배수 없음). 맞은 쪽은 맞서지 않는다
    dmg *= (a.kind === 'citizen' ? CH_EMUL * CH_E7 : 1) * CH_SK;
    if (v.drone) { chDroneDmg(v, dmg); return; }
    if (v.kind !== 'citizen' || v.dead || !(v.hp > 0) || v.madIn > 0) return;
    v.hp = Math.max(0, v.hp - dmg);
    if (v.hp <= 0 && !v.police && v.state !== 'held' && v.state !== 'lured' && !v.lureAlert) { if (v.conf) chConfOff(v); v.lastSeen.copy(a.foot); v.lastSeenSpeed = SPEED; enterPanic(v, null, true); v.tick = 0; }   // 쓰러졌다 — 놀람 없이 달아난다 (이제 덮칠 수 있다)
  }
  // ── 초월: 부패 좀비 — 가스 안에서 감염된 인간이 확률(5 → 20%)로. 몸 색은 보통 동료 그대로 + 부패 점 몇 개 · 체력 = 동료의 1.5배 (히드라 2배와 동료의 중간) · 공격력 = 히드라 침과 동료 주먹의 중간 · 사거리 = 히드라의 절반 · 나머지는 보통 동료와 같다
  const chRotTex = (() => { const cv = document.createElement('canvas'); cv.width = 128; cv.height = 64; const g = cv.getContext('2d');   // 날아가는 가스 덩어리 (오른쪽 = 앞)
    const tail = g.createLinearGradient(8, 0, 92, 0); tail.addColorStop(0, 'rgba(138, 90, 46, 0)'); tail.addColorStop(1, 'rgba(138, 90, 46, 0.8)'); g.fillStyle = tail; g.beginPath(); g.moveTo(92, 14); g.quadraticCurveTo(40, 26, 8, 32); g.quadraticCurveTo(40, 38, 92, 50); g.closePath(); g.fill();
    for (const [x, y, r, c] of [[92, 32, 21, '#4a2c10'], [92, 32, 17, '#8a5a2e'], [74, 24, 9, '#8a5a2e'], [72, 41, 8, '#8a5a2e'], [96, 27, 9, '#b98045'], [100, 23, 4, '#e2c298']]) { g.fillStyle = c; g.beginPath(); g.arc(x, y, r, 0, 6.2832); g.fill(); }
    const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t; })();
  let chRotSpM = null;
  function chRotSpotMat() {                    // 몸 위에 덧그리는 부패 점 — 가스 색 점 몇 개 (몸 색은 보통 동료 그대로)
    if (chRotSpM) return chRotSpM;
    const cv = document.createElement('canvas'); cv.width = cv.height = 128; const g = cv.getContext('2d');
    for (const [x, y, r] of [[45, 42, 13], [88, 50, 10], [60, 86, 12], [93, 88, 7], [31, 74, 6.5], [70, 24, 6]]) {
      g.fillStyle = '#4f3115'; g.beginPath(); g.arc(x, y, r + 2.2, 0, 6.2832); g.fill();
      g.fillStyle = '#8a5a2e'; g.beginPath(); g.arc(x, y, r, 0, 6.2832); g.fill();
      g.fillStyle = '#b98045'; g.beginPath(); g.arc(x - r * 0.28, y - r * 0.3, r * 0.42, 0, 6.2832); g.fill(); }
    const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace;
    return chRotSpM = new THREE.MeshBasicMaterial({ map: t, transparent: true, depthTest: false, depthWrite: false });
  }
  const chRotRange = (z) => z.sense * 0.91 * 0.5;
  const chRotDmg = (z) => zDamage(z) * (1 + 50 / (ALLY_DAMAGE * 1.15 * 1.1 * 1.07 * 1.03) / (1.05 * 1.05 * 0.9 * 1.04 * 1.07)) / 2;   // landHit의 동료 배율을 거친 뒤 = (동료 한 방 + 히드라 침 한 방) / 2
  function chRotRoll(z) {                      // 방금 감염된 동료 — 가스 안이면 확률로 부패 좀비
    const p = chGasRotP(); if (!p || !z || z.kind !== 'ally' || z.mut || z.mini || z.mad || z.rotten || !chInGas(z) || Math.random() >= p) return;
    z.rotten = true; z.maxHp *= 1.5; z.hp = z.maxHp; z.hpDisp = z.hp;
    const sp = new THREE.Mesh(circleGeo, chRotSpotMat()); sp.position.z = 0.004; sp.renderOrder = (z.mesh.renderOrder || 0) + 0.02; z.mesh.add(sp); z.rotSp = sp;   // 몸 색은 보통 동료 그대로 — 부패 점만 찍힌다
    for (let i = 0; i < 12; i++) { const a = i / 12 * 6.2832; puff(z.foot.x, 0.4, z.foot.z, CH_GAS_COL[i % 3], 0.5, 1.4, 0.5, Math.cos(a) * 3, 0.4, Math.sin(a) * 3, 0.85); }
  }
  function chRotShot(z, c, dt) {               // 사거리 안이면 서서 가스를 쏜다 (true = 쏘는 중) — 멀거나 벽에 막히면 false → 보통 동료처럼 다가간다
    if (!c || !(c.drone ? !c.dead : c.kind === 'citizen' && c.hp > 0)) return false;
    if (Math.hypot(c.foot.x - z.foot.x, c.foot.z - z.foot.z) > chRotRange(z) || fireBlocked(z.foot.x, z.foot.z, c.foot.x, c.foot.z)) return false;
    steer(z.vel, wantV.set(0, 0), ACCEL * dt);
    if (z.atkT <= 0) { chRotSpit(z, c); z.atkT = HIT_EVERY - (z.atkLate || 0); z.atkLate = 0; z.attacking = true; }
    return true;
  }
  function chRotSpit(z, t) {                   // 히드라 침과 같은 길로 날아간다 (stepSpits)
    const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: chRotTex, transparent: true, depthTest: false, depthWrite: false }));
    s.scale.set(1.4, 0.7, 1); s.renderOrder = UI_ME - 1; s.position.copy(z.foot).addScaledVector(UP, RADIUS); scene.add(s);
    spits.push({ s, z, t, dmg: chRotDmg(z), dT: 0, rs: null, rot: true });
  }
  function chRotHit(x, z) {                    // 맞으면 갈색 가스가 퍽 퍼진다
    for (let k = 0; k < 8; k++) { const a = Math.random() * 6.2832, sp = rand(0.8, 2.4), f = puff(x, 0.55, z, CH_GAS_COL[k % 3], rand(0.3, 0.45), rand(0.9, 1.5), rand(0.35, 0.55), Math.cos(a) * sp, rand(0.3, 0.9), Math.sin(a) * sp, 0.75); f.s.renderOrder = UI_ME - 1; }
  }
  function chRotDrone(z) { let best = null, bd = z.sense; for (const d of chDrones) { if (d.dead) continue; const q = Math.hypot(d.x - z.foot.x, d.z - z.foot.z); if (q < bd && !fireBlocked(z.foot.x, z.foot.z, d.x, d.z)) { bd = q; best = d; } } return best; }   // 칠 사람이 없으면 보이는 드론 (가스가 닿는다)
  // ── 체력이 0이 된 적 — 머리 위에 별 셋이 뱅뱅 (어질어질) ──
  let chDzFrame = 1;
  const chDzMat = new THREE.SpriteMaterial({ map: (() => { const cv = document.createElement('canvas'); cv.width = cv.height = 64; const g = cv.getContext('2d');
    const star = (R, r) => { g.beginPath(); for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, q = i % 2 ? r : R, x = 32 + Math.cos(a) * q, y = 34 + Math.sin(a) * q; if (i) g.lineTo(x, y); else g.moveTo(x, y); } g.closePath(); };
    g.lineJoin = 'round'; star(25, 11.5); g.lineWidth = 9; g.strokeStyle = '#3d2500'; g.stroke(); g.fillStyle = '#ffd92e'; g.fill(); star(13, 6); g.fillStyle = '#fff3a8'; g.fill();
    const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t; })(), transparent: true, depthTest: false, depthWrite: false });
  const chDzOn = (b) => !!b.dzS && b.dzF >= chDzFrame - 1;
  function chDizzy(b) {                        // 그리는 걸음마다 부른다 (안 부른 몸의 별은 chDizzySweep이 지운다)
    if (!b.dzS) { b.dzS = [0, 1, 2].map(() => { const s = new THREE.Sprite(chDzMat); scene.add(s); return s; }); b.dzPh = Math.random() * 6.2832; chDzL.push(b); }
    b.dzF = chDzFrame;
    const h = (b.halfH || RADIUS) * 2 + 0.66, w = 0.5 * (b.halfH || RADIUS) / RADIUS, bx = b.foot.x + UP.x * h, by = b.foot.y + UP.y * h, bz = b.foot.z + UP.z * h;
    for (let i = 0; i < 3; i++) { const a = clock * 5.4 + b.dzPh + i * 2.0944, sn = Math.sin(a), f = (1 - sn) / 2, s = b.dzS[i];   // f: 1 = 앞쪽 (크게) · 0 = 머리 뒤쪽 (작게)
      s.position.set(bx + Math.cos(a) * w + UP.x * sn * 0.12, by + UP.y * sn * 0.12, bz + UP.z * sn * 0.12); s.scale.setScalar(0.33 + 0.16 * f); s.renderOrder = UI + 1 + f * 0.1; }
  }
  function chDizzySweep() {
    for (let i = chDzL.length - 1; i >= 0; i--) { const b = chDzL[i]; if (b.dzF === chDzFrame) continue; for (const s of b.dzS) scene.remove(s); b.dzS = null; chDzL.splice(i, 1); }
    chDzFrame++;
  }
''')

# ── 피해 — 가스 배수 (맞는 공격만) · 혼란에 빠진 적의 공격은 따로 ──
after("  function landHit(a, v, dmg = DAMAGE) {", "    if (CHAPTER && a && a.conf && v && !isZombie(v)) { chConfHit(a, v, dmg); return; }   // c1088: 혼란 — 제 편을 쳤다")
after("{ v.missAt = clock; chMissPop(v); return; }   /* c595: 돌연변이 — 히드라 회피 */",
      "    let chGk = 1; if (CHAPTER && chGases.length && a && v && !chTzHit && (isZombie(a) || a.mad) && !isZombie(v) && !v.mad && (v.kind === 'citizen' || v.kind === 'drone' || (v.kind === 'obj' && v.car && (v.car.tank || v.car.cvy)))) { chGk = chGasK(v); if (chGk > 1) { dmg *= chGk; if (!v.dead && (v.kind !== 'citizen' || v.hp > 0)) chGasHitFx(v); } }   // c1088: 부패가스 — 가스 안의 적은 맞는 공격에 더 큰 피해 (감전 피해 빼고 · 산성 · 폭발은 여기를 안 지난다)")
sub("        landHit(a, c, (a === me ? CH_UPK.atk * ALLY_DAMAGE * (1 + 0.07 * up.arm) * (CHAPTER ? 3 : 1.3 * 1.3 * 2) : v.kind === 'citizen' ? dmg : zDamage(a))",
    "v.kind === 'citizen' ? dmg : zDamage(a))", "v.kind === 'citizen' ? dmg / chGk /* c1088: 가스 배수는 맞는 적마다 제 자리 값으로 다시 */ : zDamage(a))")

# ── 혼란 — 사람 · 로봇 · 진압 로봇 산탄 · 드론 ──
sub("    if (CHAPTER && chMadDr.length && c.police && c.state !== 'lured' && c.atkT <= 0 && !c.mad) {", "c.atkT <= 0 && !c.mad) {", "c.atkT <= 0 && !c.mad && !c.conf /* c1088 */) {")
sub("    if (c.military && c.state !== 'fight' && c.state !== 'evade' && c.state !== 'lured') moveShoot(c, dt, true);", "c.state !== 'lured') moveShoot(c, dt, true);", "c.state !== 'lured' && !c.conf /* c1088 */) moveShoot(c, dt, true);")
after("    if (c.state === 'lured') { luredStep(c, dt); return; }", "    if (CHAPTER && c.conf) { chConfStep(c, dt); return; }   // c1088: 혼란 — 좀비는 안 보고 제 편을 친다")
after("    const dmg = 25 * 1.05 * 0.95 /* c863 */ * 18 / 24.9375", "    if (CHAPTER && c.conf) chConfSg(c, ux, uz, R, cs, dmg);   // c1088: 혼란 — 부채꼴 안의 제 편")
sub("      if (!isZombie(t) || t.space !== c.space) continue;", "t.space !== c.space) continue;", "t.space !== c.space || (CHAPTER && c.conf) /* c1088: 혼란 중엔 우리 편은 안 맞는다 */) continue;")
before("      // 노릴 좀비 — 시야 안 가장 가까운 (나 포함, 건물 안 좀비는 벽에 가려 못 본다)", "      if (d.conf) { chConfDrone(d, dt); chDroneDraw(d, dt); continue; }   // c1088: 혼란 — 사람 · 로봇을 쏜다")

# ── 부패 좀비 — 감염되는 순간 판정 · 원거리 · 드론 · 변이 주사 제외 · 색 ──
rep("      makeZombie(t);\n", "      makeZombie(t); if (CHAPTER) chRotRoll(t);   // c1088: 가스 안에서 감염됐다 → 확률로 부패 좀비\n")
before("    if (hydraMe(z, c, dt)) { z.engaging = c; return; }", "    if (CHAPTER && z.rotten && !z.mut && chRotShot(z, c, dt)) { z.engaging = c; return; }   // c1088: 부패 좀비 — 사거리 안이면 가스를 쏜다")
sub("|| t || prey || adj;", "|| t || prey || adj;", "|| t || prey || adj || (CHAPTER && z.rotten && !z.mut && !z.space ? chRotDrone(z) : null) /* c1088: 부패 좀비 — 칠 사람이 없으면 드론 */;")
sub("        if (live) { landHit(p.z, p.t, p.dmg); chSpitHit(p.s.position.x, p.s.position.z, sV2.x, sV2.z); }", "chSpitHit(p.s.position.x, p.s.position.z, sV2.x, sV2.z); }", "(p.rot ? chRotHit : chSpitHit)(p.s.position.x, p.s.position.z, sV2.x, sV2.z); }   /* c1088: 부패 좀비 가스 */")
sub("      if ((p.dT -= dt) <= 0) { p.dT = 0.06; puff(p.s.position.x, p.s.position.y, p.s.position.z,", "p.rs && Math.random() < 0.5 ? 0xff3a3a : 0x8fe84a", "p.rot ? CH_GAS_COL[Math.floor(Math.random() * 3)] /* c1088 */ : p.rs && Math.random() < 0.5 ? 0xff3a3a : 0x8fe84a")
sub("    const al = nearAllies().filter((z) => !z.mutPerm && !z.mad);", "!z.mutPerm && !z.mad);", "!z.mutPerm && !z.mad && !z.rotten /* c1088: 부패 좀비는 변이 주사를 안 맞는다 */);")

# ── 체력 0 별 — 그리는 곳 ──
both("      const kind = b.state === 'lured' ? '$' : b.state === 'super' ? '!!' : b.state === 'alert' ? '?' :",
     "      if (CHAPTER && b.maxHp > 0 && b.hp <= 0 && !b.robot && !hide && !gauged) chDizzy(b);   // c1088: 체력이 0이 된 적 — 머리 위에 별이 뱅뱅",
     [("      const kind = b.state === 'lured' ? '$' :", "      const kind = CHAPTER && b.conf ? '' /* c1088: 혼란 중엔 빙빙 표시만 */ : b.state === 'lured' ? '$' :")])
sub("      b.icon.position.copy(b.foot).addScaledVector(UP, RADIUS * 2 + ICON_H * (big === 2 ? 1.1 : 0.6)", "(barUp ? 0.35 : 0) +", "(barUp ? 0.35 : 0) + (CHAPTER && b.dzF === chDzFrame ? 0.34 : 0) /* c1088: 별 위로 */ +")
before("    if (me.aim) { me.aim.mesh.add(aimRing); aimRing.visible = true; }", "    if (CHAPTER) chDizzySweep();   // c1088")

pathlib.Path('c1088_patch.py').write_text('C1088_R = ' + repr(R) + '\n')
