import pathlib, re
s = pathlib.Path('c1021.mjs').read_text()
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

# ── c1022: 무기 돋보기 — 위에 고정: 판 안에서 안 변하는 기본 수치 (쿨타임 · 장탄 · 강화제로 연 능력) / 아래 스크롤: 판 안 강화 처음 ~ 10단계 ──
rep("(n) => `공격·이동 속도 ×${chEuF(chFuryK(n))} · ${chEuF(chFuryDur())}초 · 쿨타임 ${Math.round(chFuryCd())}초`",
    "(n) => `공격·이동 속도 ×${chEuF(chFuryK(n))}`   /* c1022: 판 안에서 크는 것만 (지속 · 쿨타임은 기본 수치 칸) */")
rep("    ov.innerHTML = `<div class=\"big\">${d.icon}</div><div class=\"t\">${d.name}</div><div class=\"ds\">${itemDesc(kind)}<div class=\"up\">${lvText(kind)}</div></div>`;",
    "    if (CHAPTER && !d.passive) { ov.innerHTML = chWpInfo(kind); ov.style.paddingTop = 'calc(5% + env(safe-area-inset-top, 0px))'; openMenu(ov, '닫기'); { const w = ov.querySelector('.wlv'), b = ov.querySelector('.okBtn'); if (w && b) w.style.maxHeight = Math.max(110, b.getBoundingClientRect().top - 30 - w.getBoundingClientRect().top) + 'px'; const cur = w && w.querySelector('.on'); if (cur) w.scrollTop = cur.offsetTop - w.offsetTop - (w.clientHeight - cur.offsetHeight) / 2; } return; }   // c1022: 무기\n"
    "    ov.innerHTML = `<div class=\"big\">${d.icon}</div><div class=\"t\">${d.name}</div><div class=\"ds\">${itemDesc(kind)}<div class=\"up\">${lvText(kind)}</div></div>`;")
