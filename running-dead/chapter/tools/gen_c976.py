import pathlib, re
s = pathlib.Path('c975.mjs').read_text()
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

sub("      if (CHAPTER) c.hp = c.maxHp = c.maxHp * 0.95 * 0.9 * 1.1 * 0.95;", "c.hpO = c.attacker; }", "c.hpO = c.attacker; }   if (CHAPTER && (c.guard || c.attacker)) c.hp = c.maxHp = c.maxHp * 1.08;   /* c976: 노랑 · 주황 (빨강은 주황에서) 8% ↑ */ if (CHAPTER && c.police && !c.military && !c.sniper) c.hp = c.maxHp = c.maxHp * 1.1;   /* c976: 경찰 (진압 로봇은 경찰에서) 10% ↑ */")
a = "    if (CHAPTER && v === me && a && a.sniper) { chShake('n');"
assert s.count(a) == 1
rep(a, "    if (CHAPTER && a && v && (v === me || isZombie(v)) && !isZombie(a) && !a.mad && a.kind !== 'tank' && !a.bBoss && !a.gtCar) dmg *= 1.05;   /* c976: 보스(장갑차 · 건트럭 · 기지 수호 로봇) 빼고 적 공격 5% ↑ */\n" + a)
pathlib.Path('c976_patch.py').write_text('C976_R = ' + repr(R) + '\n')
print(len(R))
