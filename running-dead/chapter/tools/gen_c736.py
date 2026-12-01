import pathlib, re
s = pathlib.Path('c735.mjs').read_text()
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


# ══ c736: c734(경찰 · 군인 체력 · 공격력 10%) · c735(주황 · 빨강 체력 10%) 취소 → 주황 · 빨강 체력만 5% 올림 ══
rep("c.hp = c.maxHp = c.maxHp * 1.05 * 1.1; c.hp105 = true; }   /* c734: 10% 더 */", "c.hp = c.maxHp = c.maxHp * 1.05; c.hp105 = true; }   /* c736: c734 취소 */")
rep("(c.hp105 ? 1.05 * 1.1 : 1)", "(c.hp105 ? 1.05 : 1)", 2)
rep("(t.hp105 ? 1.05 * 1.1 : 1)", "(t.hp105 ? 1.05 : 1)", 4)
rep("c.soldier ? CH_DMG_SO * (c.robot ? 1 : 1.1) * (c.turret ? 8 : 4) : 37 * 1.1 / (CH_EMUL * CH_E7) /* c734: 경찰 · 군인 10% (경찰 40.7) */);",
    "c.soldier ? CH_DMG_SO * (c.turret ? 8 : 4) : 37 / (CH_EMUL * CH_E7) /* c736: c734 취소 — 경찰 37 */);")
rep("c.soldier ? CH_DMG_SO * (c.robot ? 1 : 1.1) : 37 * 1.1 / (CH_EMUL * CH_E7) /* c734: 경찰 · 군인 10% (경찰 40.7) */)",
    "c.soldier ? CH_DMG_SO : 37 / (CH_EMUL * CH_E7) /* c736: c734 취소 — 경찰 37 */)")
rep("c.maxHp * 0.85 * (c.attacker ? 1.1 : 1) /* c735: 주황 · 빨강 10% */;", "c.maxHp * 0.85 * (c.attacker ? 1.05 : 1) /* c736: 주황 · 빨강 5% (c735 10% 취소) */;")
pathlib.Path('c736_patch.py').write_text('C736_R = ' + repr(R) + '\n')
print(len(R))
