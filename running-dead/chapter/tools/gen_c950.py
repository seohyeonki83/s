import pathlib, re
s = pathlib.Path('c949.mjs').read_text()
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


rep("  function nearestZombie(c, range, clear = false) {", "  function chSnPick(c, q, range) {   /* c950: 저격수 — 1초 안엔 대상을 못 바꾼다 (사거리 밖 · 사라짐 · 안 보임 · 막힘이면 바로) */\n    if (!CHAPTER || !c.sniper) return q;\n    const L = c.snL;\n    if (L && L !== q && clock - c.snLT < 1 && L.hp > 0 && sees(c, L) && Math.hypot(L.foot.x - c.foot.x, L.foot.z - c.foot.z) <= range && !fireBlocked(c.foot.x, c.foot.z, L.foot.x, L.foot.z)) return L;\n    if (q && q !== L) { c.snL = q; c.snLT = clock; }\n    return q;\n  }\n  function nearestZombie(c, range, clear = false) {")
sub("const inRange = nearestZombie(c, range, true) || nearestZombie(c, range);", "const inRange = nearestZombie(c, range, true) ||", "const inRange = chSnPick(c, nearestZombie(c, range, true), range) ||")
sub("if (CHAPTER && c.sniper) { const q = nearestZombie(", "const q = nearestZombie(c, c.boostT > 0 ? c.boostSight : c.fb ? c.sight0 : c.sight, true);", "const sr = c.boostT > 0 ? c.boostSight : c.fb ? c.sight0 : c.sight, q = chSnPick(c, nearestZombie(c, sr, true), sr);")
rep("    const z = nearestZombie(c, c.boostT > 0 ? c.boostSight : c.fb ? c.sight0 : c.sight, true);", "    const zr = c.boostT > 0 ? c.boostSight : c.fb ? c.sight0 : c.sight, z = chSnPick(c, nearestZombie(c, zr, true), zr);")
pathlib.Path('c950_patch.py').write_text('C950_R = ' + repr(R) + '\n')
print(len(R))
