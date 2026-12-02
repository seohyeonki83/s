import pathlib, re
s = pathlib.Path('c864.mjs').read_text()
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


# ══ c865: 체력 — 노랑 · 주황 · 빨강 5% ↓ · 군인 5% ↓ · 사각 로봇 10% ↓ ══
# 노랑 · 주황 (빨강은 주황에서 바뀌며 이 5%를 물려받는다)
rep("* (c.attacker ? 250 / 239.1 : 240 / 228.3) /* c864: 노랑 240 · 주황 250 */;", "* (c.attacker ? 250 / 239.1 : 240 / 228.3) /* c864: 노랑 240 · 주황 250 */ * 0.95 /* c865 */;")
# 군인 (사각 로봇은 군인 바탕이라 이 5%는 로봇에서 빼고, 로봇은 따로 10%)
rep("c.maxHp * 0.95 * 0.95 /* c820: 군인 · 사각 로봇 5% */; c.so95 = true; }", "c.maxHp * 0.95 * 0.95 /* c820: 군인 · 사각 로봇 5% */ * 0.95 /* c865: 군인만 */; c.so95 = true; c.so865 = true; }")
rep("* 1.6 * 0.95 * 1.05 * 1.1 /* c772 · c766 */ /* c751: 사각 로봇 체력 5% */;", "* 1.6 * 0.95 * 1.05 * 1.1 /* c772 · c766 */ /* c751: 사각 로봇 체력 5% */ / (c.so865 ? 0.95 : 1) * 0.9 /* c865: 사각 로봇 10% (군인 5%는 안 물려받음) */;")
pathlib.Path('c865_patch.py').write_text('C865_R = ' + repr(R) + '\n')
print(len(R))
