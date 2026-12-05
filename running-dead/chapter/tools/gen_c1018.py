import pathlib, re
s = pathlib.Path('c1017.mjs').read_text()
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
def after(anchor, new): L = line(anchor); rep(L, L + '\n' + new)

# ══ c1018: 새 무기 — 분노 바이러스 (fury · 사용 무기 · 빨강) ══
# 저장 · 강화제 · 무기 목록
rep("o.enh = Object.assign({ awaken: 0, mutate: 0, taser: 0, cash: 0, bomb: 0 }, o.enh || {});", "o.enh = Object.assign({ awaken: 0, mutate: 0, taser: 0, cash: 0, bomb: 0, fury: 0 /* c1018 */ }, o.enh || {});")
rep("const CH_ENH_K = ['awaken', 'mutate', 'taser', 'cash', 'bomb'];", "const CH_ENH_K = ['awaken', 'mutate', 'taser', 'cash', 'bomb', 'fury'];   /* c1018: 분노 바이러스 */")
after("    bomb:   { nm: '폭발 가루'", "    fury:   { nm: '바이러스 원액', wp: '분노 바이러스', col: '#ff2b3b', hi: '#ffb0b6', hex: 0xff2b3b,   /* c1018: 빨강 */ box: ['#e0313f', '#9c1622', '#ffc2c7'], bits: [0xe0313f, 0x9c1622, 0xffffff, 0x3a3f47] },")
rep("const CH_WP_K = ['taser', 'cash', 'bomb', 'mutate', 'awaken']", "const CH_WP_K = ['taser', 'cash', 'bomb', 'mutate', 'awaken', 'fury' /* c1018 */]")
FURY_SVG = ('<path d="M12 1.8v3.4M12 18.8v3.4M1.8 12h3.4M18.8 12h3.4M4.8 4.8l2.4 2.4M16.8 16.8l2.4 2.4M4.8 19.2l2.4-2.4M16.8 7.2l2.4-2.4" fill="none" stroke="#ff3b3b" stroke-width="2"/>'
            '<circle cx="12" cy="1.8" r="1.4" fill="#ff3b3b"/><circle cx="12" cy="22.2" r="1.4" fill="#ff3b3b"/><circle cx="1.8" cy="12" r="1.4" fill="#ff3b3b"/><circle cx="22.2" cy="12" r="1.4" fill="#ff3b3b"/>'
            '<circle cx="4.8" cy="4.8" r="1.3" fill="#ff3b3b"/><circle cx="19.2" cy="19.2" r="1.3" fill="#ff3b3b"/><circle cx="4.8" cy="19.2" r="1.3" fill="#ff3b3b"/><circle cx="19.2" cy="4.8" r="1.3" fill="#ff3b3b"/>'
            '<circle cx="12" cy="12" r="7" fill="#d81b2a"/><circle cx="9.6" cy="10.2" r="1.8" fill="#6e0710"/><circle cx="14.6" cy="13.8" r="1.5" fill="#6e0710"/><circle cx="10.8" cy="15" r="0.9" fill="#6e0710"/><circle cx="14" cy="8.8" r="1" fill="#ffb3b8"/>')
after("    bomb: '<rect x=\"4\" y=\"9\" width=\"16\" height=\"11\"", "    fury: '" + FURY_SVG + "',   // c1018: 분노 바이러스 — 빨간 바이러스")
rep("const CH_EU_TABS = ['cash', 'taser', 'bomb', 'awaken', 'mutate'];", "const CH_EU_TABS = ['cash', 'taser', 'bomb', 'awaken', 'mutate', 'fury' /* c1018 */];")
rep("    mutate: chEu4('mutate'), awaken: chEu4('awaken'),\n  };", "    mutate: chEu4('mutate'), awaken: chEu4('awaken'),\n    fury: [{ id: 'fury_cd', nm: '쿨타임' }, { id: 'fury_dur', nm: '지속시간' }, { id: 'fury_ls', nm: '흡혈' }, { id: 'fury_crit', nm: '치명타' }],   /* c1018 */\n  };")
sub("const de = D.k === 'wpn' ?", "['cash', 'taser', 'bomb', 'awaken', 'mutate']", "['cash', 'taser', 'bomb', 'awaken', 'mutate', 'fury']")
rep("wpn: { ds: '5종류의 무기를", "wpn: { ds: '6종류의 무기를")
rep("      awaken: inj4('내가'), mutate: inj4('동료가'),\n", "      awaken: inj4('내가'), mutate: inj4('동료가'),\n"
    "      fury: [{ ds: '분노 바이러스를 더 자주 쓸 수 있습니다.', v: (L) => `쿨타임 -${5 * L}%` },   /* c1018 */\n"
    "        { ds: '분노가 더 오래갑니다.', v: (L) => `지속 ${3 + L}초` },\n"
    "        { ds: '분노 중에 인간과 기계를 때리면 체력을 회복합니다.', v: (L) => L ? `한 대마다 최대 체력의 ${chEuF(0.5 + 1.5 * (L - 1) / 9)}%` : '흡혈 없음' },\n"
    "        { ds: '분노 중의 공격이 확률로 2배 피해를 줍니다.', v: (L) => L ? `치명타 ${chEuF(5 + 15 * (L - 1) / 9)}%` : '치명타 없음' }],\n")
