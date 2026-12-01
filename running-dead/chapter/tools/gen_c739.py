import pathlib, re
s = pathlib.Path('c738.mjs').read_text()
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


# ══ c739: 노랑 · 주황 · 빨강 체력 5% 낮춤 · 경찰 · 군인 · 빨강 · 주황 · 노랑 공격력 5% 낮춤 ══
rep("c.maxHp * 0.85 * (c.attacker ? 1.05 : 1) /* c736: 주황 · 빨강 5% (c735 10% 취소) */;", "c.maxHp * 0.85 * (c.attacker ? 1.05 : 1) * 0.95 /* c739: 노랑 · 주황 · 빨강 5% 낮춤 */ /* c736: 주황 · 빨강 5% (c735 10% 취소) */;")
sub("    if (to === 'guard') { c.hp = c.maxHp = CH_SK * CH_E7H * GUARD_HP", "* 0.85;   /* c714: 노랑 15% 깎음 */", "* 0.85 * 0.95;   /* c739 · c714 */")
subs("if (before < LUNGE_IN && b.lungeT >= LUNGE_IN && b.lungeVictim) {", [("b.vig ? 35 / (CH_EMUL * CH_E7) : 30 / (CH_EMUL * CH_E7)", "b.vig ? 35 * 0.95 / (CH_EMUL * CH_E7) : 30 * 0.95 / (CH_EMUL * CH_E7) /* c739: 5% 낮춤 */"), ("15 / (CH_EMUL * CH_E7)", "15 * 0.95 / (CH_EMUL * CH_E7)")])
rep("c.soldier ? CH_DMG_SO * (c.turret ? 8 : 4) : 37 / (CH_EMUL * CH_E7) /* c736: c734 취소 — 경찰 37 */);",
    "c.soldier ? CH_DMG_SO * (c.robot ? 1 : 0.95) * (c.turret ? 8 : 4) : 37 * 0.95 / (CH_EMUL * CH_E7) /* c739: 경찰 · 군인 5% 낮춤 */);")
rep("c.soldier ? CH_DMG_SO : 37 / (CH_EMUL * CH_E7) /* c736: c734 취소 — 경찰 37 */)",
    "c.soldier ? CH_DMG_SO * (c.robot ? 1 : 0.95) : 37 * 0.95 / (CH_EMUL * CH_E7) /* c739: 경찰 · 군인 5% 낮춤 */)")
pathlib.Path('c739_patch.py').write_text('C739_R = ' + repr(R) + '\n')
print(len(R))
