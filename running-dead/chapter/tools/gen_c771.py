import pathlib, re
s = pathlib.Path('c770.mjs').read_text()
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


# ══ c771: 경찰 · 군인 · 빨강 체력 10% 올림 (샷건 · 로봇 · 터렛 · 건트럭 포탑 · 저격수 · 주황 그대로) ══
rep("c.maxHp * 1.1; c.hp110 = true;", "c.maxHp * 1.1 * 1.1 /* c771 */; c.hp110 = true;")
rep("(c.hp110 ? 1.1 : 1)", "(c.hp110 ? 1.1 * 1.1 : 1)", 2)
rep("(t.hp110 ? 1.1 : 1)", "(t.hp110 ? 1.1 * 1.1 : 1)", 4)
rep("t.maxHp /= 1.1;", "t.maxHp /= 1.1 * 1.1;")
rep("const k = (c.hp85 ? 1 / 0.85 : 1) * 0.9 * 1.1 /* c723: 빨강 10% 올림 */;", "const k = (c.hp85 ? 1 / 0.85 : 1) * 0.9 * 1.1 * 1.1 /* c771 · c723: 빨강 10% 올림 */;")
pathlib.Path('c771_patch.py').write_text('C771_R = ' + repr(R) + '\n')
print(len(R))
