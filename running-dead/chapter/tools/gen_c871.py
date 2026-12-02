import pathlib, re
s = pathlib.Path('c870.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):                              # 그 글이 든 줄 전체 (한 줄뿐이어야 한다)
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor))
    i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def subs(anchor, pairs):
    L = line(anchor); N = L
    for x, y in pairs:
        assert N.count(x) == 1, (anchor[:60], x[:80], N.count(x)); N = N.replace(x, y)
    rep(L, N)
def sub(anchor, x, y): subs(anchor, [(x, y)])
def cut(a, z):
    assert s.count(a) == 1 and s.count(z) == 1, (a[:60], s.count(a), z[:60], s.count(z))
    i = s.index(a); j = s.index(z); assert i < j; return s[i:j]


# ══ c871: 처음 발견 보정 — 빨강 · 주황 · 거리 경찰 각 5명 · 바뀌는 확률은 그 색이 바뀐 수에 따라 90 · 80 · 70 · 60 · 50% (반은 노랑 · 반은 하양)
#        + 바뀐 노랑 체력 = 보통 노랑과 같게 (전엔 옛 식이라 207 · 보통 228) ══
rep("const CH_DISC_N = 2, CH_DISC_P = 2, CH_DISC_O = 2;   /* c869: 셋 다 2 · c813: 셋 다 6 */", "const CH_DISC_N = 5, CH_DISC_P = 5, CH_DISC_O = 5;   /* c871: 셋 다 5 · c869: 2 · c813: 6 */ const CH_DISC_PR = [0.9, 0.8, 0.7, 0.6, 0.5];   /* c871: 한 번 바뀔 때마다 10%씩 낮아진다 */")
rep("const r = Math.random(); if (r < 0.7) { chDemote(c, r < 0.35 ? 'guard' : ''); if (red) chDiscR++; else if (org) chDiscO++; else chDiscP++; }",
    "const n0 = red ? chDiscR : org ? chDiscO : chDiscP; if (Math.random() < CH_DISC_PR[Math.min(n0, CH_DISC_PR.length - 1)]) { chDemote(c, Math.random() < 0.5 ? 'guard' : ''); if (red) chDiscR++; else if (org) chDiscO++; else chDiscP++; }   /* c871 */")
rep("    if (to === 'guard') { c.hp = c.maxHp = CH_SK * CH_E7H * GUARD_HP", "    if (to === 'guard') { c.hp = c.maxHp = chYHPof() || CH_SK * CH_E7H * GUARD_HP")
rep("  function chDemote(c, to) {", "  let chYHP = 0;   /* c871: 보통 노랑 체력 = 지금 맵 노랑 중 가장 흔한 값 (처음 한 번 잰다) */\n  const chYHPof = () => { if (chYHP) return chYHP; const M = new Map(); for (const b of bodies.concat(chDormB)) if (b.kind === 'citizen' && b.guard && !b.demoted && !b.boss && b.maxHp > 0) { const k = Math.round(b.maxHp * 10); M.set(k, (M.get(k) || 0) + 1); } let bk = 0, bn = 0; for (const [k, n] of M) if (n > bn) { bn = n; bk = k; } return (chYHP = bk / 10); };\n  function chDemote(c, to) {")
pathlib.Path('c871_patch.py').write_text('C871_R = ' + repr(R) + '\n')
print(len(R))
