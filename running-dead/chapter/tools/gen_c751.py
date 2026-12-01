import pathlib, re
s = pathlib.Path('c750.mjs').read_text()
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


# ══ c751: 사각 로봇 공격력 10% · 체력 5% 낮춤 (터렛 · 건트럭 포탑 그대로) · 불도저 체력 20% 낮춤 ══
rep("CH_DMG_SO * (c.robot ? 1 : 0.95 * 0.95 /* c748 */)", "CH_DMG_SO * (c.robot ? (c.turret || c.gtCar ? 1 : 0.9 /* c751: 사각 로봇 10% */) : 0.95 * 0.95 /* c748 */)", 2)
rep("c.hp = c.maxHp = c.maxHp / (c.hp105 ? 1.05 : 1) * 1.6;", "c.hp = c.maxHp = c.maxHp / (c.hp105 ? 1.05 : 1) * 1.6 * 0.95 /* c751: 사각 로봇 체력 5% */;")
rep("car.hpK *= 0.8 * 0.8 * 0.75 * 0.85 * 1.05 * 0.9   /* c711: 10% 깎음 */", "car.hpK *= 0.8 * 0.8 * 0.75 * 0.85 * 1.05 * 0.9 * 0.8   /* c751: 20% 더 · c711: 10% 깎음 */")
pathlib.Path('c751_patch.py').write_text('C751_R = ' + repr(R) + '\n')
print(len(R))
