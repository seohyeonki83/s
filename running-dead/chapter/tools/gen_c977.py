import pathlib, re
s = pathlib.Path('c976.mjs').read_text()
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

subs("      if (CHAPTER) c.hp = c.maxHp = c.maxHp * 0.95 * 0.9 * 1.1 * 0.95;", [("c.maxHp * 1.08;   /* c976: 노랑 · 주황 (빨강은 주황에서) 8% ↑ */", "c.maxHp * 1.08 * 1.05;   /* c977: 5% 더 · c976: 노랑 · 주황 (빨강은 주황에서) 8% ↑ */"), ("c.hp = c.maxHp = c.maxHp * 1.1;   /* c976: 경찰 (진압 로봇은 경찰에서) 10% ↑ */", "{ c.hp = c.maxHp = c.maxHp * 1.1 * 1.05; c.po977 = true; }   /* c977: 일반 경찰만 5% 더 (진압 로봇은 아래에서 뺀다) · c976: 경찰 (진압 로봇은 경찰에서) 10% ↑ */")])
sub("    c.sg = true; c.hp = c.maxHp = c.maxHp * CH_SG_HPK", "* 1.15 /* c965: 15% ↑ */", "* 1.15 /* c965: 15% ↑ */ / (c.po977 ? 1.05 : 1) /* c977: 일반 경찰 5%는 빼고 */")
a = "    if (CHAPTER && v === me && a && a.sniper) { chShake('n');"
rep(a, "    if (CHAPTER && a && v && (v === me || isZombie(v)) && !a.mad && a.police && !a.sg && !a.military && !a.robot && !a.turret) dmg *= 1.05;   /* c977: 일반 경찰 공격 5% ↑ */\n" + a)
pathlib.Path('c977_patch.py').write_text('C977_R = ' + repr(R) + '\n')
print(len(R))
