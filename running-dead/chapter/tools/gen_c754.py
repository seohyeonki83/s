import pathlib, re
s = pathlib.Path('c753.mjs').read_text()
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


# ══ c754: 경찰 공격력 5% 낮춤 · 군인 · 사각 로봇 체력 5% 낮춤 (터렛 · 건트럭 포탑 그대로) · 동료 덮치기 시간 10% 줄임 ══
rep("37 * 0.95 * 0.95 /* c748 */", "37 * 0.95 * 0.95 * 0.95 /* c754 · c748 */", 2)
rep("if (CHAPTER && c.police && !c.sniper) { c.hp = c.maxHp = c.maxHp * 1.05; c.hp105 = true; }",
    "if (CHAPTER && c.police && !c.sniper) { c.hp = c.maxHp = c.maxHp * 1.05; c.hp105 = true; } if (CHAPTER && c.soldier) { c.hp = c.maxHp = c.maxHp * 0.95; c.so95 = true; }   /* c754: 군인 5% (사각 로봇도 이 위에서 만들어진다) */")
rep("t.hp = t.maxHp = t.maxHp / (t.hp105 ? 1.05 : 1) * 3;", "t.hp = t.maxHp = t.maxHp / (t.hp105 ? 1.05 : 1) / (t.so95 ? 0.95 : 1) /* c754: 터렛은 그대로 */ * 3;", 4)
rep("t.atkT = 0.5; t.burstN = 0; t.space = null; t.gtCar = car;", "t.atkT = 0.5; t.burstN = 0; t.space = null; t.gtCar = car; if (t.so95) { t.so95 = false; t.maxHp /= 0.95; t.hp = t.maxHp; }   /* c754: 건트럭 포탑 사수는 그대로 */")
rep("(CHAPTER && z !== me ? 1.05 : 1) /* c746: 동료 덮치기 5% */", "(CHAPTER && z !== me ? 1.05 / 0.9 : 1) /* c754: 덮치는 시간 10% 줄임 · c746: 동료 덮치기 5% */", 5)
pathlib.Path('c754_patch.py').write_text('C754_R = ' + repr(R) + '\n')
print(len(R))
