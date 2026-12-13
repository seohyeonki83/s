import pathlib
s = pathlib.Path('c1319.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
import json as _j
# ── c1320: 한계 도전 맵 — 작은 맵 틀에 건물 · 사물 · 사람 자리를 다 비우고, 바깥 순환도로는 원 밖으로 ──
_line = [l for l in s.split('\n') if l.startswith('  const CH_MAP = CH_BASE ?')][0]
_s = _line[_line.index(': CH_SMALL ? ') + len(': CH_SMALL ? '):]
_d = 0
for _i, _c in enumerate(_s):
    if _c == '{': _d += 1
    elif _c == '}':
        _d -= 1
        if _d == 0: break
_m = _j.loads(_s[:_i + 1])
LR = 36.4          # 큰 단락(51 × 81.6) 넓이와 같은 원의 반지름
Z = LR + 6         # 네모 구역 (순환도로가 원 밖에 오게)
_m.update({"seed": 1, "mm": {"x0": -Z - 6, "z0": -Z - 6, "x1": Z + 6, "z1": Z + 6}, "zones": [[-Z, -Z, Z, Z]],
           "roads": [[-Z, -Z, Z, -Z + 4.5], [-Z, Z - 4.5, Z, Z], [-Z, -Z, -Z + 4.5, Z], [Z - 4.5, -Z, Z, Z]], "ave": [{"V": None, "H": None}],
           "net": [{"nodes": [[-Z + 2.25, -Z + 2.25], [Z - 2.25, -Z + 2.25], [Z - 2.25, Z - 2.25], [-Z + 2.25, Z - 2.25]], "edges": [[0, 1, 2.25, 1.125], [1, 2, 2.25, 1.125], [2, 3, 2.25, 1.125], [3, 0, 2.25, 1.125]]}],
           "start": [0, 0], "b": [], "lots": [], "areas": [], "props": [], "spots": [], "fuel": []})
_m["cross"]["ends"] = []
LIMMAP = _j.dumps(_m, separators=(',', ':'), ensure_ascii=False)
rep("  let CH_STG = +window.__stg || 2, CH_DIF = window.__dif || 'h';", "  let CH_STG = +window.__stg || 2, CH_DIF = window.__dif || 'h', CH_LIM = !!window.__lim;   /* c1320: 한계 도전 */")
rep("    if (!CH_SV.tut || nm === 'rd-run:t') { res('t'); return; }", "    if (!CH_SV.tut || nm === 'rd-run:t') { res('t'); return; }\n    if (nm === 'rd-lim') { CH_LIM = true; CH_STG = 1; CH_DIF = 'e'; res('m'); return; }   /* c1320: 한계 도전 '다시 도전' */")
rep("  const CH_MAP = CH_BASE ?", "  const CH_MAP = CH_LIM ? " + LIMMAP + " /* c1320: 한계 도전 — 건물 없는 맵 (원은 따로) */ : CH_BASE ?")

# ── 세팅 포인트 (처음 10 · 레벨 보상 3레벨마다 +3) ──
rep("  const CH_LV_RW = 3;\n", "  const CH_LV_RW = 3;\n" + r'''  const CH_LIM_W = ['taser', 'cash', 'bomb', 'mutate', 'awaken', 'fury', 'gas'];   /* c1320: 한계 도전 세팅 — 무기 7 · 가방 · 장비 13 · 동료 */
  const chLimMax = (k) => CH_LIM_W.includes(k) ? 9 /* 얻기 + 강화 8 */ : k === 'hyd' || k === 'arm' || k === 'ally' ? 1e9 : 4 /* 얻기 + 강화 3 */;
  const chLimCost = (k) => CH_LIM_W.includes(k) || k === 'bag' ? 3 : k === 'hyd' || k === 'arm' ? 5 : 2;   /* 동료는 5마리에 2 */
  const chLimSv = () => { const L = CH_SV.lim = CH_SV.lim || {}; if (!L.s) L.s = {}; L.best = L.best || 0; return L; };
  const chLimPts = () => 10 + 3 * Math.floor((CH_SV.lvR || 0) / CH_LV_RW);   /* 처음 10 · 받은 레벨 보상마다 +3 (쓰는 게 아니라 나눠 두는 것) */
  const chLimUsed = () => Object.entries(chLimSv().s).reduce((n, [k, v]) => n + (v || 0) * chLimCost(k), 0);
  const chLimCap = () => 1 + (chLimSv().s.bag || 0);   /* 무기 칸 — 판 안과 같다 (처음 1 · 가방 하나마다 +1) */
  const chLimWN = () => CH_LIM_W.filter((k) => (chLimSv().s[k] || 0) > 0).length;
  const CH_SP_I = (w = 18) => `<svg viewBox="0 0 24 24" width="${w}" height="${w}" style="vertical-align:-3px;flex:none"><rect x="2.5" y="2.5" width="19" height="19" rx="5" fill="#0f3a35" stroke="#4fe0c0" stroke-width="2"/><path d="M6.5 8h11M6.5 12h11M6.5 16h11" stroke="#4fe0c0" stroke-width="1.8" stroke-linecap="round"/><circle cx="10" cy="8" r="2" fill="#d6fff4"/><circle cx="14.5" cy="12" r="2" fill="#d6fff4"/><circle cx="9" cy="16" r="2" fill="#d6fff4"/></svg>`;   /* 세팅 포인트 — 슬라이더 세 줄 */
''')
rep("const chLvRw = (L) => { if (L <= 60) return chLvRw60(L); return chLvRwOld(L); };", "const chLvRw = (L) => Object.assign({}, L <= 60 ? chLvRw60(L) : chLvRwOld(L), { sp: 3 });   /* c1320: 레벨 보상마다 세팅 포인트 +3 */")
rep("return [rw.gem && [CH_GEM_I(s), rw.gem], rw.genes && [CH_GENE_I(s), rw.genes], rw.enh && [chEnhImg('taser', s), rw.enh], rw.card && [chCardI", "return [rw.sp && [CH_SP_I(s), rw.sp] /* c1320 */, rw.gem && [CH_GEM_I(s), rw.gem], rw.genes && [CH_GENE_I(s), rw.genes], rw.enh && [chEnhImg('taser', s), rw.enh], rw.card && [chCardI")
rep("      chSave(); return L; };", "      if (rw.sp) L.push([CH_SP_I(30), rw.sp, 'sp']);   /* c1320: 세팅 포인트 (저장할 것 없음 — 받은 레벨 보상 수로 센다) */\n      chSave(); return L; };")
rep("DST = { gem: '.top .gmw', genes: '.top .gnw', enh: '.bt .ehb', card: '.bt .eqb' }", "DST = { gem: '.top .gmw', genes: '.top .gnw', enh: '.bt .ehb', card: '.bt .eqb', sp: '.gof .lim' /* c1320 */ }")

# ── 시작하기 옆 [한계 도전] + 세팅 창 ──
rep("${chLockWhy(n, d)}</button>`) + `</div>`;   /* c1041: 소탕 버튼 */", "${chLockWhy(n, d)}</button>`) + `<button class=\"lim\" data-lim=\"1\">한계<br>도전</button></div>`;   /* c1320: 한계 도전 */   /* c1041: 소탕 버튼 */")
rep("#outg .gor .go{flex:1;min-width:0;margin:0}", "#outg .gor .go{flex:1;min-width:0;margin:0}" + r"""#outg .gor .lim{flex:0 0 19%;min-width:0;padding:0;border:0;border-radius:16px;background:linear-gradient(#ff6b6b,#c62828);box-shadow:0 4px 0 #6d1010,0 8px 18px rgba(0,0,0,.55);color:#fff;font:900 14px/1.15 system-ui}#outg .lmo{position:fixed;inset:0;z-index:60;background:rgba(6,9,14,.97);display:flex;flex-direction:column;color:#e8ecf2;font:800 14px system-ui}#outg .lmo .lh{flex:none;padding:calc(12px + env(safe-area-inset-top,0px)) 16px 8px;display:flex;align-items:center;gap:8px}#outg .lmo .lh .t{font:900 20px system-ui;flex:1}#outg .lmo .lh .x{width:36px;height:36px;padding:0;border-radius:50%;border:0;background:#2a3140;color:#fff;font:900 17px system-ui}#outg .lmo .lp{flex:none;margin:0 16px 4px;padding:9px 12px;border-radius:14px;background:#10302c;display:flex;align-items:center;gap:7px;font:900 15px system-ui}#outg .lmo .lp b{color:#4fe0c0;font-size:21px}#outg .lmo .lp .rs{margin-left:auto;padding:7px 12px;border-radius:10px;border:0;background:#3a4250;color:#fff;font:900 13px system-ui}#outg .lmo .ls{flex:1;min-height:0;overflow-y:auto;padding:0 16px 10px}#outg .lmo .lg{margin:12px 2px 6px;font:900 13px system-ui;color:#ffd34d;display:flex;justify-content:space-between}#outg .lmo .lg small{color:#c9d3e0;font:800 12px system-ui}#outg .lmo .lr{display:flex;align-items:center;gap:7px;padding:5px 7px;margin-bottom:5px;border-radius:12px;background:#171d27}#outg .lmo .lr.on{background:#1d2b3c}#outg .lmo .li{width:30px;height:30px;flex:none;display:flex;align-items:center;justify-content:center}#outg .lmo .ln{flex:1;min-width:0;display:flex;flex-direction:column;gap:2px;white-space:nowrap;overflow:hidden}#outg .lmo .ln small{font:800 12px system-ui;color:#8fa0b8}#outg .lmo .lr.on .ln small{color:#ffd34d}#outg .lmo .lc{font:900 12px system-ui;color:#4fe0c0;white-space:nowrap}#outg .lmo .lr button{width:34px;height:34px;flex:none;border-radius:10px;border:0;background:#2f6fd6;color:#fff;font:900 20px/1 system-ui;padding:0;touch-action:manipulation}#outg .lmo .lr button.m{background:#4a5263}#outg .lmo .lr button:disabled{opacity:.28}#outg .lmo .lr .v{min-width:26px;text-align:center;font:900 16px system-ui}#outg .lmo .lf{flex:none;padding:10px 16px calc(14px + env(safe-area-inset-bottom,0px));border-top:1px solid #222a36}#outg .lmo .lf .bs{font:800 13px system-ui;color:#c9d3e0;text-align:center;margin-bottom:8px}#outg .lmo .lf .gs{width:100%;padding:15px 0;border:0;border-radius:16px;background:linear-gradient(#ff6b6b,#c62828);box-shadow:0 4px 0 #6d1010;font:900 19px system-ui;color:#fff}""")
rep("if (b && b.dataset.swi) { swInfo(); return; } if (b && !b.disabled && b.dataset.sw) { swAsk(); /* c1238: 확인창부터 */ return; } if (!b || b.disabled || !b.dataset.go) return;", "if (b && b.dataset.lim) { limOpen(); return; }   /* c1320 */ if (b && b.dataset.swi) { swInfo(); return; } if (b && !b.disabled && b.dataset.sw) { swAsk(); /* c1238: 확인창부터 */ return; } if (!b || b.disabled || !b.dataset.go) return;")
rep("    const stagePanel = () => { const P = ov.querySelector('.pn');", r'''    const limOpen = () => {   /* c1320: 한계 도전 세팅 — 넣고 빼기 (빼면 포인트가 돌아온다) · 한 번 해 두면 다음에도 그대로 */
      const o = document.createElement('div'); o.className = 'lmo'; ov.appendChild(o);
      const LS = chLimSv(), S = LS.s, isW = (k) => CH_LIM_W.includes(k), isU = (k) => k === 'ally' || k === 'hyd' || k === 'arm';
      const NM = (k) => k === 'ally' ? '동료 좀비' : k === 'hyd' ? '히드라 좀비' : k === 'arm' ? '덩치 좀비' : isW(k) ? CH_ENH[k].wp : (CH_GEAR.find((q) => q[0] === k) || [k, k])[1];
      const IC = (k) => isU(k) ? `<svg viewBox="0 0 24 24" width="26" height="26"><circle cx="12" cy="12" r="${k === 'arm' ? 10.5 : 8}" fill="${k === 'hyd' ? '#4f9a5f' : '#3b714e'}" stroke="#14261b" stroke-width="1.6"/>${k === 'hyd' ? '<circle cx="12" cy="12" r="3.3" fill="#b6f05a"/>' : k === 'ally' ? '<text x="12" y="15.6" text-anchor="middle" font-size="10" font-weight="900" fill="#fff" font-family="system-ui">5</text>' : ''}</svg>` : isW(k) ? chWpnI(k, 26) : `<svg viewBox="0 0 24 24" width="26" height="26">${(CH_GEAR.find((q) => q[0] === k) || [0, 0, ''])[2]}</svg>`;
      const ST = (k, n) => k === 'ally' ? (n ? `${n * 5}마리 데리고 시작` : '5마리씩') : isU(k) ? (n ? `${n}마리 데리고 시작` : '1마리씩') : !n ? '없음' : n === 1 ? '획득' : isW(k) ? `강화 ${n - 1} / 8` : n >= 4 ? 'MAX' : '★'.repeat(n - 1);
      const can = (k, d) => { const n = S[k] || 0;
        if (d > 0) return n < chLimMax(k) && chLimUsed() + chLimCost(k) <= chLimPts() && !(isW(k) && !n && chLimWN() >= chLimCap());
        return n > 0 && !(k === 'bag' && chLimCap() - 1 < chLimWN()); };   // 가방을 빼서 무기 칸이 모자라면 못 뺀다
      const row = (k) => { const n = S[k] || 0; return `<div class="lr${n ? ' on' : ''}"><span class="li">${IC(k)}</span><span class="ln">${NM(k)}<small>${ST(k, n)}</small></span><span class="lc">${chLimCost(k)}P</span><button class="m" data-lk="${k}" data-ld="-1" ${can(k, -1) ? '' : 'disabled'}>−</button><span class="v">${k === 'ally' ? n * 5 : n}</span><button data-lk="${k}" data-ld="1" ${can(k, 1) ? '' : 'disabled'}>+</button></div>`; };
      const draw = () => { const sc = o.querySelector('.ls'), top = sc ? sc.scrollTop : 0, G = CH_GEAR.map((q) => q[0]).filter((k) => k !== 'bag');
        o.innerHTML = `<div class="lh"><div class="t">한계 도전 세팅</div><button class="x" data-lx="1">✕</button></div>` +
          `<div class="lp">${CH_SP_I(22)}세팅 포인트 <b>${chLimPts() - chLimUsed()}</b><span style="color:#8fa0b8;font-size:13px">/ ${chLimPts()}</span><button class="rs" data-lr="1">초기화</button></div>` +
          `<div class="ls"><div class="lg"><span>동료</span></div>${['ally', 'hyd', 'arm'].map(row).join('')}` +
          `<div class="lg"><span>무기</span><small>무기 칸 ${chLimWN()} / ${chLimCap()}</small></div>${CH_LIM_W.map(row).join('')}` +
          `<div class="lg"><span>가방</span><small>하나마다 무기 칸 +1</small></div>${row('bag')}` +
          `<div class="lg"><span>장비</span></div>${G.map(row).join('')}</div>` +
          `<div class="lf"><div class="bs">최고 기록 · 웨이브 ${LS.best}</div><button class="gs" data-lgo="1">도전 시작 · 웨이브 ${LS.best + 1}부터</button></div>`;
        const s2 = o.querySelector('.ls'); if (s2) s2.scrollTop = top; };
      o.onclick = (e) => { const b = e.target.closest('button'); if (!b || b.disabled) return;
        if (b.dataset.lx) { chSave(); o.remove(); return; }
        if (b.dataset.lr) { for (const k of Object.keys(S)) delete S[k]; chSave(); draw(); return; }
        if (b.dataset.lk) { const k = b.dataset.lk, d = +b.dataset.ld; if (!can(k, d)) return; S[k] = (S[k] || 0) + d; if (!S[k]) delete S[k]; chSave(); draw(); return; }
        if (b.dataset.lgo) { CH_UPK.hp = 1 + CH_UP_K * chUpLv('hp'); CH_UPK.ahp = 1 + CH_UP_K * chUpLv('ahp'); CH_UPK.atk = 1 + CH_UP_K * chUpLv('atk'); CH_LIM = true; chSave(); ov.remove(); go(1, 'e'); } };   // 에너지는 안 쓴다
      draw(); };
    const stagePanel = () => { const P = ov.querySelector('.pn');''')

# ── 로딩 화면 ──
rep("d.innerHTML = (k !== 't' && CH_STG >= 1 ? ", "d.innerHTML = (CH_LIM ? '<div class=\"gl\"><div class=\"k\">한계 도전</div><div class=\"v\">웨이브 ' + ((CH_SV.lim && CH_SV.lim.best || 0) + 1) + '부터 · 끝까지 버티기</div></div>' /* c1320 */ : k !== 't' && CH_STG >= 1 ? ")
rep("(CH_STORY[k] ? '<div class=\"st\">'", "(CH_STORY[k] && !CH_LIM ? '<div class=\"st\">'")

# ── 판 안: 난이도는 웨이브마다 ──
rep("  const CH_SK = CH_RUN ?", "  let CH_SK = CH_RUN ?")
rep("  const CH_MIXL = CH_RUN ?", "  const CH_SK0 = CH_SK;   /* c1320: 한계 도전 — 웨이브마다 이것에서 +1씩 */\n  const CH_MIXL = CH_RUN ?")
rep("dmg *= CH_SK;   /* c506: 보스 공격도 */", "dmg *= a.limK || CH_SK;   /* c1320: 한계 도전 적은 나올 때의 웨이브 난이도 */   /* c506: 보스 공격도 */")

# ── 판 안: 일반 판 시스템 끄기 ──
rep("if (CH_NOHUM) chPopReset(); else { chPopulate(); chSpotPeople(); } chSafes();", "if (CH_NOHUM || CH_LIM /* c1320 */) chPopReset(); else { chPopulate(); chSpotPeople(); } if (!CH_LIM) chSafes();")
rep("chFurnPlace(); chDispReset(); chBarReset(); chDecoPlace(); if (!CH_TUT) {", "if (!CH_LIM) chFurnPlace(); chDispReset(); chBarReset(); if (!CH_LIM) chDecoPlace(); if (!CH_TUT && !CH_LIM /* c1320 */) {")
rep("if (CH_RUN) { chStartAllies(); chStartGear(); /* c1089 */ }", "if (CH_RUN && !CH_LIM) { chStartAllies(); chStartGear(); /* c1089 */ } if (CH_LIM) chLimSetup();   /* c1320: 한계 도전 — 세팅한 그대로 */")
rep("chTrReset(); chSwG = null; return; }", "if (!CH_LIM) chTrReset(); chSwG = null; return; }")
rep("  function chSfTick(dt) {\n    if (CHAPTER) chAlHud();", "  function chSfTick(dt) {\n    if (CH_LIM) { chLimTick(dt); return; }   /* c1320: 한계 도전 — 경보 · 특공대 · 보스 · 서브 미션 없음 */\n    if (CHAPTER) chAlHud();")
rep("    if (CHAPTER) chTrafficTick(dt); ", "    if (CHAPTER && !CH_LIM) chTrafficTick(dt); ")
rep("if (CHAPTER) chDispatchTick(dt);", "if (CHAPTER && !CH_LIM) chDispatchTick(dt);")
rep("if (CHAPTER && !CH_TUT && !CH_ET) chDroneTick(dt);", "if (CHAPTER && !CH_TUT && !CH_ET && !CH_LIM) chDroneTick(dt);")
rep("if (CHAPTER) { chRespawnTick(dt); if (chStartW) chStartTick(); }", "if (CHAPTER && !CH_LIM) { chRespawnTick(dt); if (chStartW) chStartTick(); }")
rep("  function dispatchTick(dt) {", "  function dispatchTick(dt) {\n    if (CH_LIM) return;   /* c1320 */")
rep("  function gainXp() {\n", "  function gainXp() {\n    if (CH_LIM) return;   /* c1320: 한계 도전은 레벨업 없음 */\n")
rep("  function chGeneDrop(x, z, space, nn) {", "  function chGeneDrop(x, z, space, nn) { if (CH_LIM) return;   /* c1320: 한계 도전은 줍는 것 없음 */")
rep("  function chEnhDrop(k, n, x, z, space, r0, r1) {", "  function chEnhDrop(k, n, x, z, space, r0, r1) { if (CH_LIM) return;   /* c1320 */")
rep("if (CHAPTER) for (const b of bodies) if (!b.fixed && !b.sleep && !(b.out && b.foot.x === b.px && b.foot.z === b.pz)) riverCollide(b);", "if (CHAPTER) for (const b of bodies) if (!b.fixed && !b.sleep && !(b.out && b.foot.x === b.px && b.foot.z === b.pz)) riverCollide(b);\n    if (CH_LIM) chLimWall();   /* c1320: 원 밖으로 못 나간다 */")
rep("    if (!CH_RUN || chRunOver || chSf.won) return 0;", "    if (!CH_RUN || CH_LIM /* c1320 */ || chRunOver || chSf.won) return 0;")
rep("      if ((CH_RUN || CH_TUT) && !chRunOver) setTimeout(() => chRunResult(!!(CH_RUN && chSf.won)), 1800);", "      if (CH_LIM) { if (!chRunOver) setTimeout(chLimEnd, 1800); } else   /* c1320 */\n      if ((CH_RUN || CH_TUT) && !chRunOver) setTimeout(() => chRunResult(!!(CH_RUN && chSf.won)), 1800);")

# ── 판 안: 한계 도전 본체 ──
rep("  function chStartGear() {", r'''  // ── c1320: 한계 도전 — 원형 맵 · 웨이브 (30초마다 · 15초 지나거나 절반 잡으면 [다음 웨이브] 15초) · 보상은 누를 때 고정, 그 웨이브를 다 잡으면 들어온다 ──
  const CH_LIM_R = 36.4, CH_LIM_GEM = 5, CH_LIM_WAIT = 15;   // 원 반지름 (큰 단락 넓이) · 웨이브 보상 보석 · 기다리는 시간
  let chLim = null, chLimRingM = null, chLimH = null, chLimB = null;
  const chLimMin = () => Math.round(CH_LIM_GEM * 2 / 5);   // 끝까지 기다리면 5분의 2
  const chLimShow = () => { if (!chLim || chLim.cd < 0) return CH_LIM_GEM; const st = CH_LIM_GEM - chLimMin(); return Math.max(chLimMin(), CH_LIM_GEM - Math.floor((CH_LIM_WAIT - chLim.cd) * st / CH_LIM_WAIT + 1e-6)); };   // 5 → 4 → 3 → 2 (5초마다 1)
  function chLimComp(w) {   // 웨이브 구성 [종류, 수] — 임시 (구성표를 받으면 바꾼다)
    const n = 5 + w, sol = w >= 5 ? Math.min(Math.floor(n / 2), Math.floor((w - 3) / 2)) : 0, rob = w >= 10 ? 1 + Math.floor((w - 10) / 5) : 0;
    return [['police', n - sol], ['soldier', sol], ['robot', rob]].filter((q) => q[1] > 0);
  }
  function chLimSetup() {
    const LS = CH_SV.lim || (CH_SV.lim = { s: {}, best: 0 }), S = LS.s || {};
    me.foot.set(0, 0, 0); me.px = 0; me.pz = 0; me.space = null;
    const give = (k, n) => { if (!n || !ITEM[k]) return; if (!chHas(k)) chGain(k); for (let i = 1; i < n; i++) { ilv[k] = lv(k) + 1; chItemChanged(k); } };
    give('bag', S.bag); for (const q of CH_GEAR) if (q[0] !== 'bag') give(q[0], S[q[0]]); for (const k of CH_LIM_W) give(k, S[k]);   // 가방 먼저 (무기 칸)
    let N = 0; const put = (t) => { for (let i = 0; i < 80; i++) { const a = Math.random() * Math.PI * 2, r = 1.4 + Math.random() * (1.5 + Math.sqrt(N + 1) * 0.55), x = Math.cos(a) * r, z = Math.sin(a) * r; if (!freeSpot(x, z, null)) continue;
      chExact = true; const c = chPut(x, z, { x0: x - 1, z0: z - 1, x1: x + 1, z1: z + 1 }, '', null); chExact = false; c.sleep = false; c.met = true; makeZombie(c); c.sleep = false; if (t) mutate(c, t); N++; return; } };
    for (let i = 0; i < 5 * (S.ally || 0); i++) put(null); for (let i = 0; i < (S.hyd || 0); i++) put('hydra'); for (let i = 0; i < (S.arm || 0); i++) put('armor');   // 히드라 · 덩치는 영구
    chLim = { w: LS.best, t: 0, cd: -1, lock: {}, n0: {}, left: {}, done: new Set(), clr: LS.best, w0: LS.best + 1, got: 0, ck: 0 };
    chLimRing(); chLimHudInit(); chLimSpawn(LS.best + 1, chLimMin());   // 첫 웨이브는 버튼이 없으니 최저 보상
    const v = document.getElementById('ver'); if (v) v.textContent = '한계 도전';
  }
  function chLimRing() {   // 붉은 테두리 + 바깥은 어둡게
    if (chLimRingM) return; const g = new THREE.Group();
    const w = new THREE.Mesh(new THREE.RingGeometry(CH_LIM_R, CH_LIM_R + 0.45, 180), new THREE.MeshBasicMaterial({ color: 0xff5a3c, transparent: true, opacity: 0.9, depthWrite: false }));
    const d = new THREE.Mesh(new THREE.RingGeometry(CH_LIM_R + 0.45, CH_LIM_R + 200, 180), new THREE.MeshBasicMaterial({ color: 0x07090d, transparent: true, opacity: 0.94, depthWrite: false }));
    for (const m of [w, d]) { m.rotation.x = -Math.PI / 2; m.position.y = 0.12; m.renderOrder = 6; g.add(m); } scene.add(g); chLimRingM = g;
  }
  function chLimWall() { for (const b of bodies) { const x = b.foot.x, z = b.foot.z, d = Math.hypot(x, z), m = CH_LIM_R - (b.r || 0.4); if (d > m) { b.foot.x = x * m / d; b.foot.z = z * m / d; } } }
  function chLimSpawn(w, rw) {   // 웨이브 w — 가장자리 한쪽 · 여러 쪽에서 나와서 나에게로 (차 없이)
    CH_SK = CH_SK0 * (1 + (w - 1) * 0.01 / 1.02);   // 웨이브마다 +1 (1스테이지 쉬움 = 102 기준 점수)
    const L = []; for (const [t, n] of chLimComp(w)) for (let i = 0; i < n; i++) L.push(t);
    const k = Math.random() < 0.5 ? 1 : 2 + Math.floor(Math.random() * 3), a0 = Math.random() * Math.PI * 2;
    L.forEach((t, i) => { const a = a0 + (i % k) * Math.PI * 2 / k + rand(-0.22, 0.22); let x = 0, z = 0;
      for (let j = 0; j < 12; j++) { const r = CH_LIM_R - 1.2 - Math.random() * 3, b = a + rand(-0.08, 0.08); x = Math.cos(b) * r; z = Math.sin(b) * r; if (freeSpot(x, z, null)) break; }
      const c = addCitizen(x, z, square(x, z), t); c.met = true; c.sleep = false; c.mopHunt = true; c.noMaster = true; c.master = null; c.limW = w; c.limK = CH_SK; });
    chLim.lock[w] = rw; chLim.n0[w] = L.length; chLim.left[w] = L.length; chLim.w = w; chLim.t = 0; chLim.cd = -1;
    chLimBanner('웨이브 ' + w);
  }
  const chLimAlive = (w) => { let n = 0; for (const b of bodies) if (b.limW === w && b.kind === 'citizen' && b.hp > 0 && !isZombie(b)) n++; return n; };
  function chLimTick(dt) {
    if (!chLim || chRunOver || !me || me.mode === 'dead') return;
    chLim.t += dt;
    if ((chLim.ck -= dt) <= 0) { chLim.ck = 0.2; for (const w of Object.keys(chLim.lock).map(Number)) { const a = chLimAlive(w); chLim.left[w] = a; if (a === 0) chLimPay(w); } }
    const w = chLim.w, half = (chLim.left[w] ?? 0) <= chLim.n0[w] / 2;
    if (chLim.cd < 0 && (chLim.t >= CH_LIM_WAIT || half)) chLim.cd = CH_LIM_WAIT;   // 15초가 지났거나 절반을 잡았다 → [다음 웨이브] · 15초 뒤엔 저절로
    if (chLim.cd >= 0 && (chLim.cd -= dt) <= 0) { chLim.cd = 0; chLimSpawn(w + 1, chLimMin()); }
    chLimHud();
  }
  function chLimCall() {   // [다음 웨이브] — 지금 보이는 보상을 고정하고 바로 부른다
    if (!chLim || chLim.cd < 0 || chRunOver || paused || !me || me.mode === 'dead') return;
    const n = chLimShow(); chLimSpawn(chLim.w + 1, n); chLimFx(`<span style="color:#bfe9ff">🔒</span>${CH_GEM_I(24)}${n}`, 'calc(100% - 330px)', -40, '#bfe9ff');
  }
  function chLimPay(w) {   // 그 웨이브를 다 잡았다 — 고정해 둔 보상이 들어온다
    const r = chLim.lock[w]; delete chLim.lock[w]; chLim.done.add(w); while (chLim.done.has(chLim.clr + 1)) chLim.clr++;
    const LS = CH_SV.lim; CH_SV.gem = (CH_SV.gem || 0) + r; chLim.got += r; if (chLim.clr > (LS.best || 0)) LS.best = chLim.clr; chSave();
    chLimFx(`<small style="font:900 15px system-ui;color:#fff">웨이브 ${w}</small>${CH_GEM_I(26)}+${r}`, '42%', -170, '#7fe3ff');
  }
  function chLimFx(html, top, dy, col) {
    const e = document.createElement('div'); e.innerHTML = html; e.style.cssText = `position:absolute;left:50%;top:${top};z-index:8;pointer-events:none;display:flex;align-items:center;gap:5px;font:900 26px system-ui,sans-serif;color:${col};text-shadow:0 2px 6px rgba(0,0,0,.95);transform:translate(-50%,-50%)`; stage.appendChild(e);
    if (e.animate) e.animate([{ transform: 'translate(-50%,-50%) scale(.4)', opacity: 0 }, { transform: 'translate(-50%,-50%) scale(1.25)', opacity: 1, offset: 0.18 }, { transform: 'translate(-50%,-50%) scale(1)', opacity: 1, offset: 0.55 }, { transform: `translate(-50%,calc(-50% + ${dy}px)) scale(.7)`, opacity: 0 }], { duration: 1300, easing: 'ease-out', fill: 'forwards' });
    setTimeout(() => e.remove(), 1400);
  }
  function chLimBanner(t) { chLimFx(`<span style="font:900 34px system-ui;color:#ffd34d">${t}</span>`, '27%', -20, '#ffd34d'); }
  const chLimDot = (t) => { const col = '#' + (COLOR[t === 'robot' ? 'soldier' : t] ?? 0x999999).toString(16).padStart(6, '0'); return `<i style="display:inline-block;width:15px;height:15px;border-radius:${t === 'robot' ? '3px' : '50%'};background:${col};border:2px solid #0b0d12;box-sizing:border-box"></i>`; };
  function chLimHudInit() {
    if (!document.getElementById('limCss')) { const st = document.createElement('style'); st.id = 'limCss'; st.textContent = '#stars,#chmis,#lvbox{display:none!important}'; document.head.appendChild(st); }   // 경보 · 미션 · 레벨은 이 모드에 없다
    if (!chLimH) { chLimH = document.createElement('div'); chLimH.style.cssText = 'position:absolute;left:50%;top:calc(12px + env(safe-area-inset-top, 0px));transform:translateX(-50%);z-index:5;pointer-events:none;text-align:center;color:#fff;font:900 24px/1.1 system-ui,sans-serif;text-shadow:0 2px 6px rgba(0,0,0,.9);white-space:nowrap'; stage.appendChild(chLimH); }
    if (!chLimB) { chLimB = document.createElement('div'); chLimB.style.cssText = 'position:absolute;left:50%;bottom:calc(256px + env(safe-area-inset-bottom, 0px));transform:translateX(-50%);z-index:6;display:none;flex-direction:column;align-items:center;gap:6px;pointer-events:auto;touch-action:manipulation';   // 조작 버튼(조이스틱 둘레 무기 칸) 바로 위
      chLimB.addEventListener('pointerdown', (e) => { e.stopPropagation(); if (!e.target.closest('button')) return; e.preventDefault(); chLimCall(); }); stage.appendChild(chLimB); }
    chLimH._h = chLimB._k = '';
  }
  function chLimHud() {
    if (!chLimH) return;
    const P = Object.keys(chLim.lock).map(Number).sort((a, b) => a - b).map((w) => `<span style="display:inline-flex;align-items:center;gap:1px;margin:0 3px">${CH_GEM_I(12)}${chLim.lock[w]}</span>`).join('');
    const h = `웨이브 ${chLim.w}<div style="font:800 12px system-ui;margin-top:4px;color:#c9d3e0">최고 ${CH_SV.lim.best} · 받음 ${CH_GEM_I(12)}${chLim.got}${P ? ' · 고정 ' + P : ''}</div>`;
    if (h !== chLimH._h) { chLimH._h = h; chLimH.innerHTML = h; }
    const on = chLim.cd >= 0; chLimB.style.display = on ? 'flex' : 'none'; if (!on) return;
    const n = chLimShow(), key = chLim.w + ':' + n; if (key === chLimB._k) return; chLimB._k = key;
    const C = chLimComp(chLim.w + 1).map(([t, c]) => `<span style="display:inline-flex;align-items:center;gap:3px">${chLimDot(t)}<b>×${c}</b></span>`).join('');
    chLimB.innerHTML = `<div style="display:flex;gap:10px;padding:5px 11px;border-radius:12px;background:rgba(0,0,0,.6);font:900 14px system-ui;color:#fff">${C}</div><button style="display:flex;align-items:center;gap:8px;padding:8px 14px;border:0;border-radius:15px;background:linear-gradient(#ffb547,#f07b12);box-shadow:0 4px 0 #8a4205,0 6px 14px rgba(0,0,0,.5);font:900 16px system-ui;color:#2b1400;touch-action:manipulation">다음 웨이브<span style="display:inline-flex;align-items:center;gap:3px;padding:3px 8px;border-radius:10px;background:rgba(0,0,0,.3);color:#fff">${CH_GEM_I(18)}${n}</span></button>`;
  }
  function chLimEnd() {   // 내가 죽으면 끝 — 기록은 웨이브를 깰 때마다 이미 저장돼 있다
    if (chRunOver) return; chRunOver = true; chSave(); if (chLimB) chLimB.style.display = 'none';
    const o = document.createElement('div'); o.style.cssText = 'position:fixed;inset:0;z-index:3000;background:rgba(0,0,0,.78);display:flex;align-items:center;justify-content:center;font-family:system-ui,sans-serif';
    const B = (a, t, bg, sh) => `<button data-a="${a}" style="display:block;width:100%;margin-top:10px;padding:14px 0;border:0;border-radius:15px;background:${bg};box-shadow:0 4px 0 ${sh};font:900 18px system-ui;color:#fff">${t}</button>`;
    o.innerHTML = `<div style="width:min(320px,86vw);padding:22px 18px 18px;border-radius:20px;background:#151b25;color:#e8ecf2;text-align:center;font:800 15px system-ui"><div style="font:900 24px system-ui;margin-bottom:14px">한계 도전 종료</div>` +
      `<div style="margin-bottom:6px">깬 웨이브 <b style="color:#ffd34d;font-size:22px">${chLim.clr}</b></div><div style="margin-bottom:6px;color:#c9d3e0">최고 기록 ${CH_SV.lim.best}</div>` +
      `<div style="display:flex;align-items:center;justify-content:center;gap:4px;margin-bottom:8px">받은 보석 ${CH_GEM_I(18)}<b>+${chLim.got}</b></div>` + B('again', '다시 도전', 'linear-gradient(#ff6b6b,#c62828)', '#6d1010') + B('out', '나가기', '#3a4250', '#20262f') + `</div>`;
    o.addEventListener('click', (e) => { const b = e.target.closest('button'); if (!b) return; try { window.name = b.dataset.a === 'again' ? 'rd-lim' : ''; } catch (er) {} location.reload(); });
    document.body.appendChild(o);
  }
  function chStartGear() {''')
import pathlib
pathlib.Path('c1320_patch.py').write_text('C1320_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
