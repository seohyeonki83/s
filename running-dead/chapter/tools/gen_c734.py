import pathlib, re
s = pathlib.Path('c733.mjs').read_text()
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


# ══ c734: 경찰 · 군인 체력 · 공격력 10% 올림 (샷건 경찰 · 저격수 · 사각 로봇 · 터렛은 그대로) ══
rep("c.hp = c.maxHp = c.maxHp * 1.05; c.hp105 = true; }", "c.hp = c.maxHp = c.maxHp * 1.05 * 1.1; c.hp105 = true; }   /* c734: 10% 더 */")
rep("(c.hp105 ? 1.05 : 1)", "(c.hp105 ? 1.05 * 1.1 : 1)", 2)
rep("(t.hp105 ? 1.05 : 1)", "(t.hp105 ? 1.05 * 1.1 : 1)", 4)
rep("landHit(c, d, c.sniper ? CH_DMG_SN : c.soldier ? CH_DMG_SO * (c.turret ? 8 : 4) : 37 / (CH_EMUL * CH_E7) /* c727: 경찰 실제 한 방 37 */);",
    "landHit(c, d, c.sniper ? CH_DMG_SN : c.soldier ? CH_DMG_SO * (c.robot ? 1 : 1.1) * (c.turret ? 8 : 4) : 37 * 1.1 / (CH_EMUL * CH_E7) /* c734: 경찰 · 군인 10% (경찰 40.7) */);")
rep("(c.sniper ? CH_DMG_SN : c.soldier ? CH_DMG_SO : 37 / (CH_EMUL * CH_E7) /* c727: 경찰 실제 한 방 37 */)",
    "(c.sniper ? CH_DMG_SN : c.soldier ? CH_DMG_SO * (c.robot ? 1 : 1.1) : 37 * 1.1 / (CH_EMUL * CH_E7) /* c734: 경찰 · 군인 10% (경찰 40.7) */)")
pathlib.Path('c734_patch.py').write_text('C734_R = ' + repr(R) + '\n')
print(len(R))
