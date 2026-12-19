import pathlib
s = pathlib.Path('c1497.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# ── 1. 한계 도전 세팅 — 무기 · 장비 비용: 칸마다 2 → 넣을 때마다 +1 (1 · 2 · 3 …) · 일반 동료와 같은 식
rep(": k === 'ally' ? 1 + n /* c1382: 일반 동료 한 칸마다 +1 (1 · 2 · 3 · 4 …) · 전: 2칸마다 +1 */ : 2;",
    ": 1 + n /* c1498: 무기 · 장비도 한 칸마다 +1 (1 · 2 · 3 …) · 전: 칸마다 2 */ /* c1382: 일반 동료 한 칸마다 +1 (1 · 2 · 3 · 4 …) · 전: 2칸마다 +1 */;")

# ── 2. 저장된 세팅이 새 비용으로 포인트를 넘을 때 — 비용이 바뀐 무기 · 장비에서, 단계가 가장 높은 것부터 한 칸씩 뺀다 (전: 동료 → 변이 좀비 → 장비 → 무기를 통째로)
rep("  const chLimFit = () => { const S = chLimSv().s; let ch = false; const ord = ['ally', 'hyd', 'arm'].concat(Object.keys(S).filter((k) => !CH_LIM_W.includes(k) && !['ally', 'hyd', 'arm'].includes(k)), CH_LIM_W.slice().reverse());   /* c1346: 비용이 올라 저장된 세팅이 포인트를 넘으면 동료 → 변이 좀비 → 장비 → 무기 순으로 한 칸씩 뺀다 */\n"
    "    while (chLimUsed() > chLimPts()) { const k = ord.find((q) => (S[q] || 0) > 0); if (!k) break; S[k]--; if (!S[k]) delete S[k]; ch = true; } if (ch) chSave(); };",
    "  const chLimFit = () => { const S = chLimSv().s; let ch = false; const U = ['ally', 'hyd', 'arm'], ord = Object.keys(S).filter((k) => !CH_LIM_W.includes(k) && !U.includes(k)).concat(CH_LIM_W.slice().reverse());   /* c1498: 저장된 세팅이 포인트를 넘으면 무기 · 장비 중 단계가 가장 높은 것부터 한 칸씩 (같으면 장비 → 무기) · 무기 · 장비가 다 빠지면 동료 → 히드라 → 덩치 (전: 동료 → 변이 좀비 → 장비 → 무기를 통째로, c1346) */\n"
    "    while (chLimUsed() > chLimPts()) { let k = null; for (const q of ord) if ((S[q] || 0) > (k ? S[k] : 0)) k = q; if (!k) k = U.find((q) => (S[q] || 0) > 0); if (!k) break; S[k]--; if (!S[k]) delete S[k]; ch = true; } if (ch) chSave(); };")

# ── 3. 세팅 창 — 다 올린 무기 · 장비는 다음 비용 대신 MAX (비용이 칸마다 달라져서, 없는 다음 칸의 비용이 보이면 안 된다)
rep('<span class="lc">${chLimCost(k)}P</span>',
    '<span class="lc">${n >= chLimMax(k) ? \'MAX\' /* c1498 */ : chLimCost(k) + \'P\'}</span>')

pathlib.Path('c1498_patch.py').write_text('C1498_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
