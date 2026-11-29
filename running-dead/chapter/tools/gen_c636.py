import pathlib
s = pathlib.Path('c635.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c636: 서브 미션 — ① 1-쉬움 동료 50 → 30 (지금 있는 동료 수) ② 왼쪽 위 레벨 옆에 경험치 게이지 · 그 밑에 서브 미션 2개 + 진행도 (노란 마름모)
#   ③ 달성하면 마름모가 노랗게 팡 차고 글씨도 노랗게 (가운데 달성 연출은 그대로) ④ 아웃게임 서브 미션 목록도 노란 마름모
rep("chMisAlly = (n, d) => n === 1 && d === 'e' ? 50 : CH_MIS_T[d][1];", "chMisAlly = (n, d) => n === 1 && d === 'e' ? 30 : CH_MIS_T[d][1];   /* c636: 50 → 30 */\n  const CH_DIA = (on, w = 14) => `<svg viewBox=\"0 0 20 20\" width=\"${w}\" height=\"${w}\" style=\"display:block;flex:none\"><path d=\"M10 1.6 18.4 10 10 18.4 1.6 10z\" fill=\"${on ? '#ffd34d' : '#101318'}\" stroke=\"#ffd34d\" stroke-width=\"2.2\" stroke-linejoin=\"round\"/></svg>`;   /* c636: 서브 미션 표시 — 노란 마름모 (달성하면 채워진다) */")
rep("<div class=\"ck ${dn ? 'on' : ''}\">${dn ? '✓' : ''}</div>", "<div class=\"ck\" style=\"border:0;background:none;display:flex;align-items:center;justify-content:center\">${CH_DIA(dn, 20)}</div>")
rep("  function chRunTick(dt) {                     // c505: 판 시간 · 서브 미션 · 끼인 특공대 풀기\n    chRunT += dt;\n",
"""  let chMisEl = null;
  function chMisShort(i) {                     // c636: 왼쪽 위에 쓰는 짧은 서브 미션 + 진행도
    if (CH_TYPEB) return chMisTxt(CH_DIF, i);
    if (i) { const N = chMisAlly(CH_STG, CH_DIF); return `동료 ${chMis[1].done ? N : Math.min(N, Math.max(0, zombies.length - 1))}/${N}`; }
    const ch = chMisChest(CH_STG, CH_DIF); if (ch) return `보물상자 ${Math.min(ch, chChestN)}/${ch}`;
    const left = Math.max(0, CH_MIS[0][1] * 60 - chRunT), mm = Math.floor(left / 60), ss = Math.floor(left % 60);
    return `경보 '${LEVEL_NAME[CH_MIS[0][0] - 1]}' 도달` + (chMis[0].done ? '' : ` · ${mm}:${ss < 10 ? '0' : ''}${ss}`);
  }
  function chMisHud() {
    if (!chMisEl) {
      const st = document.createElement('style');
      st.textContent = '#lvbox{display:flex;align-items:center;gap:6px}#lvbox .bar{margin-top:0}#chmis{position:absolute;left:max(16px, env(safe-area-inset-left, 0px));top:calc(25px + env(safe-area-inset-top, 0px));z-index:4;pointer-events:none;font:800 10px/1 system-ui,sans-serif;color:#e8ecf2;text-shadow:0 1px 3px rgba(0,0,0,0.9)}#chmis .r{display:flex;align-items:center;gap:4px;margin-bottom:3px}#chmis .r.on{color:#ffd34d}#chmis .r.pop svg{animation:misdia .55s cubic-bezier(.2,1.8,.4,1)}@keyframes misdia{0%{transform:scale(.3)}60%{transform:scale(1.9)}100%{transform:scale(1)}}#gene{top:calc(57px + env(safe-area-inset-top, 0px))!important}';
      document.head.appendChild(st);
      chMisEl = document.createElement('div'); chMisEl.id = 'chmis'; stage.appendChild(chMisEl); chMisEl.innerHTML = '<div class="r"></div><div class="r"></div>';
    }
    for (let i = 0; i < 2; i++) { const r = chMisEl.children[i], on = !!chMis[i].done, t = chMisShort(i), key = (on ? 1 : 0) + t;
      if (r.dataset.k === key) continue;
      const was = r.dataset.on === '1'; r.dataset.k = key; r.dataset.on = on ? '1' : '0';
      r.innerHTML = CH_DIA(on, 11) + '<span>' + t + '</span>'; r.classList.toggle('on', on);
      if (on && !was) { r.classList.remove('pop'); void r.offsetWidth; r.classList.add('pop'); } }
  }
  function chRunTick(dt) {                     // c505: 판 시간 · 서브 미션 · 끼인 특공대 풀기
    chRunT += dt;
    chMisHud();   // c636
""")
pathlib.Path('c636_patch.py').write_text('C636_R = ' + repr(R) + '\n')
print(len(R))
