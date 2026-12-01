import pathlib, re
s = pathlib.Path('c715.mjs').read_text()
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


# ══ c716: 경찰 체력 10% · 공격력 10% 올림 (샷건 경찰 · 군인 · 저격수 · 드론은 그대로) ══
sub("      c.hp = c.maxHp = c.sniper ? POLICE_HP * 2 * 1.1 / 2 :", "c.police ? POLICE_HP * (c.soldier ? 2 * 1.1 : 0.95) :", "c.police ? POLICE_HP * (c.soldier ? 2 * 1.1 : 0.95 * (CHAPTER ? 1.1 : 1) /* c716: 경찰 체력 10% */) :")
rep("    c.sg = true; c.hp = c.maxHp = c.maxHp * CH_SG_HPK;", "    c.sg = true; c.hp = c.maxHp = c.maxHp * CH_SG_HPK / 1.1 /* c716: 경찰 체력 올림은 샷건엔 안 붙는다 */;")
sub("landHit(c, d, c.sniper ? CH_DMG_SN : c.soldier ? CH_DMG_SO * (c.turret ? 8 : 4) : CH_DMG_PO);", ": CH_DMG_PO);", ": CH_DMG_PO * 1.1 /* c716 */);")
sub("    const base = CHAPTER ? (c.sniper ? CH_DMG_SN : c.soldier ? CH_DMG_SO : CH_DMG_PO) :", ": CH_DMG_PO) :", ": CH_DMG_PO * 1.1 /* c716: 경찰 공격력 10% */) :")
pathlib.Path('c716_patch.py').write_text('C716_R = ' + repr(R) + '\n')
print(len(R))
