import pathlib, re
s = pathlib.Path('c964.mjs').read_text()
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


subs("car.squad = null; car.tank = true; car.state = 'tank';", [("* 2 * (12000 / 20323.0826) /* c753: 체력 12000 */", "* 2 * (12000 / 20323.0826) /* c753: 체력 12000 */ * 0.95 /* c965: 5% ↓ */"), ("* (6000 / 7682.125)", "* (6000 / 7682.125) * 0.95 /* c965: 5% ↓ */")])
sub("    c.sg = true; c.hp = c.maxHp = c.maxHp * CH_SG_HPK", "c.hp = c.maxHp = c.maxHp * CH_SG_HPK", "c.hp = c.maxHp = c.maxHp * CH_SG_HPK * 1.15 /* c965: 15% ↑ */")
sub("    const dmg = 25 * 1.05 * 0.95 /* c863 */", "* 2 / 3 /* c958: 3분의 1 줄임 */", "* 2 / 3 /* c958: 3분의 1 줄임 */ * 0.9 /* c965: 10% ↓ */")
sub("  const allyMaxHp = () => (CHAPTER ? 1.03 /* c959", "(CHAPTER ? 1.03 /* c959: 3% ↑ */", "(CHAPTER ? 1.02 /* c965: 2% ↑ */ * 1.03 /* c959: 3% ↑ */")
pathlib.Path('c965_patch.py').write_text('C965_R = ' + repr(R) + '\n')
print(len(R))
