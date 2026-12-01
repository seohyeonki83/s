import pathlib, re
s = pathlib.Path('c745.mjs').read_text()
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


# ══ c746: 노랑 · 주황 · 빨강 체력 5% 더 낮춤 · 동료 덮치기 속도 5% 올림 (나는 그대로) ══
rep("c.maxHp * 0.85 * (c.attacker ? 1.05 : 1) * 0.95 /* c739:", "c.maxHp * 0.85 * (c.attacker ? 1.05 : 1) * 0.95 * 0.95 /* c746 · c739:")
sub("    if (to === 'guard') { c.hp = c.maxHp = CH_SK * CH_E7H * GUARD_HP", "* 0.85 * 0.95;   /* c739 · c714 */", "* 0.85 * 0.95 * 0.95;   /* c746 · c739 · c714 */")
PK = "z.speed * POUNCE * (CHAPTER && z !== me ? 1.05 : 1) /* c746: 동료 덮치기 5% */"
for anchor in ["else if (d - BITE_GAP <= z.speed * POUNCE * dt + 0.02) startBite(z, t);", "else z.vel.set(dx / d * z.speed * POUNCE, dz / d * z.speed * POUNCE);"]:
    L = line(anchor) if s.count(anchor) == 1 else None
    if L is None: continue
    rep(L, L.replace("z.speed * POUNCE", PK))
rep("B.pounce ? z.speed * POUNCE : z.speed", "B.pounce ? " + PK + " : z.speed", 2)
pathlib.Path('c746_patch.py').write_text('C746_R = ' + repr(R) + '\n')
print(len(R))