sub("const CH_WP_BASE = {", "awaken: '판 안: 강화하면 최대 각성 시간 증가' };", "awaken: '판 안: 강화하면 최대 각성 시간 증가', fury: '판 안: 공격 · 이동 속도 1.5배 → 2.5배' };")

# 판 안 — 아이콘 · 아이템 · 목록
after("    bomb: svgI(CH_WPN_SVG.bomb),", "    fury: svgI(CH_WPN_SVG.fury),   // c1018")
after("    bomb: { max: 1, reload: 40, icon: IC.bomb, name: '산성 자폭 스위치',", "    fury: { max: 1, reload: 48, icon: IC.fury, name: '분노 바이러스', col: '#ff3030' },   // c1018: 나 혼자 — 공격 속도 · 이동 속도 1.5~2.5배 (쿨타임 = 자폭 + 10초)")
sub("const itemReload = (k) =>", "(k === 'bomb' ? 40 * 1.15 * 1.1 * 0.75", "(k === 'fury' ? chFuryCd() : k === 'bomb' ? 40 * 1.15 * 1.1 * 0.75")
sub("const chLvMax = (k) =>", "k === 'mutate' || k === 'awaken' ?", "k === 'mutate' || k === 'awaken' || k === 'fury' ?")
sub("const CH_ITEMS = ['bomb', 'mutate', 'taser', 'awaken', 'cash',", "const CH_ITEMS = ['bomb', 'mutate', 'taser', 'awaken', 'cash',", "const CH_ITEMS = ['bomb', 'mutate', 'taser', 'awaken', 'cash', 'fury' /* c1018 */,")
rep("CH_WPN5 = ['bomb', 'mutate', 'taser', 'awaken', 'cash'];", "CH_WPN5 = ['bomb', 'mutate', 'taser', 'awaken', 'cash', 'fury'];")
rep("for (const k of ['taser', 'cash', 'bomb', 'mutate', 'awaken']) { if (CH_STAT[k])", "for (const k of ['taser', 'cash', 'bomb', 'mutate', 'awaken', 'fury']) { if (CH_STAT[k])")
rep("const CH_ET_W = ['taser', 'bomb', 'cash', 'mutate', 'awaken'];", "const CH_ET_W = ['taser', 'bomb', 'cash', 'mutate', 'awaken', 'fury'];")
sub("    bomb: ['범위', (n) =>", "    bomb: ['범위',", "    fury: ['속도', (n) => `×${chEuF(chFuryK(n))}`],   /* c1018 */ bomb: ['범위',")
sub("bomb: '동료 하나가 자폭', mutate: '동료 하나를 변이'", "bomb: '동료 하나가 자폭',", "fury: '내 공격·이동 속도 증가', bomb: '동료 하나가 자폭',")
after("      mutate: ['동료 하나를 변이시킵니다.', '동료 하나가 일정 시간 변이합니다.'",
      "      fury: ['내가 분노합니다.', '잠시 동안 붉은 기운을 뿜으며 내 공격 속도와 이동 속도가 빨라집니다.', '잠시 동안 붉은 기운을 뿜으며 내 공격 속도와 이동 속도가 빨라집니다. 덩치 · 히드라로 변해 있어도 그대로 적용됩니다. 동료는 빨라지지 않습니다.', (n) => `공격·이동 속도 ×${chEuF(chFuryK(n))} · ${chEuF(chFuryDur())}초 · 쿨타임 ${Math.round(chFuryCd())}초`],   /* c1018 */")

