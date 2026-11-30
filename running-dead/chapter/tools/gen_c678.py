import pathlib
s = pathlib.Path('c677.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor))
    i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def cut(a, z):
    assert s.count(a) == 1 and s.count(z) == 1, (a[:60], s.count(a), z[:60], s.count(z))
    i = s.index(a); j = s.index(z); assert i < j; return s[i:j]

# ══ c678: 아웃게임 개편 ══
#   지도 = 화면 위 3분의 1 (늘 보인다) · 그 아래 3분의 2 = 설명 칸 (고른 스테이지 · 난이도의 설명 / 성장 / 설정)
#   쉬움 · 보통 · 어려움 동그라미가 그대로 탭 버튼 — 누르면 아래 칸에 그 설명이 뜬다
#   아래 탭 (성장 · 특성 · 무기 강화)은 늘 나와 있다 — 누르면 그 화면으로 바로 넘어가고, 같은 탭을 한 번 더 누르면 닫힌다
#   성장 = 지도 아래 칸 · 특성과 무기 강화 = 내용이 많아 지도까지 덮는다 (위 재화 줄과 아래 탭은 그대로)
#   성장 칸: 제목 · 재화 표시 · 아래 안내 글 없음 (재화는 맨 위에만)

# ── 1. 모양 ──
CSS = r'''#outg .mid{flex:1;min-height:0;position:relative;display:flex;flex-direction:column}
#outg .map{flex:1 1 0;min-height:0;border-bottom:3px solid #2a3442}
#outg .in{min-width:940px}
#outg .pn{flex:2 1 0;min-height:0;overflow-y:auto;-webkit-overflow-scrolling:touch;background:#161c25}
#outg .pn .sh{max-width:520px;max-height:none;margin:0 auto;border-radius:0;border-top:0;background:transparent;overflow:visible;padding:12px 16px 14px}
#outg .pn .hd .df{font-weight:900;color:#7fb0ff}#outg .pn .hd .df.n{color:#ffd34d}#outg .pn .hd .df.h{color:#ff8a80}
#outg .pn .go{position:sticky;bottom:10px;z-index:2;box-shadow:0 4px 0 #8a4205,0 -12px 14px 10px #161c25}#outg .pn .go:disabled{box-shadow:0 4px 0 #20262f,0 -12px 14px 10px #161c25}
#outg .pn .bs{display:grid;grid-template-columns:112px 1fr;column-gap:12px;align-items:center}#outg .pn .bs .k{grid-column:1/3}#outg .pn .bs img{grid-row:2/4;width:112px;height:86px;object-fit:cover;margin:0}#outg .pn .bs .bn{align-self:end}#outg .pn .bs .bbt{align-self:start}
#outg .bd.full{inset:0;z-index:5;background:#161c25;display:block}
#outg .bd.full .sh{max-width:520px;height:100%;max-height:100%;margin:0 auto;border-radius:0;border-top:0}
#outg .bt{position:relative;left:auto;right:auto;bottom:auto;flex:none;z-index:6;pointer-events:auto;padding:9px 8px calc(11px + env(safe-area-inset-bottom,0px));background:#0d1117;border-top:2px solid #222b38}
#outg .bt .ugb.on{transform:translateY(3px);box-shadow:0 0 0 3px #fff,0 0 16px rgba(255,255,255,.5)}
#outg .top .tb.on{border-color:#fff;background:#2a3648}
#outg .hint{top:calc(33.333% - 22px);bottom:auto;font-size:11px;z-index:1}
#outg .nd{cursor:pointer}#outg .cb{cursor:pointer;transition:transform .12s}
#outg .cb.sel{border-color:#ffd34d!important;box-shadow:0 0 0 3px rgba(255,211,77,.95),0 0 14px rgba(255,211,77,.85);transform:scale(1.14)}
#outg .cb.lkd{opacity:.55}#outg .cb.lkd::after{content:'🔒';font-size:14px}
#outg .nd.seln .nm{background:#ffd34d;color:#241800}
#outg .bt .trb.bump .bd2{animation:tpbump .5s ease-out}
'''
rep("#outg .sb.rst.on{background:#c62828;color:#fff;border-color:#c62828}\n`;\n", "#outg .sb.rst.on{background:#c62828;color:#fff;border-color:#c62828}\n" + CSS + "`;\n")

# ── 2. 고른 스테이지 · 난이도 — 처음엔 마지막에 했던 곳 (없거나 방금 첫 클리어를 했으면 다음에 할 곳) ──
rep("    let curN = 1; for (const n of [1, 2, 3, 4]) if (okN(n)) curN = n;\n",
    "    let curN = 1; for (const n of [1, 2, 3, 4]) if (okN(n)) curN = n;\n"
    "    const defD = (n) => ['h', 'n', 'e'].find((q) => chUnlocked(n, q) && !cleared(n + q)) || ['h', 'n', 'e'].find((q) => chUnlocked(n, q)) || 'e';   // c678: 그 스테이지에서 다음에 할 난이도\n"
    "    let selN = curN, selD = defD(curN), mode = null;   // c678: 고른 스테이지 (0 = 튜토리얼) · 난이도 / 열린 화면 — null = 스테이지 설명 · 'ug' 성장 · 'set' 설정 (지도 아래 칸) · 'trs' 특성 · 'ehs' 무기 강화 (지도까지 덮는다)\n"
    "    if (anim) { selN = anim.t ? 0 : anim.n; selD = anim.t ? null : anim.d; }   // 클리어 연출 동안은 방금 깬 곳\n"
    "    else { const L = typeof CH_SV.last === 'string' ? CH_SV.last : '', ln = parseInt(L, 10), ld = L.slice(-1); if (ln >= 1 && ln <= 4 && CH_DIF_NM[ld] && chUnlocked(ln, ld)) { selN = ln; selD = ld; } }\n")

# ── 3. 그리기 — 위 재화 줄 · 지도 · 설명 칸 · 아래 탭 ──
OLD_DRAW = cut("    const draw = (keep) => {", "    let sheet = null;\n")
NEW_DRAW = r'''    const draw = (keep) => {
      let h = `<div class="top"><div class="gp">${CH_GENE_I(20)}<span>${CH_SV.genes}</span></div><div class="ttl"><span class="vr">${((document.getElementById('ver') || {}).textContent || '').match(/c\d+/) || ''}</span></div><button class="tb${mode === 'set' ? ' on' : ''}" data-set="1" aria-label="설정">⚙️</button></div><div class="mid"><div class="map"><div class="in">${mapSvg}`;
      NODES.forEach(([x, y], i) => {
        const n = i;
        if (n === 0) { h += `<div class="nd tn${selN === 0 ? ' seln' : ''}" data-tn="1" style="left:${x}%;top:${y}%"><div class="nm">생체 연구소</div><div class="cbx"><i class="cb ${pre.tut ? '' : 'on'}${selN === 0 ? ' sel' : ''}" data-cb="t"></i></div></div>`; return; }   // c520: 튜토리얼 = 지도 첫 깃발 (아웃게임에 왔으면 이미 클리어)
        if (n > 4) { h += `<div class="nd soon" style="left:${x}%;top:${y}%"><div class="nm" style="opacity:0.6">준비 중</div></div>`; return; }
        const ok = okN(n);
        h += `<div class="nd ${ok ? '' : 'lk'} ${n === curN ? 'cur' : ''} ${['e', 'n', 'h'].some((q) => cleared(n + q)) ? 'dn' : ''}${n === selN ? ' seln' : ''}" data-st="${n}" style="left:${x}%;top:${y}%"><div class="nm">${!ok ? '<span class="lkI">🔒 </span>' : ''}${CH_STG_INFO[n].nm}</div><div class="cbx">${['e', 'n', 'h'].map((q) => `<i class="cb ${cleared(n + q) ? 'on' : ''}${ok && !chUnlocked(n, q) ? ' lkd' : ''}${n === selN && q === selD ? ' sel' : ''}" data-cb="${n + q}"></i>`).join('')}</div></div>`;   /* c678: 동그라미 = 난이도 탭 버튼 */
      });
      h += `</div></div><div class="hint">← 지도를 밀어서 둘러보기 →</div><div class="pn"></div></div><div class="bt"><button class="ugb${mode === 'ug' ? ' on' : ''}" data-ug="1"><span class="i">💪</span>성장</button><button class="ugb trb${mode === 'trs' ? ' on' : ''}" data-trs="1"><span class="i">${CH_TP_I(20)}</span>특성${chTpLeft() > 0 ? `<span class="bd2">${chTpLeft()}</span>` : ''}</button><button class="ugb ehb${mode === 'ehs' ? ' on' : ''}" data-ehs="1"><span class="i">${chEnhImg('taser', 20)}</span>무기 강화${chEuCan() > 0 ? `<span class="bd2">${chEuCan()}</span>` : ''}</button></div>`;   /* c678: 아래 탭은 늘 나와 있다 */
      ov.innerHTML = h;
      if (mode !== 'ug' && mode !== 'set') stagePanel();   // 성장 · 설정은 부른 쪽이 곧바로 다시 그린다
      const m = ov.querySelector('.map'), nd = ov.querySelector(selN ? `.nd[data-st="${selN}"]` : '.nd[data-tn]'); if (m && nd && keep === undefined) requestAnimationFrame(() => { m.scrollLeft = Math.max(0, nd.offsetLeft + nd.offsetParent.offsetLeft - m.clientWidth / 2); }); else if (m && keep !== undefined) m.scrollLeft = keep;
    };
'''
rep(OLD_DRAW, NEW_DRAW)

# ── 4. 화면 열고 닫기 · 스테이지 설명 칸 ──
OLD_SHEET = cut("    let sheet = null;\n", "    const chTpFly = (sh) => {")
NEW_SHEET = r'''    let sheet = null;   // 지금 열린 화면 — 성장 · 설정이면 지도 아래 칸(.pn), 특성 · 무기 강화면 지도까지 덮는 판 (스테이지 설명만 떠 있으면 null)
    const closeSheet = () => { if (sheet) { if (!sheet.classList.contains('pn')) sheet.remove(); sheet = null; } };
    const openSheet = (inner, onClick) => { closeSheet();
      const full = mode === 'trs' || mode === 'ehs';
      if (full) { sheet = document.createElement('div'); sheet.className = 'bd full'; (ov.querySelector('.mid') || ov).appendChild(sheet); } else sheet = ov.querySelector('.pn');
      if (!sheet) return;
      sheet.innerHTML = `<div class="sh">${inner}</div>`;
      sheet.onclick = (e) => { const b = e.target.closest('button'); if (!b || b.disabled) return; if (b.classList.contains('x')) { setMode(null); return; } onClick(b); }; };
    const stageHtml = (n, d) => {              // 지도 아래 칸 — 고른 스테이지 · 난이도의 설명 (난이도 탭은 지도의 동그라미가 한다)
      if (!n) return `<div class="hd"><div><div class="t1">튜토리얼</div><div class="t2">생체 연구소</div></div></div><div class="ds">${CH_STORY.t}</div>` +
        `<div class="cd"><div class="k">목표</div><div class="v">생체 실험실을 탈출하라</div></div>` +
        `<div class="cd"><div class="k">보상</div><div class="rw got"><div class="gi">${CH_GENE_I()}500</div><div class="lb">첫 클리어 · 받음 ✓</div></div></div>` +
        `<button class="go" data-go="t">다시 하기</button>`;
      const I = CH_STG_INFO[n], key = n + d, ok = chUnlocked(n, d);
      let h = `<div class="hd"><div><div class="t1">스테이지 ${n} · <span class="df ${d}">${CH_DIF_NM[d]}</span>${cleared(key) ? ' · ★ 클리어' : ''}</div><div class="t2">${I.nm}</div></div></div><div class="ds">${CH_STORY[n]}</div>`;
      h += `<div class="cd"><div class="k">클리어 조건</div><div class="v">${chClrText(d, n)}</div></div>`;
      { const BI = chBossI(n, d); if (n !== 2 || d === 'h') h += `<div class="cd bs"><div class="k">보스</div><img src="${BI[2] === 'bbot' ? CH_BBOT_IMG : CH_BOSS_IMG[BI[2]] || CH_BOSS_IMG.tank}" alt=""><div class="bn">${BI[0]}</div><div class="bbt">${BI[1]}</div></div>`; }   /* c617: 난이도마다 보스 */
      const g = CH_CLR_G[d], got = cleared(key);
      h += `<div class="cd"><div class="k">보상</div><div class="rw ${got ? 'got' : ''}"><div class="gi">${CH_GENE_I()}${g}</div><div class="lb">첫 클리어 · ${CH_TP_I(14)}${CH_TP_CLR}${got ? ' · 받음 ✓' : ''}</div></div></div>`;
      h += `<div class="cd"><div class="k">서브 미션</div>${[0, 1].map((i) => { const dn = !!CH_SV.sub[key + i]; return `<div class="rw ${dn ? 'got' : ''}"><div class="ck" style="border:0;background:none;display:flex;align-items:center;justify-content:center">${CH_DIA(dn, 20)}</div><div class="lb">${chMisTxt(d, i, n)}</div><div class="gi">${CH_GENE_I()}${CH_SUB_G} · ${CH_TP_I(14)}${chTpSub(n, d)}</div></div>`; }).join('')}</div>`;
      h += ok ? `<button class="go" data-go="1">시작하기</button>` : `<button class="go" disabled>🔒 ${chLockWhy(n, d)}</button>`;
      return h;
    };
    const stagePanel = () => { const P = ov.querySelector('.pn'); if (!P) return; P.innerHTML = `<div class="sh">${stageHtml(selN, selD)}</div>`; P.scrollTop = 0;
      P.onclick = (e) => { const b = e.target.closest('button'); if (!b || b.disabled || !b.dataset.go) return;
        if (b.dataset.go === 't') { ov.remove(); tut(); return; }
        CH_UPK.hp = 1 + CH_UP_K * chUpLv('hp'); CH_UPK.ahp = 1 + CH_UP_K * chUpLv('ahp'); CH_UPK.atk = 1 + CH_UP_K * chUpLv('atk');   /* c592 */ CH_SV.last = selN + selD; chSave();   /* c678: 마지막에 한 곳 — 다음에 지도를 열면 여기부터 */ ov.remove(); go(selN, selD); }; };
    const tabOn = () => { for (const b of ov.querySelectorAll('.bt .ugb')) b.classList.toggle('on', !!((b.dataset.ug && mode === 'ug') || (b.dataset.trs && mode === 'trs') || (b.dataset.ehs && mode === 'ehs'))); const t = ov.querySelector('.top .tb'); if (t) t.classList.toggle('on', mode === 'set'); };
    const setMode = (m) => {                   // 탭을 누르면 그 화면으로 바로 넘어가고, 같은 탭을 한 번 더 누르면 닫힌다 (닫히면 지도 아래 칸은 다시 스테이지 설명)
      mode = m && m !== mode ? m : null; closeSheet(); tabOn();
      if (mode === 'ug') upSheet(); else if (mode === 'trs') trSheet(); else if (mode === 'ehs') ehSheet(); else if (mode === 'set') setSheet(); else stagePanel(); };
    const markSel = () => { const k = selN ? selN + selD : 't'; for (const c of ov.querySelectorAll('.cb')) c.classList.toggle('sel', c.dataset.cb === k); for (const x of ov.querySelectorAll('.nd')) x.classList.toggle('seln', selN ? +x.dataset.st === selN : !!x.dataset.tn); };
    const pick = (n, d) => { selN = n; selD = n ? (d || defD(n)) : null; mode = null; closeSheet(); tabOn(); markSel(); stagePanel(); };   // 지도에서 스테이지 · 난이도를 골랐다 → 아래 칸에 그 설명
'''
rep(OLD_SHEET, NEW_SHEET)

# ── 5. 성장 — 게이지를 채워 얻은 특성 포인트는 아래 '특성' 탭으로 날아가 박힌다 (창 안 재화 표시가 없어져서) ──
OLD_FLY = cut("    const chTpFly = (sh) => {", "    const upSheet = (pop, unl) => {")
NEW_FLY = r'''    const chTpFly = (sh) => {   // c678: 게이지 끝 특성 아이콘이 아래 '특성' 탭으로 날아가 박히고, 그때 탭 숫자가 오른다
      const from = sh && sh.querySelector('.ug.pop .ge'), tab = ov.querySelector('.bt .trb'); if (!from || !tab) return;
      let num = tab.querySelector('.bd2'); const n1 = chTpLeft(); if (num) { if (n1 - 1 > 0) num.textContent = n1 - 1; else num.style.visibility = 'hidden'; }
      const to = tab.querySelector('.i') || tab, a = from.getBoundingClientRect(), b = to.getBoundingClientRect(), f = document.createElement('div'); f.className = 'tpfly'; f.innerHTML = CH_TP_I(26);
      Object.assign(f.style, { position: 'fixed', left: a.left + a.width / 2 - 13 + 'px', top: a.top + a.height / 2 - 13 + 'px', zIndex: 3000, pointerEvents: 'none' }); document.body.appendChild(f); from.style.visibility = 'hidden';
      const dx = b.left + b.width / 2 - (a.left + a.width / 2), dy = b.top + b.height / 2 - (a.top + a.height / 2);
      const an = f.animate([{ transform: 'translate(0,0) scale(1)', opacity: 1 }, { transform: `translate(${dx * 0.45}px,${dy * 0.45 - 60}px) scale(1.8)`, opacity: 1, offset: 0.45 }, { transform: `translate(${dx}px,${dy}px) scale(0.7)`, opacity: 1 }], { duration: 620, easing: 'cubic-bezier(.45,0,.55,1)', fill: 'forwards' });
      an.onfinish = () => { f.remove(); if (!tab.isConnected) return; if (!num || !num.isConnected) { num = document.createElement('span'); num.className = 'bd2'; tab.appendChild(num); } num.style.visibility = ''; num.textContent = chTpLeft(); tab.classList.remove('bump'); void tab.offsetWidth; tab.classList.add('bump'); };
    };
'''
rep(OLD_FLY, NEW_FLY)
L_UP1 = line("openSheet(`<div class=\"hd\"><div><div class=\"t2\">성장</div></div><button class=\"x\">✕</button></div><div class=\"ds\">${CH_GENE_I(14)} <b>${CH_SV.genes}</b>")
L_UP2 = line("row('hp', '❤️', '내 체력') + row('ahp', '🧟', '동료 체력') + row('atk', '⚔️', '공격력') + `<div class=\"gh\">5번 채우면 +1")
rep(L_UP1 + "\n" + L_UP2, "      openSheet(row('hp', '❤️', '내 체력') + row('ahp', '🧟', '동료 체력') + row('atk', '⚔️', '공격력'),   /* c678: 제목 · 재화 표시 · 아래 안내 글 없음 (재화는 맨 위에만) */")

# ── 6. 튜토리얼 창은 스테이지 설명 칸이 대신한다 ──
rep(cut("    const tutSheet = () => {", "    const setSheet = () => {"), "")

# ── 7. 누르기 — 아래 탭 · 설정 · 지도의 동그라미와 깃발 ──
OLD_CLICK = cut("    ov.addEventListener('click', (e) => {\n      if (sheet && sheet.contains(e.target)) return;", "    draw(); document.body.appendChild(ov);")
NEW_CLICK = r'''    ov.addEventListener('click', (e) => {
      if ((sheet && sheet.contains(e.target)) || e.target.closest('.pn')) return;   // 열린 화면 · 설명 칸 안은 제 손잡이가 받는다
      const b = e.target.closest('button');
      if (b) { if (b.dataset.ug) setMode('ug'); else if (b.dataset.trs) setMode('trs'); else if (b.dataset.ehs) setMode('ehs'); else if (b.dataset.set) setMode('set'); return; }   // c678: 탭 — 바로 넘어가고, 같은 탭이면 닫힌다
      const nd = e.target.closest('.nd'); if (!nd || nd.classList.contains('soon')) return;
      if (nd.dataset.tn) { pick(0); return; }
      const n = +nd.dataset.st; if (!chUnlocked(n, 'e')) { nd.animate([{ transform: 'translate(-50%,-50%)' }, { transform: 'translate(-46%,-50%)' }, { transform: 'translate(-54%,-50%)' }, { transform: 'translate(-50%,-50%)' }], { duration: 250 }); return; }
      const cb = e.target.closest('.cb'); pick(n, cb ? cb.dataset.cb.slice(-1) : (n === selN ? selD : null));   // 동그라미 = 그 난이도 · 이름 = 그 스테이지에서 다음에 할 난이도
    });
'''
rep(OLD_CLICK, NEW_CLICK)
rep("    if (anim) chOgAnim(ov, anim, pre, () => { anim = null; pre.hide = null; pre.tut = false; pre.lock = null; const m = ov.querySelector('.map'); draw(m ? m.scrollLeft : 0); });",
    "    if (anim) chOgAnim(ov, anim, pre, () => { anim = null; pre.hide = null; pre.tut = false; pre.lock = null; curN = 1; for (const n of [1, 2, 3, 4]) if (okN(n)) curN = n; selN = curN; selD = defD(curN); mode = null; closeSheet(); draw(); });   /* c678: 연출이 끝나면 다음에 할 곳을 고른 채로 */")
pathlib.Path('c678_patch.py').write_text('C678_R = ' + repr(R) + '\n')
print(len(R))
