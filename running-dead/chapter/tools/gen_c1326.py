import pathlib
s = pathlib.Path('c1325.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
import json as _j
_a = s.index('  const CH_MAP = CH_LIM ? ') + len('  const CH_MAP = CH_LIM ? '); _b = s.index(' /* c1320: 한계 도전 — 건물 없는 맵', _a)
_old = s[_a:_b]; _m = _j.loads(_old)
LR = 25.7          # c1326: 넓이 절반 (36.4 / √2)
Z = round(LR + 6, 2)
_m.update({"mm": {"x0": -Z - 6, "z0": -Z - 6, "x1": Z + 6, "z1": Z + 6}, "zones": [[-Z, -Z, Z, Z]],
           "roads": [[-Z, -Z, Z, -Z + 4.5], [-Z, Z - 4.5, Z, Z], [-Z, -Z, -Z + 4.5, Z], [Z - 4.5, -Z, Z, Z]],
           "net": [{"nodes": [[-Z + 2.25, -Z + 2.25], [Z - 2.25, -Z + 2.25], [Z - 2.25, Z - 2.25], [-Z + 2.25, Z - 2.25]], "edges": [[0, 1, 2.25, 1.125], [1, 2, 2.25, 1.125], [2, 3, 2.25, 1.125], [3, 0, 2.25, 1.125]]}]})
rep(_old + ' /* c1320', _j.dumps(_m, separators=(',', ':'), ensure_ascii=False) + ' /* c1326: 넓이 절반 · c1320')
rep("const CH_LIM_R = 36.4,", "const CH_LIM_R = 25.7 /* c1326: 넓이 절반 (전 36.4) */, CH_LIM_CIV = 30, CH_LIM_CIVT = 5,")
rep("    chLimRing(); chLimHudInit(); if (!window.__rdInfo) chLimSpawn(LS.best + 1, chLimMin());",
    "    chLimRing(); chLimHudInit(); if (!window.__rdInfo) { chLim.civ = []; chLim.civT = CH_LIM_CIVT; for (let i = 0; i < CH_LIM_CIV; i++) chLimCiv(4); chLimSpawn(LS.best + 1, chLimMin()); }   /* c1326: 하양 · 노랑 30명 */")
rep("  function chLimInfoPost() {",
    r'''  function chLimCiv(dMe) {   // c1326: 하양 · 노랑 한 명 — 원 안 아무 데나 (나와 dMe칸 넘게 떨어진 곳) · 반반
    for (let i = 0; i < 40; i++) { const a = Math.random() * Math.PI * 2, r = Math.sqrt(Math.random()) * (CH_LIM_R - 1.5), x = Math.cos(a) * r, z = Math.sin(a) * r;
      if (Math.hypot(x - me.foot.x, z - me.foot.z) < dMe || !freeSpot(x, z, null)) continue;
      chExact = true; const c = chPut(x, z, chRoamArea(x, z), Math.random() < 0.5 ? '' : 'guard'); chExact = false; chLim.civ.push(c); return c; }
    return null;
  }
  function chLimCivTick(dt) {   // c1326: 처음 30명이 최대 — 모자라면 5초에 한 명씩 (내 화면 밖에서)
    { const B = new Set(bodies); chLim.civ = chLim.civ.filter((c) => B.has(c) && c.kind === 'citizen' && !isZombie(c)); }   // 하양은 체력이 0이라 체력으로는 안 센다
    if (chLim.civ.length >= CH_LIM_CIV) { chLim.civT = CH_LIM_CIVT; return; }
    if ((chLim.civT -= dt) > 0) return; chLim.civT = CH_LIM_CIVT; chLimCiv(12);
  }
  function chLimInfoPost() {''')
rep("    chLim.T += dt; chLim.t += dt; chLimQ();", "    chLim.T += dt; chLim.t += dt; chLimQ(); if (chLim.civ) chLimCivTick(dt); if (chLim.bn) { const b = chLim.bn; chLim.bn = null; chLimBanner(b); }")
rep("    const want = Math.max(0, chToolCap() - items.length);\n    while (chEmpty.length > want)", "    const want = CH_LIM ? 0 /* c1326: 한계 도전은 빈 칸(가방) 표시 없음 */ : Math.max(0, chToolCap() - items.length);\n    while (chEmpty.length > want)")
rep("""const unitInfo = (k, n) => { const A = INFO.A[k] || {}, L = [['체력', A.hp != null ? A.hp + ' (동료 체력 성장 포함)' : '-']]; if (k === 'hyd' && A.rng) L.push(['사거리', A.rng + '칸']); L.push(['세팅 비용', k === 'ally' ? '5마리에 2P' : '1마리에 5P'], ['한도', '없음']);
        return `<div class="big">${IC(k).replace(/width="26" height="26"/, 'width="64" height="64"')}</div><div class="t">${NM(k)}</div><div class="now">지금 세팅 · ${ST(k, n)}</div><div class="ds"><div class="main">${UD[k]}</div><div style="margin-top:10px;padding-top:8px;border-top:1px solid rgba(255,255,255,.15);font:600 14px/1.4 var(--font)">` +
          L.map(([a, b]) => `<div style="display:flex;justify-content:space-between;gap:12px;padding:3px 0"><span style="color:#9aa6b8">${a}</span><b style="color:#fff;font-weight:800;text-align:right">${b}</b></div>`).join('') + `</div></div>`; };""",
    """const unitInfo = (k, n) => `<div class="big">${IC(k).replace(/width="26" height="26"/, 'width="64" height="64"')}</div><div class="t">${NM(k)}</div><div class="now">지금 세팅 · ${ST(k, n)}</div><div class="ds"><div class="main">${UD[k]}</div></div>`;   /* c1326: 체력 · 사거리 · 비용 · 한도 표는 뺐다 */""")
rep("""m.innerHTML = `<div class="sc">${!INFO ? '<div class="ld">불러오는 중…</div>' : isU(k) ? unitInfo(k, n) :""", """m.innerHTML = `<div class="sc">${isU(k) ? unitInfo(k, n) : !INFO ? '<div class="ld">불러오는 중…</div>' :""")
rep("""o.innerHTML = `<div class="lh"><div class="t">한계 도전 세팅</div><button class="x" data-lx="1">✕</button></div>` +""", """o.innerHTML = `<div class="lh"><div class="t">한계 도전 세팅</div></div>` +   /* c1326: ✕ → 아래 뒤로 가기 */""")
rep("""<button class="gs" data-lgo="1">도전 시작 · 웨이브 ${LS.best + 1}부터</button></div>`;""", """<div class="lb"><button class="bk" data-lx="1">뒤로 가기</button><button class="gs" data-lgo="1">도전 시작 · 웨이브 ${LS.best + 1}부터</button></div></div>`;""")
rep("#outg .lmo .lf .gs{width:100%;", "#outg .lmo .lf .lb{display:flex;gap:8px}#outg .lmo .lf .bk{flex:0 0 30%;padding:0;border:0;border-radius:16px;background:#3a4250;box-shadow:0 4px 0 #20262f;font:900 16px system-ui;color:#fff}#outg .lmo .lf .gs{flex:1;min-width:0;width:100%;")
rep("#outg .lmo .lr.on{background:#1d2b3c}", "#outg .lmo .lr{border:2px solid transparent}#outg .lmo .lr.on{background:linear-gradient(90deg,#0f4a40,#173a52);border-color:#4fe0c0;box-shadow:0 0 12px rgba(79,224,192,.35),inset 0 0 10px rgba(79,224,192,.15)}#outg .lmo .lr.on .ln{color:#fff;font-weight:900}#outg .lmo .lr.on .v{color:#4fe0c0;font-size:18px}#outg .lmo .lr:not(.on) .ln{color:#aab4c3}")   # c1326: 고른 줄 강조
rep("  function chLimBanner(t) { chLimFx(`<span style=\"font:900 34px system-ui;color:#ffd34d\">${t}</span>`, '27%', -20, '#ffd34d'); }",
    """  function chLimBanner(t) {   // c1326: 위쪽에 잠깐 뜨는 작은 알림 (멈추지 않는다)
    if (chLim && !chLim.T) { chLim.bn = t; return; }   // 첫 웨이브는 로딩 화면 뒤라 — 판이 실제로 돌기 시작할 때 띄운다
    const e = document.createElement('div'); e.textContent = t; e.style.cssText = 'position:absolute;left:50%;top:calc(96px + env(safe-area-inset-top,0px));z-index:8;pointer-events:none;transform:translateX(-50%);padding:6px 16px;border-radius:14px;background:rgba(8,12,18,.6);font:900 17px system-ui,sans-serif;color:#ffd34d;text-shadow:0 1px 3px rgba(0,0,0,.9);white-space:nowrap'; stage.appendChild(e);
    if (e.animate) e.animate([{ opacity: 0, transform: 'translate(-50%,-8px)' }, { opacity: 1, transform: 'translate(-50%,0)', offset: 0.12 }, { opacity: 1, transform: 'translate(-50%,0)', offset: 0.8 }, { opacity: 0, transform: 'translate(-50%,-6px)' }], { duration: 2000, easing: 'ease-out', fill: 'forwards' });
    setTimeout(() => e.remove(), 2100); }""")
rep("chLimBanner('웨이브 ' + w);", "chLimBanner(w + ' 웨이브 시작');")
rep("crowbar: 200, vest: 60,", "crowbar: 200, crowbarM: 25 /* c1326: 기계류 적 피해 6.25 · 12.5 · 18.75 · 25% */, vest: 60,")
rep("    if (CHAPTER && v.kind === 'drone') { chDroneDmg(v, dmg); return; }", "    if (CHAPTER && a && (a === me || a.kind === 'ally') && owned.crowbar && chMach(v)) dmg *= 1 + gE('crowbar', 'crowbarM') / 100;   /* c1326: 단단한 주먹 — 기계류 적 (로봇 · 진압 로봇 · 터렛 · 드론 · 보스 차량 · 군 차량)에 추가 피해 */\n    if (CHAPTER && v.kind === 'drone') { chDroneDmg(v, dmg); return; }")
rep("  const gV = (key, st) =>", "  const chMach = (v) => !!v && (v.kind === 'drone' ? !v.mad : v.kind === 'citizen' ? !!(v.robot || v.sg || v.turret) && !isZombie(v) && !v.mad : v.kind === 'obj' && !!v.car && !!(v.car.tank || v.car.cvy));   /* c1326: 기계류 적 */\n  const gV = (key, st) =>")
rep('"crowbar": "나와 동료들이 문, 벽, 금고, 차 등의 사물을 더 잘 부숩니다."', '"crowbar": "나와 동료들이 문, 벽, 금고, 차 등의 사물을 더 잘 부수고, 기계류 적(로봇 · 드론 · 터렛 · 장갑차 등)에게도 더 큰 피해를 줍니다."')
rep("crowbar: ['건물·사물 피해 증가', '나와 동료들이 건물과 사물을 더 잘 부숩니다.', '나와 동료들이 문, 벽, 금고, 차 등의 사물을 더 잘 부숩니다.', (st) => `피해 +${chEuF(gV('crowbar', st))}%`]",
    "crowbar: ['건물·사물 · 기계 피해 증가', '나와 동료들이 건물과 사물을 더 잘 부수고, 기계류 적에게 더 큰 피해를 줍니다.', '나와 동료들이 문, 벽, 금고, 차 등의 사물을 더 잘 부수고, 기계류 적(로봇 · 드론 · 터렛 · 장갑차 · 불도저 · 건트럭 등)에게도 더 큰 피해를 줍니다.', (st) => `건물 +${chEuF(gV('crowbar', st))}% · 기계 +${chEuF(gV('crowbarM', st))}%`]")
rep("crowbar: '나·동료 건물·사물 피해 증가'", "crowbar: '나·동료 건물·사물 · 기계 피해 증가'")
import pathlib; pathlib.Path('c1326_patch.py').write_text('C1326_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