# 사용 · 쿨타임 게이지
rep("    if (kind === 'mutate' || kind === 'bomb') {   // v275:", "    if (kind === 'fury') { if (chFuryT > 0) { toast('이미 분노 중입니다'); return; } chFuryOn(); it.ammo--; refreshItems(); return; }   // c1018: 분노 바이러스\n    if (kind === 'mutate' || kind === 'bomb') {   // v275:")
rep("      it.el.classList.toggle('empty', it.ammo <= 0);\n", "      it.el.classList.toggle('empty', it.ammo <= 0);\n      if (it.kind === 'fury' && chFuryT > 0) { it.el.style.setProperty('--p', Math.round(chFuryT / chFuryD * 100)); it.el.classList.remove('empty'); }   // c1018: 분노 중 = 남은 시간만큼 게이지\n")
rep("      if (it.off) continue;                   // c21: 꺼진 도구는 멈춰 있다\n", "      if (it.off) continue;                   // c21: 꺼진 도구는 멈춰 있다\n      if (it.kind === 'fury' && chFuryT > 0) { it.t = 0; continue; }   // c1018: 분노가 끝나야 쿨타임이 돈다\n")
rep("  function tickItems(dt) {\n", "  function tickItems(dt) {\n    if (CHAPTER) chFuryTick(dt);   // c1018\n")

# 공격 속도 (나 · 덩치 · 히드라 모두 같은 공격 타이머) · 이동 속도
sub("if (z.knockT > 0) { if (z.bombing) chBombIcon(z);", "z.atkT -= dt * (z.rage ? 1 + rageK() : 1);", "z.atkT -= dt * (z.rage ? 1 + rageK() : 1) * (z === me && chFuryT > 0 ? chFuryK() : 1);")
sub("if (z.atkT > 0) { const r = dt * (z.rage ? 1 + rageK() : 1); z.atkT -= r;", "const r = dt * (z.rage ? 1 + rageK() : 1);", "const r = dt * (z.rage ? 1 + rageK() : 1) * (z === me && chFuryT > 0 ? chFuryK() : 1);   /* c1018: 분노 바이러스 */")
sub("if (!b.fixed && !b.sleep) { const gk =", "* chDownK(b) * chSlowK(b);", "* chDownK(b) * chSlowK(b) * (CHAPTER && b === me && chFuryT > 0 ? chFuryK() : 1);   /* c1018: 분노 — 이동 속도 */")

# 흡혈 · 치명타 — 분노 중 · 내가 직접 때린 한 대만 (덩치 범위 공격은 맞은 그 대상만 · 히드라 토사물 포함) · 인간과 기계 (건물 · 사물 · 차는 아님)
after("chTrait('leech') && me.hp > 0) me.hp = Math.min(me.maxHp, me.hp + me.maxHp * 0.0005",
      "    if (CHAPTER && a === me && chFuryT > 0 && !a.splashing && !chTzHit && v && (v.kind === 'citizen' || v.kind === 'drone') && !v.dead && v.hp > 0) {   // c1018: 분노 — 흡혈 · 치명타\n"
      "      const pc = chEuNew('fury_crit', 0.05, 0.20); if (pc && Math.random() < pc) { dmg *= 2; chCritFx(v); }\n"
      "      const ls = chEuNew('fury_ls', 0.005, 0.02); if (ls && me.hp > 0) me.hp = Math.min(me.maxHp, me.hp + me.maxHp * ls);\n"
      "    }")

