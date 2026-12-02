import pathlib, re
s = pathlib.Path('c880.mjs').read_text()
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


# ══ c881: 분홍 인간 (덩치가 될 사람) 체력 10% ↓ — 히드라가 될 분홍은 그대로 ══
rep("c.hp = c.maxHp = GUARD_HP * (type === 'armor' ? 4 : 2) * 0.95 * 0.9 * 1.1 * 0.95 * CH_E7H;", "c.hp = c.maxHp = GUARD_HP * (type === 'armor' ? 4 * 0.9 /* c881: 덩치 10% */ : 2) * 0.95 * 0.9 * 1.1 * 0.95 * CH_E7H;")
pathlib.Path('c881_patch.py').write_text('C881_R = ' + repr(R) + '\n')
print(len(R))
