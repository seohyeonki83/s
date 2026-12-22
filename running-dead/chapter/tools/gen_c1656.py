import pathlib
s = pathlib.Path('c1655.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:110])
    R.append((old, new) if n == 1 else (old, new, n))
# ── c1656: 타입 C 마지막 공장 — 무기 · 장비 대신 타입 A 보스와 같은 강화제 (10개, 종류 섞임) ──
rep("  function chEnhDrop(k, n, x, z, space, r0, r1) {", "  const CH_BOSS_ENH = 10;   /* c916: 보스 → 강화제 10 (종류 섞임) */\n  function chBossEnh(x, z, n = CH_BOSS_ENH) { const cnt = {}; for (let i = 0; i < n; i++) { const k = CH_ENH_K[Math.floor(Math.random() * CH_ENH_K.length)]; cnt[k] = (cnt[k] || 0) + 1; } for (const k in cnt) chEnhDrop(k, cnt[k], x, z, null, 1.6, 3.4); }   /* c1656: 타입 A 보스 · 타입 C 마지막 공장이 같이 쓴다 */\n  function chEnhDrop(k, n, x, z, space, r0, r1) {")
rep("const cnt = {}; const hf = !!c.dozer || !!c.gt /* c1154: 건트럭도 2대 — 대당 절반 */; for (let i = 0; i < (hf ? 5 : 10); i++) { const k = CH_ENH_K[Math.floor(Math.random() * CH_ENH_K.length)]; cnt[k] = (cnt[k] || 0) + 1; } for (const k in cnt) chEnhDrop(k, cnt[k], c.x, c.z, null, 1.6, 3.4);", "const hf = !!c.dozer || !!c.gt /* c1154: 건트럭도 2대 — 대당 절반 */; chBossEnh(c.x, c.z, hf ? CH_BOSS_ENH / 2 : CH_BOSS_ENH);")
rep("chTcDrop2(M.x, M.z) /* c1595: 보스 몸통 — 무기 하나 + 장비 하나 */; chTcDrop(M.x, M.z + 1.4, false) /* c1653: + 무기 · 장비 중 랜덤 하나 */ /* 공장 — 무기 하나 확정 */; }", "if (C.dn >= C.fac.length) chBossEnh(M.x, M.z); /* c1656: 마지막 공장 — 타입 A 보스처럼 강화제만 */ else { chTcDrop2(M.x, M.z); /* c1595: 보스 몸통 — 무기 하나 + 장비 하나 */ chTcDrop(M.x, M.z + 1.4, false); /* c1653: + 무기 · 장비 중 랜덤 하나 */ } }")
pathlib.Path('c1656_patch.py').write_text('C1656_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