# 분노 본체 — 상태 · 효과
rep("  function chMissPop(v) {   // c595:",
    "  // ── c1018: 분노 바이러스 — 나 혼자 · 공격 속도와 이동 속도 1.5배(처음) ~ 2.5배(판 안 10단계) · 지속 3초 + 강화 1초씩 · 쿨타임 = 자폭 스위치 + 10초 (강화하면 10단계에 절반) ──\n"
    "  let chFuryT = 0, chFuryD = 3, chFuryPf = 0;\n"
    "  const chFuryK = (n = lv('fury')) => 1.5 + 0.1 * Math.max(0, Math.min(10, n));\n"
    "  const chFuryDur = () => 3 + chEu('fury_dur');\n"
    "  const chFuryCd = () => (40 * 1.15 * 1.1 * 0.75 + 10) * (1 - 0.05 * chEu('fury_cd'));\n"
    "  const chFuryTex = (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d'), gd = g.createRadialGradient(64, 64, 0, 64, 64, 64);\n"
    "    gd.addColorStop(0, 'rgba(255,20,20,0)'); gd.addColorStop(0.34, 'rgba(255,20,20,0)'); gd.addColorStop(0.42, 'rgba(255,40,30,1)'); gd.addColorStop(0.6, 'rgba(230,10,10,0.7)'); gd.addColorStop(0.82, 'rgba(200,0,0,0.25)'); gd.addColorStop(1, 'rgba(200,0,0,0)'); g.fillStyle = gd; g.fillRect(0, 0, 128, 128); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; })();\n"
    "  const chCritTex = (() => { const cv = document.createElement('canvas'); cv.width = 300; cv.height = 80; const g = cv.getContext('2d'); g.font = 'italic 900 52px system-ui, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineWidth = 10; g.strokeStyle = 'rgba(40,0,0,0.9)'; g.strokeText('CRITICAL', 150, 42); g.fillStyle = '#ff2a2a'; g.fillText('CRITICAL', 150, 42); const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t; })();\n"
    "  function chFuryGlow(on) {                    // 몸 둘레 빨간 아우라 (몸에 붙어 덩치가 되면 같이 커진다)\n"
    "    if (me.furyGlow) { me.mesh.remove(me.furyGlow); me.furyGlow.geometry.dispose(); me.furyGlow.material.dispose(); me.furyGlow = null; }\n"
    "    if (!on) return;\n"
    "    const m = new THREE.Mesh(new THREE.PlaneGeometry(RADIUS * 5.4, RADIUS * 5.4), new THREE.MeshBasicMaterial({ map: chFuryTex, transparent: true, depthTest: false, depthWrite: false }));\n"
    "    m.position.z = -0.002; m.renderOrder = (me.mesh.renderOrder || 0) - 0.05; me.mesh.add(m); me.furyGlow = m;\n"
    "  }\n"
    "  function chFuryOn() {\n"
    "    chFuryD = chFuryDur(); chFuryT = chFuryD; chFuryPf = 0; chFuryGlow(true);\n"
    "    const f = puffA(me.foot.x, 0.8, me.foot.z, 0xff2020, 0.6, 3.4, 0.45, 0, 0, 0, 0.9); f.s.material.map = flashTex; f.s.renderOrder = UI_ME - 1;\n"
    "  }\n"
    "  function chFuryTick(dt) {\n"
    "    if (chFuryT <= 0) return;\n"
    "    if (!me || !isZombie(me) || me.hp <= 0) { chFuryT = 0; chFuryGlow(false); return; }\n"
    "    if ((chFuryT -= dt) <= 0) { chFuryT = 0; chFuryGlow(false); return; }\n"
    "    if (!me.furyGlow) chFuryGlow(true);\n"
    "    const p = 0.5 + 0.5 * Math.sin(clock * 10); me.furyGlow.material.opacity = 0.75 + 0.25 * p; me.furyGlow.scale.setScalar(1 + 0.12 * p);\n"
    "    if ((chFuryPf -= dt) <= 0) { chFuryPf = 0.045; const a = Math.random() * 6.283, r = RADIUS * (me.mesh.scale.x || 1) * rand(0.8, 1.15), c = Math.cos(a), sn = Math.sin(a);   // 뿜어져 나오는 붉은 기운\n"
    "      const q = puff(me.foot.x + c * r, 0.5, me.foot.z + sn * r, Math.random() < 0.5 ? 0xff1a1a : 0xc80a0a, 0.5, 0.1, 0.5, c * 1.2, 1.4, sn * 1.2, 1); q.s.renderOrder = UI_ME - 0.5; }\n"
    "  }\n"
    "  function chCritFx(v) {                       // 치명타 — 빨간 섬광 · 파편 · CRITICAL\n"
    "    const x = v.foot ? v.foot.x : v.x, z = v.foot ? v.foot.z : v.z;\n"
    "    const f = puff(x, 0.9, z, 0xff0d0d, 0.5, 2.6, 0.38, 0, 0, 0, 0.95); f.s.material.map = flashTex; f.peak = true; f.s.renderOrder = UI_ME + 5;   // 진한 빨강 원 (가산 아님 — 밝은 바닥에서도 빨갛게)\n"
    "    const f2 = puffA(x, 0.9, z, 0xff3a1a, 0.3, 1.3, 0.2, 0, 0, 0, 1); f2.s.material.map = flashTex; f2.peak = true; f2.s.renderOrder = UI_ME + 6;\n"
    "    for (let i = 0; i < 8; i++) { const a = Math.random() * 6.283, sp = rand(3, 5.5); const q = puff(x, 0.9, z, 0xe00000, 0.36, 0.06, 0.38, Math.cos(a) * sp, rand(0.5, 1.5), Math.sin(a) * sp, 1); q.peak = true; q.s.renderOrder = UI_ME + 5; }\n"
    "    const t = puff(x, 1.6, z, 0xffffff, 0.5, 0.5, 0.7, 0, 1.1, 0, 1); t.s.material.map = chCritTex; t.s.scale.set(2.6, 0.7, 1); t.fixedScale = true; t.late = true; t.s.renderOrder = UI_ME + 92;\n"
    "  }\n"
    "  function chMissPop(v) {   // c595:")
