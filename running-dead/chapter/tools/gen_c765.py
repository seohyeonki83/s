import pathlib, re
s = pathlib.Path('c764.mjs').read_text()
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


# ══ c765: 경찰 · 군인 · 저격수 체력 10% 올림 (샷건 · 로봇 · 터렛 · 건트럭 포탑 그대로) · 주황 · 빨강 체력 5% 올림 ══
rep("if (CHAPTER && c.soldier) { c.hp = c.maxHp = c.maxHp * 0.95; c.so95 = true; }", "if (CHAPTER && c.soldier) { c.hp = c.maxHp = c.maxHp * 0.95; c.so95 = true; } if (CHAPTER && c.police && !c.sniper) { c.hp = c.maxHp = c.maxHp * 1.1; c.hp110 = true; }   /* c765: 경찰 · 군인 10% */")
rep("CH_SG_HPK / 1.1 / (c.hp105 ? 1.05 : 1)", "CH_SG_HPK / 1.1 / (c.hp105 ? 1.05 : 1) / (c.hp110 ? 1.1 : 1)")
rep("c.maxHp / (c.hp105 ? 1.05 : 1) * 1.6 * 0.95", "c.maxHp / (c.hp105 ? 1.05 : 1) / (c.hp110 ? 1.1 : 1) * 1.6 * 0.95")
rep("t.maxHp / (t.hp105 ? 1.05 : 1) / (t.so95 ? 0.95 : 1)", "t.maxHp / (t.hp105 ? 1.05 : 1) / (t.so95 ? 0.95 : 1) / (t.hp110 ? 1.1 : 1)", 4)
rep("if (t.so95) { t.so95 = false; t.maxHp /= 0.95; t.hp = t.maxHp; }", "if (t.so95) { t.so95 = false; t.maxHp /= 0.95; t.hp = t.maxHp; } if (t.hp110) { t.hp110 = false; t.maxHp /= 1.1; t.hp = t.maxHp; }")
rep("(CHAPTER ? 1.2 * 1.3 : 1)", "(CHAPTER ? 1.2 * 1.3 * 1.1 : 1)")
rep("(c.attacker ? 1.05 * 0.95 /* c758 */ : 1)", "(c.attacker ? 1.05 * 0.95 * 1.05 /* c765 · c758 */ : 1)")
pathlib.Path('c765_patch.py').write_text('C765_R = ' + repr(R) + '\n')
print(len(R))