rep("  function showInfo(kind) {",
    "  function chWpFix(k) {                       // c1022: 판 안에서 안 변하는 수치 [이름, 값] — 쿨타임 · 장탄 · 아웃게임 강화(연 것만)\n"
    "    const s = (v) => chEuF(v) + '초', E = (id) => chEu(id), P = (id, a, b) => chEuF(chEuNew(id, a, b)), R = [];\n"
    "    if (k === 'awaken') R.push(['가득 충전', s(40 * (1 - bookCut()))], ['회복', '최대 체력의 최대 20%']);\n"
    "    else R.push([k === 'taser' || k === 'mutate' ? '쿨타임 (한 발)' : '쿨타임', s(itemReload(k))]);\n"
    "    if (k === 'taser' || k === 'mutate') R.push(['장탄', itemMax(k) + '발']);\n"
    "    if (k === 'fury') { R.push(['지속', s(chFuryDur())]); if (E('fury_ls')) R.push(['흡혈', '한 대마다 최대 체력의 ' + P('fury_ls', 0.5, 2) + '%']); if (E('fury_crit')) R.push(['치명타', P('fury_crit', 5, 20) + '% · 피해 2배']); }\n"
    "    if (k === 'taser') { R.push(['감전', s(2 + 0.3 * E('taser_dur'))]); if (E('taser_aoe')) R.push(['방전', '범위 ' + chEuF(1 + 2 * (E('taser_aoe') - 1) / 9) + '칸']); if (E('taser_mal')) R.push(['오작동', Math.round(10 + 20 * (E('taser_mal') - 1) / 9) + '%']); if (E('taser_fol')) R.push(['오작동 유지', Math.round(30 + 90 * (E('taser_fol') - 1) / 9) + '초 따라옴']); }\n"
    "    if (k === 'cash') { if (E('cash_str')) R.push(['추가 유혹', '+' + s(0.6 * E('cash_str'))]); if (E('cash_mach')) R.push(['기계 유혹', Math.round(30 + 70 * (E('cash_mach') - 1) / 9) + '%']); if (E('cash_spd')) R.push(['광적인 집착', '달려오는 속도 +' + 20 * E('cash_spd') + '%']); if (E('cash_boss')) R.push(['보스 유혹', Math.round(30 + 70 * (E('cash_boss') - 1) / 9) + '%']); }\n"
    "    if (k === 'bomb') { R.push(['산성', s(4 + 0.6 * E('bomb_dur'))]); if (E('bomb_stk')) R.push(['끈적임', P('bomb_stk', 20, 90) + '% 느려짐']); if (E('bomb_baby')) R.push(['새끼 번식', P('bomb_baby', 20, 50) + '%']); if (E('bomb_heal')) R.push(['포식', '회복 +' + Math.round(100 * chEuNew('bomb_heal', 0.2, 1.0)) + '%']); }\n"
    "    if (k === 'mutate' || k === 'awaken') { if (E(k + '_spl')) R.push(['덩치 범위 공격', '거리 ×' + (0.2 * E(k + '_spl')).toFixed(1)]); if (E(k + '_rng')) R.push(['히드라 사거리', '+' + 5 * E(k + '_rng') + '%']); if (E(k + '_pow')) R.push(['덩치 힘', '+' + chEuF(0.3 * E(k + '_pow'))]); if (E(k + '_eva')) R.push(['히드라 회피', P(k + '_eva', 5, 30) + '%']); }\n"
    "    return R;\n"
    "  }\n"
    "  function chWpInfo(k) {                      // c1022: 무기 돋보기 창\n"
    "    const d = ITEM[k], n = Math.min(lv(k), chLvMax(k)), mx = chLvMax(k), col = d.col || '#5fd38f';\n"
    "    const fix = chWpFix(k).map(([a, b]) => `<div style=\"display:flex;justify-content:space-between;gap:12px;padding:3px 0\"><span style=\"color:#9aa6b8\">${a}</span><b style=\"color:#fff;font-weight:800;text-align:right\">${b}</b></div>`).join('');\n"
    "    const rows = Array.from({ length: mx + 1 }, (_, i) => `<div class=\"${i === n ? 'on' : ''}\" style=\"display:flex;align-items:center;gap:10px;padding:8px 10px;margin:0 0 5px;border-radius:9px;${i === n ? 'background:rgba(95,211,143,.16);box-shadow:inset 0 0 0 2px #5fd38f' : 'background:rgba(255,255,255,.05)'};${i < n ? 'opacity:.5' : ''}\"><span style=\"flex:none;width:46px;font:800 13px/1.2 var(--font);color:${i === n ? '#5fd38f' : '#9aa6b8'}\">${i ? i + '단계' : '처음'}</span><span style=\"font:700 14px/1.35 var(--font);color:#fff\">${CH_STAT[k] ? CH_STAT[k](i) : statLine(k, i)}</span></div>`).join('');\n"
    "    return `<div class=\"big\" style=\"font-size:52px\">${d.icon}</div><div class=\"t\" style=\"margin-top:6px;font-size:21px\">${d.name}</div>` +\n"
    "      `<div class=\"ds\" style=\"margin-top:12px;width:calc(100% - 44px);box-sizing:border-box\"><div class=\"main\" style=\"font-size:16px\">${ITEM_TEXT[k][0]}</div>` +\n"
    "      `<div style=\"margin-top:10px;padding-top:8px;border-top:1px solid rgba(255,255,255,.15);font:600 14px/1.4 var(--font)\"><div style=\"font:800 12px/1 var(--font);color:${col};margin-bottom:5px\">기본 수치</div>${fix}</div>` +\n"
    "      `<div style=\"margin-top:10px;padding-top:8px;border-top:1px solid rgba(255,255,255,.15)\"><div style=\"font:800 12px/1 var(--font);color:${col};margin-bottom:7px\">판 안 강화</div><div class=\"wlv\" style=\"overflow-y:auto;-webkit-overflow-scrolling:touch;pointer-events:auto;touch-action:pan-y\">${rows}</div></div></div>`;\n"
    "  }\n"
    "  function showInfo(kind) {")

pathlib.Path('c1022_patch.py').write_text('C1022_R = ' + repr(R) + '\n')
print(len(R))
