import pathlib
s = pathlib.Path('c1391.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
# 1 · 3: 타입 B 메인 타이머 — 가운데 위 · 분:초 / 서브 미션 시간 — 분:초
rep("""chMisEl.innerHTML = '<div class="rs"><div class="r"></div>' + (CH_TYPEB ? '<div class="r tl" style="order:-1"></div>' : '') + '</div>';""",
    """chMisEl.innerHTML = '<div class="rs"><div class="r"></div></div>';   /* c1392: 타입 B 제한 시간은 가운데 위로 (#chtbt) */
      if (CH_TYPEB) { const s2 = document.createElement('style'); s2.textContent = '#chtbt{position:absolute;left:50%;top:calc(22px + env(safe-area-inset-top, 0px));transform:translateX(-50%);z-index:4;pointer-events:none;display:flex;align-items:center;gap:6px;font:800 19px/1 system-ui,sans-serif;color:#e8ecf2;text-shadow:0 1px 3px rgba(0,0,0,0.9);font-variant-numeric:tabular-nums}#chtbt.bad{color:#ff6a6a}#chtbt .me{font-size:18px;text-shadow:none}'; document.head.appendChild(s2); chTbtEl = document.createElement('div'); chTbtEl.id = 'chtbt'; stage.appendChild(chTbtEl); }   /* c1392 */""")
rep("""if (CH_TYPEB) { const r = chMisEl.lastChild.children[1], v = chTbLeft(), c = Math.floor(v * 100 + 1e-6), t = String(Math.floor(c / 6000)).padStart(2, '0') + ':' + String(Math.floor(c / 100) % 60).padStart(2, '0') + ':' + String(c % 100).padStart(2, '0'), run = chSf.on ? '1' : '0';
      if (r.dataset.k !== t) { r.dataset.k = t; r.innerHTML = '<span class="mi me">💀</span><span>' + t + '</span>'; r.classList.toggle('bad', v <= 30); }
      if (r.dataset.run !== run) { r.dataset.run = run; if (run === '1') { r.classList.remove('pop'); void r.offsetWidth; r.classList.add('pop'); } } }""",
    """if (CH_TYPEB && chTbtEl) { const r = chTbtEl, v = chTbLeft(), t = chTbMs(v);   /* c1392: 가운데 위 · 분:초 */
      if (r.dataset.k !== t) { r.dataset.k = t; r.innerHTML = '<span class="me">💀</span><span>' + t + '</span>'; r.classList.toggle('bad', v <= 30);
        const o = starsEl.querySelector('.obj'), b = o && o.getBoundingClientRect(); if (b && b.height > 0) { const y = Math.round(b.bottom - stage.getBoundingClientRect().top + 5) + 'px'; if (r.style.top !== y) r.style.top = y; } } }   /* 경보 게이지 · 목표 상자 바로 아래 */""")
rep("  function chMisHud() {\n", "  let chTbtEl = null;   /* c1392 */\n  const chTbMs = (v) => { const s = Math.floor(v + 1e-6); return String(Math.floor(s / 60)).padStart(2, '0') + ':' + String(s % 60).padStart(2, '0'); };   /* c1392: 분:초 */\n  function chMisHud() {\n")
rep("""const fmt = (v) => { const c = Math.floor(v * 100 + 1e-6);""", """const fmt = (v) => { if (CH_TYPEB) return chTbMs(v); /* c1392: 타입 B — 분:초 */ const c = Math.floor(v * 100 + 1e-6);""")
# 2: 목표 문구
rep("""if (CH_TYPEB) return chB ? `핵 파괴 · 남은 ${chB.cores.filter(chTbAlive).length}` : '핵 파괴하기';""", """if (CH_TYPEB) return '거점 소탕';   /* c1392 */""")
rep("""(CH_TB ? '핵 ' + CH_TB_CORES[CH_DIF] + '개 파괴' : chBossI""", """(CH_TB ? '거점 소탕' /* c1392 */ : chBossI""")
rep("""'초 (경계부터)</div>'""", """'초</div>' /* c1392: 시작부터 */""")
rep("""CH_TYPEB ? '핵 ' + CH_TB_CORES[CH_DIF] + '개 파괴' :""", """CH_TYPEB ? '거점 소탕' /* c1392 */ :""")
# 4 · 5: 두 시간 · 진압대 — 시작부터
rep("const CH_TB_SQ_T = 15, CH_TB_SQ_P = 60;", "const CH_TB_SQ_T = 20, CH_TB_SQ_P = 60;   /* c1392: 20초 (시작부터) */")
rep("if (chSf.on && !chSf.won && !chRunOver && !chB.hold && isZombie(me) && (chB.sqT += dt)", "if (!chSf.won && !chRunOver && !chB.hold && isZombie(me) && (chB.sqT += dt)")
rep("if (chSf.on && !chSf.won && !chRunOver) { chB.T += dt;", "if (!chSf.won && !chRunOver) { chB.T += dt; /* c1392: 시작부터 */")
rep("if (CH_TYPEB) return Math.max(0, CH_TB_LIM[CH_DIF] * CH_TB_SUB - (chB ? chB.T : 0));", "if (CH_TYPEB) return Math.max(0, CH_TB_LIM[CH_DIF] * CH_TB_SUB - (chB ? chB.T : 0));   /* c1392: chB.T가 시작부터 흐른다 */")
# 6: 길거리 하양 · 노랑 1.5배 (타입 B)
rep("chWhiteY30(); chColorUp(); }", "chWhiteY30(); chColorUp(); if (CH_TYPEB) chTbStreetUp(); }")
rep("  function chWhiteY30() {", """  function chTbStreetUp() {                    // c1392: 타입 B — 길거리 하양 · 노랑 1.5배 (다 섞고 난 수 기준 · 늘어난 몫은 혼자 다니고 다시 채워진다)
    const ok = (b) => b.kind === 'citizen' && b !== me && !b.space && !b.home && !b.police && !b.attacker && !b.vig && !b.robot && !b.boss && !b.fixed && !b.sniper && !b.soldier;
    const W = bodies.filter((b) => ok(b) && !b.guard).length, Y = bodies.filter((b) => ok(b) && b.guard).length;
    const add = (n, type) => { const P = []; for (let k = 0; k < n; k++) { const p = chOutSpot(P, 1.2, 14); if (!p) continue; P.push(p); chReg(chPut(p[0], p[1], chRoamArea(p[0], p[1]), type), type); } };
    const ex = chExact; chExact = true; add(Math.round(W * 0.5), ''); add(Math.round(Y * 0.5), 'guard'); chExact = ex;
    chTbStreetN = { W, Y };
  }
  let chTbStreetN = null;
  function chWhiteY30() {""")
import pathlib; pathlib.Path('c1392_patch.py').write_text('C1392_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
