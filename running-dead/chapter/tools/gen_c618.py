import pathlib
s = pathlib.Path('c617.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))

# ── 특성: 딱 4개 · 각 10단계 · 비용 5 · 6 · … · 14 ──
rep("  const chTrait = (k) => (CH_SV.tr || {})[k] || 0;\n  const CH_TR_MAX = 20;   // c594: 최대 20단계",
    "  const CH_TR_ON = ['start', 'str', 'amp', 'wpn'];   /* c618: 특성은 이 4개뿐 — 나머지(옛 특성)는 0으로 본다 */\n  const chTrait = (k) => CH_TR_ON.includes(k) ? Math.min(10, (CH_SV.tr || {})[k] || 0) : 0;\n  var chAmpAcc = 0;   /* c618: 유전자 증폭 — 소수 몫을 모아 둔다 */\n  const chWpnMax = () => Math.min(13, 3 + chTrait('wpn'));   /* c618: 무기 강화 한도 = 3 + 무기 해금 단계 (최대 13) */\n  const CH_TR_MAX = 10;   // c618: 최대 10단계")
rep("const chTpLeft = () => chTpAll() - Object.values(CH_SV.tr || {}).reduce((n, lv) => n + 5 * lv + lv * (lv - 1) / 2, 0);",
    "const chTpLeft = () => chTpAll() - CH_TR_ON.reduce((n, k) => { const lv = chTrait(k); return n + 5 * lv + lv * (lv - 1) / 2; }, 0);   /* c618: 지금 있는 4개만 (옛 특성에 쓴 포인트는 돌려받는다) */")
rep("const chStrB = () => 0.075 * chTrait('str');", "const chStrB = () => 0.15 * chTrait('str');   /* c618: 단계마다 +0.15 (10단계 1.5) */")
old_trd = s[s.index("    { k: 'start', ic: '🧟', nm: '시작 동료'"):s.index("  ];\n  const CH_DIF_NM")]
rep(old_trd, """    { k: 'start', ic: '🧟', nm: '시작 동료', fx: (L) => { const n = Math.ceil(L / 2), m = L && L % 2 === 0 ? 1 : 0;   /* c618: 1단계마다 한 칸 (일반 1 → 일반 1 + 새끼 1 → 일반 2 …) · 10단계 = 일반 5 + 새끼 1 */ return L ? '판 시작 시 ' + [n ? '일반 좀비 ' + n : '', m ? '새끼 좀비 1' : ''].filter(Boolean).join(' + ') : '없음'; } },
    { k: 'str', ic: '🦾', nm: '괴력', fx: (L) => `내 미는 힘 +${+(0.15 * L).toFixed(2)}` },
    { k: 'amp', ic: '🧬', nm: '유전자 증폭', fx: (L) => `사람 감염 유전자 +${2 * L}%` },
    { k: 'wpn', ic: '🔓', nm: '무기 해금', fx: (L) => `무기 강화 한도 ${3 + L}단계` },
""")
old_desc = s[s.index("      start: '판을 시작할 때 동료 좀비를 데리고 시작합니다."):s.index("      leech: '")]
rep(old_desc, "      start: '판을 시작할 때 동료 좀비를 데리고 시작합니다. 1단계마다 한 칸씩 늘어납니다. 일반 1 → 일반 1 + 새끼 1 → 일반 2 → 일반 2 + 새끼 1 … 순서입니다. 새끼 좀비는 사람을 덮치거나 감염시키지 못하고 때리기만 합니다. 10단계면 일반 좀비 5마리와 새끼 좀비 1마리와 함께 시작합니다.',\n      amp: '사람을 감염시킬 때 얻는 유전자가 늘어납니다. 단계마다 2%씩, 10단계면 20% 더 받습니다. 클리어 보상 · 서브 미션 보상 · 기계나 차량을 부숴서 얻는 유전자에는 붙지 않습니다.',\n      wpn: '판 안에서 무기(테이저 · 현금 · 자폭 스위치 · 변이 주사 · 각성 주사)를 강화할 수 있는 한도가 늘어납니다. 처음 한도는 3단계이고, 단계마다 1씩 늘어 10단계면 13단계까지 강화합니다. 11~13단계는 아직 효과가 정해지지 않아 10단계 효과가 그대로 유지됩니다. 장비는 이 특성과 상관없이 10단계까지입니다.',\n")
rep("    const L2 = Math.ceil(chTrait('start') / 2); if (!L2) return;", "    const L2 = chTrait('start'); if (!L2) return;   /* c618: 1단계마다 한 칸 */")

# ── 성장 A 안: 한 번에 20 유전자로 2칸 · 5번에 게이지 하나 (+1 · 능력 +1% · 특성 포인트 +1) ──
rep("const r0 = chUpRound(); CH_SV.genes -= chUpCost(k); CH_SV.up[k] = (CH_SV.up[k] || 0) + 1; chSave();",
    "const r0 = chUpRound(), v0 = CH_SV.up[k] || 0; CH_SV.genes -= chUpCost(k); CH_SV.up[k] = Math.min(10 * (Math.floor(v0 / 10) + 1), v0 + 2); chSave();   /* c618: 한 번에 2칸 (게이지 끝은 넘지 않는다) */")
rep("const full = CH_SV.up[k] % 10 === 0, opened", "const full = Math.floor(CH_SV.up[k] / 10) > Math.floor(v0 / 10), opened")
rep('<div class="gh">10번 채우면 +1 (능력 +1%) · 특성 포인트 +1<br>', '<div class="gh">5번 채우면 +1 (능력 +1%) · 특성 포인트 +1<br>')

# ── 유전자 증폭: 사람을 감염시킬 때만 ──
rep("deaths++; if (CHAPTER) chGeneAdd(1);   // c108: 시민 한 명마다 유전자 1", "deaths++; if (CHAPTER) chGeneAmp();   // c108: 시민 한 명마다 유전자 1 (c618: 유전자 증폭)")
rep("  function chGeneAdd(n) {", "  function chGeneAmp() { chAmpAcc += 1 + 0.02 * chTrait('amp'); const n = Math.floor(chAmpAcc + 1e-9); chAmpAcc -= n; if (n) chGeneAdd(n); }   // c618\n  function chGeneAdd(n) {")

# ── 무기 강화 한도: 처음 3 · 무기 해금으로 +1씩 (최대 13) · 11~13은 10단계 효과 그대로 ──
rep("(k === 'taser' || k === 'cash' || k === 'bomb' || k === 'mutate' || k === 'awaken' ? 10 : 5)", "(k === 'taser' || k === 'cash' || k === 'bomb' || k === 'mutate' || k === 'awaken' ? (CHAPTER ? chWpnMax() : 10) : 5)   /* c618: 무기 한도 3 + 무기 해금 */")
rep("const chRedR = (k) => CHAPTER ? Math.max(0, lv(k) - 5) : 0;", "const chRedR = (k) => CHAPTER ? Math.max(0, Math.min(10, lv(k)) - 5) : 0;   /* c618: 11~13단계는 10단계 효과 그대로 */")
rep("  for (const k of Object.keys(CH_SHORT)) if (k !== 'bag' && ITEM[k] && ITEM[k].passive) { const S = CH_SHORT[k], f = S[1]; S[1] = (n) => f(n / 2); }\n",
    "  for (const k of Object.keys(CH_SHORT)) if (k !== 'bag' && ITEM[k] && ITEM[k].passive) { const S = CH_SHORT[k], f = S[1]; S[1] = (n) => f(n / 2); }\n  for (const k of ['taser', 'cash', 'bomb', 'mutate', 'awaken']) { if (CH_STAT[k]) { const f = CH_STAT[k]; CH_STAT[k] = (n) => f(Math.min(10, n)); } if (CH_SHORT[k]) { const S = CH_SHORT[k], f = S[1]; S[1] = (n) => f(Math.min(10, n)); } }   // c618: 무기 11~13단계 표시 = 10단계 수치\n")

# ── 끝까지 올린 아이템 대체: 아직 없는 것 → 강화할 수 있는 것 → 하트나 유전자 ──
old = s[s.index("    if (!chFull(b.loot)) return b.loot;\n    const T = CH_DROP[b.B && b.B.type] || CH_DROP.house, pool = CH_ITEMS.filter((k) => !chFull(k)),"):]
old = old[:old.index(", w = ")]
rep(old, """    if (!chFull(b.loot)) return b.loot;
    const un = CH_ITEMS.filter((k) => !chCopies(k) && !chFull(k)), upg = CH_ITEMS.filter((k) => !chFull(k));   /* c618: 끝까지 올린 것은 다시 안 나온다 — 아직 없는 것 먼저, 그다음 강화할 수 있는 것, 다 찼으면 하트나 유전자 */
    if (!upg.length) { if (Math.random() < 0.5) chHeartDrop(b.foot.x, b.foot.z, b.space); else chGeneDrop(b.foot.x, b.foot.z, b.space); return null; }
    const T = CH_DROP[b.B && b.B.type] || CH_DROP.house, pool = un.length ? un : upg""")
pathlib.Path('c618_patch.py').write_text('C618_R = ' + repr(R) + '\n')
print(len(R))
