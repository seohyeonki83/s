import pathlib, re
s = pathlib.Path('c766.mjs').read_text()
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


# ══ c767: 주황 · 빨강 체력 5% 낮춤 · 경찰 · 군인 · 사각 로봇 공격력 5% 올림 (터렛 · 건트럭 포탑 · 샷건 · 저격수 그대로) ══
rep("(c.attacker ? 1.05 * 0.95 * 1.05 /* c765 · c758 */ : 1)", "(c.attacker ? 1.05 * 0.95 * 1.05 * 0.95 /* c767 · c765 · c758 */ : 1)")
rep("37 * 0.95 * 0.95 * 0.95 * 0.95 /* c758 · c754 · c748 */", "37 * 0.95 * 0.95 * 0.95 * 0.95 * 1.05 /* c767 · c758 · c754 · c748 */", 2)
rep("(c.robot ? (c.turret || c.gtCar ? 1 : 0.9 /* c751: 사각 로봇 10% */) : 0.95 * 0.95 /* c748 */)", "(c.robot ? (c.turret || c.gtCar ? 1 : 0.9 * 1.05 /* c767 · c751 */) : 0.95 * 0.95 * 1.05 /* c767 · c748 */)", 2)
pathlib.Path('c767_patch.py').write_text('C767_R = ' + repr(R) + '\n')
print(len(R))
