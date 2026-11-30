import pathlib
s = pathlib.Path('c661.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c662: 서브 미션 HUD — 숫자만 (상자 n/N · 동료 n/N · 시간 = 남은 초가 줄어든다) + 앞에 종류 아이콘 · 두 줄 앞에 돋보기 하나 → 누르면 자세한 설명 창 (닫기)
OLD_SHORT = s[s.index("  function chMisShort(i) {"):s.index("  function chMisHud() {")]
rep(OLD_SHORT, r'''  const CH_MIS_CHEST = '<svg viewBox="0 0 24 20" class="mi"><rect x="2" y="8" width="20" height="10" rx="1.5" fill="#8a5a2b" stroke="#3b2410" stroke-width="1.6"/><path d="M2 9.5V7a5 5 0 0 1 5-5h10a5 5 0 0 1 5 5v2.5z" fill="#a8703a" stroke="#3b2410" stroke-width="1.6"/><path d="M2 9.5h20" stroke="#ffd34d" stroke-width="2"/><rect x="10" y="7.6" width="4" height="5" rx="1" fill="#ffd34d" stroke="#3b2410" stroke-width="1"/></svg>';   // c662: 작은 보물상자
  const CH_MIS_ZOMB = '<span class="mi me">🧟</span>', CH_MIS_CLK = '<span class="mi me">⏱️</span>';   // c662: 동료 = 좀비 얼굴 · 시간 = 타임어택 시계
  function chMisKind(i) {                       // c662: 'chest' · 'ally' · 'time'
    if (CH_TYPEB) return 'time';
    if (i) return 'ally';
    return chMisChest(CH_STG, CH_DIF) ? 'chest' : 'time';
  }
  function chMisLeft(i) {                       // c662: 시간 미션 — 남은 초
    const lim = CH_TYPEB ? CH_MIS_B[CH_DIF][i] * 60 : CH_MIS[0][1] * 60;
    return Math.max(0, lim - chRunT);
  }
  function chMisShort(i) {                     // c636 · c662: 왼쪽 위 — 숫자만
    const k = chMisKind(i), m = chMis[i];
    if (k === 'ally') { const N = chMisAlly(CH_STG, CH_DIF); return `${m.done ? N : Math.min(N, Math.max(0, zombies.length - 1))}/${N}`; }
    if (k === 'chest') { const ch = chMisChest(CH_STG, CH_DIF); return `${m.done ? ch : Math.min(ch, chChestN)}/${ch}`; }
    if (m.done) { if (m.prev) return '✓'; if (m.fz === undefined) m.fz = Math.ceil(chMisLeft(i)); return String(m.fz); }   // 이번 판에 해냈으면 그때 남은 초에서 멈춘다 · 이미 받은 미션은 ✓
    return String(Math.ceil(chMisLeft(i)));
  }
  const chMisIcon = (i) => { const k = chMisKind(i); return k === 'chest' ? CH_MIS_CHEST : k === 'ally' ? CH_MIS_ZOMB : CH_MIS_CLK; };
  function chMisInfo() {                       // c662: 돋보기 — 서브 미션 자세히 (게임 멈춤 · 닫기)
    if (!canMenu()) return;
    const ov = document.createElement('div'); ov.id = 'acq'; ov.className = 'info';
    const rows = [0, 1].map((i) => { const m = chMis[i], k = chMisKind(i), fail = !m.done && k === 'time' && chMisLeft(i) <= 0;
      const st = m.done ? (m.prev ? '이미 받음' : '달성!') : fail ? '실패' : k === 'time' ? `남은 시간 ${Math.floor(chMisLeft(i) / 60)}:${String(Math.floor(chMisLeft(i) % 60)).padStart(2, '0')}` : '진행 중 ' + chMisShort(i);
      return `<div style="display:flex;align-items:center;gap:10px;text-align:left;margin:12px 0;font:800 17px/1.3 system-ui,sans-serif;color:${m.done ? '#ffd34d' : '#fff'}"><span style="font-size:22px;display:flex">${chMisIcon(i)}</span><div><div>${chMisTxt(CH_DIF, i)}</div><div style="font-size:14px;color:${m.done ? '#ffd34d' : fail ? '#ff6a6a' : '#b9c2cf'}">${st}</div></div></div>`; }).join('');
    ov.innerHTML = `<div class="big">${CH_MIS_MAG}</div><div class="t">서브 미션</div><div class="ds" style="display:inline-block">${rows}</div>`;
    openMenu(ov, '닫기');
  }
  const CH_MIS_MAG = '<svg viewBox="0 0 24 24" width="1em" height="1em"><circle cx="10" cy="10" r="6" fill="none" stroke="#e8eef5" stroke-width="3"/><path d="M14.5 14.5 20 20" stroke="#e8eef5" stroke-width="3.4" stroke-linecap="round"/></svg>';
''')
OLD_HUD_ST = "#chmis{position:absolute;left:max(16px, env(safe-area-inset-left, 0px));top:calc(25px + env(safe-area-inset-top, 0px));z-index:4;pointer-events:none;font:800 15px/1 system-ui,sans-serif;color:#e8ecf2;text-shadow:0 1px 3px rgba(0,0,0,0.9)}#chmis .r{display:flex;align-items:center;gap:6px;margin-bottom:5px}"
rep(OLD_HUD_ST, "#chmis{position:absolute;left:max(16px, env(safe-area-inset-left, 0px));top:calc(25px + env(safe-area-inset-top, 0px));z-index:4;pointer-events:none;font:800 15px/1 system-ui,sans-serif;color:#e8ecf2;text-shadow:0 1px 3px rgba(0,0,0,0.9);display:flex;align-items:stretch;gap:7px}#chmis .mg{pointer-events:auto;flex:none;width:36px;border-radius:10px;background:rgba(22,22,28,0.85);border:1px solid rgba(255,255,255,0.4);display:flex;align-items:center;justify-content:center;font-size:22px;touch-action:manipulation}#chmis .rs{display:flex;flex-direction:column;justify-content:center;gap:5px}#chmis .r{display:flex;align-items:center;gap:6px}#chmis .mi{height:15px;width:auto;flex:none;display:block}#chmis .mi.me{font-size:15px;line-height:15px;height:15px;text-shadow:none}#chmis .r.bad{color:#ff6a6a}")
rep("#chmis .r.pop svg{animation:misdia", "#chmis .r.pop .mi{animation:misdia")
rep("chMisEl = document.createElement('div'); chMisEl.id = 'chmis'; stage.appendChild(chMisEl); chMisEl.innerHTML = '<div class=\"r\"></div><div class=\"r\"></div>';",
    "chMisEl = document.createElement('div'); chMisEl.id = 'chmis'; stage.appendChild(chMisEl); chMisEl.innerHTML = '<div class=\"mg\">' + CH_MIS_MAG + '</div><div class=\"rs\"><div class=\"r\"></div><div class=\"r\"></div></div>';   /* c662: 돋보기 + 두 줄 */\n      chMisEl.firstChild.addEventListener('pointerdown', (e) => { e.stopPropagation(); e.preventDefault(); chMisInfo(); });")
rep("    for (let i = 0; i < 2; i++) { const r = chMisEl.children[i], on = !!chMis[i].done, t = chMisShort(i), key = (on ? 1 : 0) + t;",
    "    for (let i = 0; i < 2; i++) { const r = chMisEl.lastChild.children[i], on = !!chMis[i].done, t = chMisShort(i), bad = !on && chMisKind(i) === 'time' && chMisLeft(i) <= 0, key = (on ? 1 : 0) + (bad ? 'x' : '') + t;   /* c662 */")
rep("      r.innerHTML = CH_DIA(on, 17) + '<span>' + t + '</span>';   /* c644 */ r.classList.toggle('on', on);",
    "      r.innerHTML = chMisIcon(i) + '<span>' + t + '</span>';   /* c662: 종류 아이콘 + 숫자 */   /* c644 */ r.classList.toggle('on', on); r.classList.toggle('bad', bad);")
pathlib.Path('c662_patch.py').write_text('C662_R = ' + repr(R) + '\n')
print(len(R))
