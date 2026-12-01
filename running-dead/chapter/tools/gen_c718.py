import pathlib, re
s = pathlib.Path('c717.mjs').read_text()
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


# ══ c718: 경찰 · 군인 체력 5% 올림 (샷건 경찰 · 저격수 · 사각 로봇 · 터렛은 그대로) ══
rep("      if (CHAPTER) c.hp = c.maxHp = c.maxHp * 0.95 * 0.9 * 1.1 * 0.95;   /* c714:",
    "      if (CHAPTER) c.hp = c.maxHp = c.maxHp * 0.95 * 0.9 * 1.1 * 0.95;   /* c718: 경찰 · 군인 5% */ if (CHAPTER && c.police && !c.sniper) { c.hp = c.maxHp = c.maxHp * 1.05; c.hp105 = true; }   /* c714:")
rep("c.hp = c.maxHp = c.maxHp * CH_SG_HPK / 1.1 /* c716:", "c.hp = c.maxHp = c.maxHp * CH_SG_HPK / 1.1 / (c.hp105 ? 1.05 : 1) /* c718 · c716:")
rep("chRobotAny = true; c.robot = true; c.noLure = true; c.hp = c.maxHp = c.maxHp * 1.6;", "chRobotAny = true; c.robot = true; c.noLure = true; c.hp = c.maxHp = c.maxHp / (c.hp105 ? 1.05 : 1) * 1.6;   /* c718: 군인 올림은 안 붙는다 */")
rep("t.hp = t.maxHp = t.maxHp * 3;", "t.hp = t.maxHp = t.maxHp / (t.hp105 ? 1.05 : 1) * 3;   /* c718 */", 4)
pathlib.Path('c718_patch.py').write_text('C718_R = ' + repr(R) + '\n')
print(len(R))