# 새 판 시작 — 분노 끔
rep("reviveT = 0; chRevN = 0; chInvT = 0;", "reviveT = 0; chRevN = 0; chInvT = 0; chFuryT = 0;")

# 강화제 — 바이러스 수송차 (빨강) · 군사시설 박스 반은 바이러스 원액 · 그 밖은 랜덤에 섞인다
after("    xtaser:  { name: '배터리 수송차',", "    xfury:   { name: '바이러스 수송차', kl: 1.3, kw: 1.3, hp: 1.3, mass: 1.4, col: [0xb3141e] },   // c1018: 연구소 바이러스를 싣고 다닌다 — 빨강")
sub("if (type !== 'moto') rr(2, 4, 252, 120,", "|| type === 'xtaser' ? 10 : 24", "|| type === 'xtaser' || type === 'xfury' ? 10 : 24")
rep("    } else if (type === 'xbomb' || type === 'xcash' || type === 'xtaser') {",
    "    } else if (type === 'xfury') {   // c1018: 바이러스 수송차 — 짙은 빨강 장갑 몸통 · 지붕 한가운데 생물재해 표식\n"
    "      rr(6, 8, 244, 112, 8, mix(col, 0)); g.fillStyle = mix(col, -0.42); g.fillRect(8, 14, 240, 6); g.fillRect(8, 108, 240, 6);\n"
    "      rr(20, 26, 156, 76, 6, mix(col, 0.14)); g.fillStyle = '#17191d'; g.fillRect(26, 26, 10, 76); g.fillRect(160, 26, 10, 76);\n"
    "      { const cx = 98, cy = 64; g.fillStyle = '#17191d'; g.beginPath(); g.arc(cx, cy, 31, 0, 6.283); g.fill(); g.fillStyle = '#ff4a4a'; for (let i = 0; i < 3; i++) { const a = -Math.PI / 2 + i * 2.094; g.beginPath(); g.arc(cx + Math.cos(a) * 13, cy + Math.sin(a) * 13, 11, 0, 6.283); g.fill(); } g.fillStyle = '#17191d'; g.beginPath(); g.arc(cx, cy, 6, 0, 6.283); g.fill(); }\n"
    "      rr(196, 22, 36, 84, 6, GL); rr(202, 30, 12, 68, 3, mix(col, 0.1)); g.fillStyle = '#ff4a4a'; g.fillRect(182, 54, 8, 20); lamps(16, 92);\n"
    "    } else if (type === 'xbomb' || type === 'xcash' || type === 'xtaser') {")
sub("const CH_LOOT_WHO = {", "bomb: () => ['soldier', 'attacker'] };", "bomb: () => ['soldier', 'attacker'], fury: () => ['soldier', ''] /* c1018: 군인 호위 */ };")
sub("const CH_EB_LM = {", "army: () => 'bomb',", "army: () => (Math.random() < 0.5 ? 'bomb' : 'fury') /* c1018: 군사시설 = 폭발 가루 · 바이러스 원액 반반 */,")
sub("nA = Bs.filter((B) => B.type === 'army').length,", "pBat = nA + nP ? nA / (nA + nP) : 0.5;", "pBat = nA + nP ? nA / 2 / (nA / 2 + nP) : 0.5;   /* c1018: 군부대 폭발 가루가 반으로 */")
rep("sup: { awaken: 0, mutate: 0, taser: 0, cash: 0, bomb: 0 }, broke: 0 };", "sup: Object.fromEntries(CH_ENH_K.map((k) => [k, 0])), broke: 0 };")
rep("const chRunEnh = { awaken: 0, mutate: 0, taser: 0, cash: 0, bomb: 0 }", "const chRunEnh = { awaken: 0, mutate: 0, taser: 0, cash: 0, bomb: 0, fury: 0 }")
rep("const chEnhShow = { awaken: 0, mutate: 0, taser: 0, cash: 0, bomb: 0 };", "const chEnhShow = { awaken: 0, mutate: 0, taser: 0, cash: 0, bomb: 0, fury: 0 };")

pathlib.Path('c1018_patch.py').write_text('C1018_R = ' + repr(R) + '\n')
print(len(R))
