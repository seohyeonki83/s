import pathlib
s = pathlib.Path('c1478.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# --- 1. 짧은 설명 + 돋보기 자세한 설명
i = s.index("  const CH_CG_D = { wrestler:"); j = s.index('\n', i)
rep(s[i:j], """  const CH_CG_D = { wrestler: '각성 주사로 덩치 좀비가 되면 각성 주사 무기 강화 +2', homeless: '주변 적에게 초당 1 데미지', madsci: '분열세포 확률 +20% · 새끼 좀비 산성 폭발 확률 +20%', gun: '20초마다 총을 발사합니다 · 테이저건 무기 강화 +1', tycoon: '현금 사용 시 10% 확률로 보석 1개 · 현금 무기 강화 +1', chemist: '보호가스 무기 강화 +1 · 보호가스 안에서 다른 무기 쿨타임 회복 속도 50% 상승', champ: '일반 공격 10% 확률로 2초 기절', fighter: '분노 바이러스 무기 강화 +2', shoes: '덮치기 거리 ×1.5 · 근접 공격 10% 회피', inventor: '무기를 얻을 때 확률로 강화 1~3단계가 붙은 채로 획득' };   /* c1479: 짧은 설명 */
  const CH_CG_DL = {   /* c1479: 돋보기 — 자세한 설명 */
    wrestler: '각성 주사를 맞고 덩치 좀비로 변이해 있는 동안, 각성 주사에서 해금된 덩치 무기 특성(덩치 스플래시 · 덩치 힘)이 모두 +2단계 올라갑니다. 최대 10단계를 넘지 않습니다. 히드라 좀비일 때는 적용되지 않습니다.',
    homeless: '1초마다 내 공격거리 안에 있는 모든 적에게 부식 데미지 1을 줍니다. 사람뿐 아니라 로봇 · 드론 · 보스 차량 같은 기계, 문 · 벽 · 사물 · 건물도 부식됩니다. 데미지는 내 공격력이 오르면 같이 오릅니다.',
    madsci: '분열세포 장비가 있으면 분열세포가 터질 확률이 20%p 올라갑니다 (최대 50% → 70%). 산성 폭발 장비가 있으면 새끼 좀비가 죽을 때 산성 폭발을 일으킬 확률이 20%p 올라갑니다. 해당 장비가 없으면 효과가 없습니다.',
    gun: '20초마다 내 시야 안의 적 하나에게 총을 발사합니다. 발사 2초 전부터 나에게서 레이저가 나가 대상을 조준하고, 한 번 조준한 대상은 죽거나 사라지거나 시야 밖으로 나가기 전에는 바뀌지 않습니다. 데미지는 내 일반 공격의 3배이고 반드시 맞습니다. 대상 순서는 테이저건과 같습니다 (드론이 가장 먼저). 발사할 때 대상이 없으면 그 발은 쏘지 않습니다.<br><br>또한 테이저건에서 해금된 모든 무기 특성이 +1단계 올라갑니다 (최대 10단계).',
    tycoon: '현금을 사용할 때마다 10% 확률로 보석 1개가 튀어나옵니다. 주우면 바로 보석에 더해집니다.<br><br>또한 현금에서 해금된 모든 무기 특성이 +1단계 올라갑니다 (최대 10단계).',
    chemist: '보호가스에서 해금된 모든 무기 특성이 +1단계 올라갑니다 (최대 10단계).<br><br>또한 내가 보호가스 안에 있는 동안 보호가스를 뺀 다른 모든 무기의 쿨타임 회복 속도가 50% 빨라집니다 (각성 주사 충전 포함).',
    champ: '내 일반 공격이 10% 확률로 적을 2초 동안 기절시킵니다. 기절한 적은 머리 위에 별이 돌며 움직이지도 공격하지도 못합니다. 보스 · 보스 차량 · 드론 · 핵도 2초 동안 기절하고, 핵은 그동안 스킬 쿨타임이 멈춥니다. 돌진 중인 보스 차량은 돌진을 마저 한 뒤 남은 기절 시간만큼 멈춥니다. 공장 같은 건물은 기절하지 않습니다.',
    fighter: '분노 바이러스에서 해금된 모든 무기 특성이 +2단계 올라갑니다 (최대 10단계).',
    shoes: '내가 적을 덮칠 수 있는 거리가 1.5배로 늘어납니다.<br><br>또한 적이 나를 직접 때리는 근접 공격을 10% 확률로 피합니다 (MISS). 돌진 · 차에 치이기 · 폭발 · 총 같은 공격은 피하지 못합니다.',
    inventor: '판 안에서 새 무기를 얻을 때 확률로 강화된 채로 얻습니다.<br>50% 강화 없음 · 30% 1단계 · 15% 2단계 · 5% 3단계' };""")
rep('<div class="chds">${g.length ? g.map((k) => `<div class="chab"><b>${CH_CG[k][0]}</b> ${CH_CG_D[k]}</div>`)',
    '<div class="chds">${g.length ? g.map((k) => `<div class="chab"><div class="chah"><b>${CH_CG[k][0]}</b><button class="chzm" data-chz="${k}"><svg viewBox="0 0 24 24" width="13" height="13" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5 21 21"/></svg></button></div>${CH_CG_D[k]}</div>`)')
rep("if (b.dataset.cid !== undefined) { const l = sheet",
    "if (b.dataset.chz) { const k = b.dataset.chz, x = document.createElement('div'); x.className = 'ezm'; x.innerHTML = `<div class=\"bx\" style=\"--c:#ffd34d\"><div class=\"t\" style=\"margin:0\"><b>${CH_CG[k][0]}</b><div style=\"margin-top:8px;font:700 14px/1.55 system-ui;color:#d9e1ec;word-break:keep-all\">${CH_CG_DL[k]}</div></div></div>`; x.onpointerdown = (e) => { e.stopPropagation(); x.remove(); }; ov.appendChild(x); if (x.animate) x.firstChild.animate([{ transform: 'scale(.85)', opacity: 0 }, { transform: 'scale(1)', opacity: 1 }], { duration: 160, easing: 'ease-out' }); return; }   /* c1479: 돋보기 — 자세한 설명 */\n        if (b.dataset.cid !== undefined) { const l = sheet")
rep("#outg .chds .chab b{color:#ffd34d;font-weight:900}",
    "#outg .chds .chab b{color:#ffd34d;font-weight:900}#outg .chds .chah{display:flex;align-items:center;gap:6px;margin-bottom:1px}#outg .chds .chzm{flex:none;margin-left:auto;width:24px;height:22px;border-radius:7px;background:#2a3442;color:#c9d1dc;display:flex;align-items:center;justify-content:center;padding:0}")

# --- 2. 캐릭터 무기 강화 보너스 — 판 안 · 아웃게임 강화창 게이지에 같이
rep("  let chEuB = {}, chChr = new Set(), chGainQ = false;",
    "  let chEuB = {}, chChr = new Set(), chGainQ = false;\n"
    "  const chEuBFor = (S) => { const M = {}, B = { taser: S.has('gun') ? 1 : 0, cash: S.has('tycoon') ? 1 : 0, gas: S.has('chemist') ? 1 : 0, fury: S.has('fighter') ? 2 : 0 };   /* c1479: 직업들이 주는 무기 강화 보너스 (해금된 특성만) */\n"
    "    for (const k of Object.keys(B)) if (B[k]) (CH_EU[k] || []).forEach((u, i) => { if (chEuOpen(k, i)) M[u.id] = B[k]; });\n"
    "    if (S.has('wrestler')) (CH_EU.awaken || []).forEach((u, i) => { if (chEuOpen('awaken', i) && /_(spl|pow)$/.test(u.id)) M[u.id] = 2; });\n"
    "    return M; };\n"
    "  const chEuBMe = () => { const c = chCharUse(); return chEuBFor(new Set(c && c.g ? c.g : [])); };   // 지금 고른 캐릭터")
rep("""    const c = chCharUse(); chChr = new Set(c && c.g ? c.g : []); chEuB = {};
    const B = { taser: chChr.has('gun') ? 1 : 0, cash: chChr.has('tycoon') ? 1 : 0, gas: chChr.has('chemist') ? 1 : 0, fury: chChr.has('fighter') ? 2 : 0 };
    for (const k of Object.keys(B)) if (B[k]) (CH_EU[k] || []).forEach((u, i) => { if (chEuOpen(k, i)) chEuB[u.id] = B[k]; });   // 고른(열린) 능력만
    if (chChr.has('wrestler')) (CH_EU.awaken || []).forEach((u, i) => { if (chEuOpen('awaken', i) && /_(spl|pow)$/.test(u.id)) chEuB[u.id] = 2; });   // 덩치일 때 쓰는 각성 능력 (스플래시 · 힘)""",
    """    const c = chCharUse(); chChr = new Set(c && c.g ? c.g : []); chEuB = chEuBFor(chChr);   /* c1479 */""")
rep("const L = chEu(u.id), mx = L >= 10, T = CH_EU2[ehSel][i], why = chEuWhy(ehSel, i);",
    "const L = chEu(u.id), mx = L >= 10, T = CH_EU2[ehSel][i], why = chEuWhy(ehSel, i), Bn = on ? Math.min(10 - L, chEuBMe()[u.id] || 0) : 0, E = L + Bn;   /* c1479: 캐릭터 보너스 (파란 칸) */")
rep("<div class=\"lv\">${on ? (mx ? 'MAX' : L + '/10') : ''}</div>",
    "<div class=\"lv\">${on ? (mx ? 'MAX' : L + '/10') + (Bn ? `<span class=\"bn\">+${Bn}</span>` : '') : ''}</div>")
rep("<i class=\"${j < L ? 'on' : ''}\"></i>`).join('')}</div>` : ''}",
    "<i class=\"${j < L ? 'on' : j < E ? 'bn' : ''}\"></i>`).join('')}</div>${Bn ? `<div class=\"bnt\">캐릭터 보너스 +${Bn}</div>` : ''}` : ''}")
rep("<div><span>지금</span>${T.v(L)}</div><div><span>다음</span>${mx ? '-' : T.v(L + 1)}</div>",
    "<div><span>지금</span>${T.v(E)}</div><div><span>다음</span>${mx ? '-' : T.v(Math.min(10, E + 1))}</div>")
rep("L = chEuOpen(ehSel, i) ? chEu(u.id) : 0;", "L = chEuOpen(ehSel, i) ? Math.min(10, chEu(u.id) + (chEuBMe()[u.id] || 0)) : 0;   /* c1479: 캐릭터 보너스 포함 */")
rep("#outg .ehc .g10 i.on{background:#5fd38f;box-shadow:0 0 0 1px #5fd38f,0 0 6px rgba(95,211,143,.5)}",
    "#outg .ehc .g10 i.on{background:#5fd38f;box-shadow:0 0 0 1px #5fd38f,0 0 6px rgba(95,211,143,.5)}#outg .ehc .g10 i.bn{background:#4fd6ff;box-shadow:0 0 0 1px #4fd6ff,0 0 6px rgba(79,214,255,.55)}#outg .ehc .lv .bn{color:#4fd6ff;margin-left:4px}#outg .ehc .bnt{margin:-4px 0 6px;font:900 11px system-ui;color:#4fd6ff}")
pathlib.Path('c1479_patch.py').write_text('C1479_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
