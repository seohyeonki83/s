import pathlib, re
s = pathlib.Path('c863.mjs').read_text()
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


# ══ c864: 체력 — 노랑 228.3 → 240 · 주황 239.1 → 250 (스테이지 1 기준 비율) · 빨강은 그대로 ══
rep("c.hp = c.maxHp = c.maxHp * 1.05 * 1.05 /* c863 */; }", "c.hp = c.maxHp = c.maxHp * 1.05 * 1.05 /* c863 */ * (c.attacker ? 250 / 239.1 : 240 / 228.3) /* c864: 노랑 240 · 주황 250 */; c.hpO = c.attacker; }")
rep("const k = (c.hp85 ? 1 / 0.85 : 1) / (c.hp105y ? 1.05 : 1)", "const k = (c.hp85 ? 1 / 0.85 : 1) / (c.hp105y ? 1.05 : 1) / (c.hpO ? 250 / 239.1 : 1) /* c864: 빨강은 주황 체력 조정을 물려받지 않음 */")
pathlib.Path('c864_patch.py').write_text('C864_R = ' + repr(R) + '\n')
print(len(R))
