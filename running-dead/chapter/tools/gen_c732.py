import pathlib, re
s = pathlib.Path('c731.mjs').read_text()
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


# ══ c732: 노랑 · 주황 · 빨강 공격 속도 15% 빠르게 (0.77 → 0.67초마다) ══
CHK = "HIT_EVERY / (CHAPTER && !c.police ? 1.15 : 1) /* c732: 노랑 · 주황 · 빨강 15% 빠르게 */"
rep("    if (gap(c.foe) <= MELEE && c.atkT <= 0) { strike(c, c.foe); c.atkT = HIT_EVERY; }", "    if (gap(c.foe) <= MELEE && c.atkT <= 0) { strike(c, c.foe); c.atkT = " + CHK + "; }")
rep("    if (c.atkT <= 0) { strike(c, z); c.atkT = HIT_EVERY; }", "    if (c.atkT <= 0) { strike(c, z); c.atkT = " + CHK + "; }")
rep("    c.vel.set(0, 0); if (c.atkT <= 0) { strike(c, t); c.atkT = HIT_EVERY; }", "    c.vel.set(0, 0); if (c.atkT <= 0) { strike(c, t); c.atkT = " + CHK + "; }")
pathlib.Path('c732_patch.py').write_text('C732_R = ' + repr(R) + '\n')
print(len(R))
