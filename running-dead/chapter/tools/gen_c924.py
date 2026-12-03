import pathlib, re
s = pathlib.Path('c923.mjs').read_text()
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


# ══ c924: 장비 · 강화제 — 떨어지고 주울 수 있게 되기까지 3분의 1로 (날아가는 0.45초 → 0.15초 · 잠금 0.95 → 0.26 · 처음부터 약 1.03초 → 약 0.34초). 유전자는 그대로 ══
rep("      if ((p.kind === 'gene' || p.kind === 'enh' || p.kind === 'eq') && p.t < 0.45) { const k = Math.max(0, p.t / 0.45);", "      const FT = CHAPTER && (p.kind === 'enh' || p.kind === 'eq') ? 0.15 : 0.45;   /* c924: 장비 · 강화제는 3배 빨리 */\n      if ((p.kind === 'gene' || p.kind === 'enh' || p.kind === 'eq') && p.t < FT) { const k = Math.max(0, p.t / FT);")
rep("const lockP = CHAPTER && (p.kind === 'enh' || p.kind === 'eq') && p.t < 0.95;", "const lockP = CHAPTER && (p.kind === 'enh' || p.kind === 'eq') && p.t < 0.21;   /* c924: 3분의 1 (0.95 → 0.21) */")
rep("if (p.mag && d > 0.01) { p.magV = Math.min(30, p.magV + 40 * dt);", "if (p.mag && d > 0.01) { const fq = CHAPTER && (p.kind === 'enh' || p.kind === 'eq');   /* c924: 장비 · 강화제는 끌려오는 것도 3배 빨리 */ p.magV = Math.min(fq ? 90 : 30, p.magV + (fq ? 360 : 40) * dt);")
pathlib.Path('c924_patch.py').write_text('C924_R = ' + repr(R) + '\n')
print(len(R))
