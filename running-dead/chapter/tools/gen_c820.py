import pathlib, re
s = pathlib.Path('c819.mjs').read_text()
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

# ══ c820: 경찰 · 군인 · 사각 로봇 체력 5% · 빨강 체력 5% 낮춤 · 동료 공격력 3% 올림 (샷건 · 저격수 · 터렛 · 건트럭 포탑 · 기지 수호 로봇은 그대로) ══
rep("c.maxHp * 0.95; c.po95 = true", "c.maxHp * 0.95 * 0.95 /* c820 */; c.po95 = true")
rep("(c.po95 ? 0.95 : 1)", "(c.po95 ? 0.95 * 0.95 : 1)")
rep("c.maxHp * 0.95; c.so95 = true", "c.maxHp * 0.95 * 0.95 /* c820: 군인 · 사각 로봇 5% */; c.so95 = true")
rep("so95 ? 0.95 : 1", "so95 ? 0.95 * 0.95 : 1", 4)
rep("if (t.so95) { t.so95 = false; t.maxHp /= 0.95;", "if (t.so95) { t.so95 = false; t.maxHp /= 0.95 * 0.95;")
rep("c.hp = c.maxHp = c.maxHp / CH_SK * 5", "c.hp = c.maxHp = c.maxHp / CH_SK * 5 / 0.95 /* c820: 수호 로봇 그대로 */")
rep("const k = (c.hp85 ? 1 / 0.85 : 1) * 0.9 * 1.1 * 1.1 /* c771 · c723: 빨강 10% 올림 */", "const k = (c.hp85 ? 1 / 0.85 : 1) * 0.9 * 1.1 * 1.1 * 0.95 /* c820: 5% · c771 · c723: 빨강 10% 올림 */")
rep("dmg *= a === me ? 1.15 * 0.9 * 0.8 * 1.1 * 1.03 : 1.15 * 1.1 * 1.07 * 1.03 *", "dmg *= a === me ? 1.15 * 0.9 * 0.8 * 1.1 * 1.03 : 1.15 * 1.1 * 1.07 * 1.03 * 1.03 /* c820: 동료 3% */ *")
pathlib.Path('c820_patch.py').write_text('C820_R = ' + repr(R) + '\n')
print(len(R))
