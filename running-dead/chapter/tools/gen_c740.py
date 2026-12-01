import pathlib, re
s = pathlib.Path('c739.mjs').read_text()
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


# ══ c740: 건트럭(터렛 차) · 장갑차 공격력 20% 낮춤 ══
rep("c.soldier ? CH_DMG_SO * (c.robot ? 1 : 0.95) * (c.turret ? 8 : 4) :", "c.soldier ? CH_DMG_SO * (c.robot ? 1 : 0.95) * (c.gtCar ? 0.8 : 1) /* c740: 건트럭 20% */ * (c.turret ? 8 : 4) :")
rep("c.soldier ? CH_DMG_SO * (c.robot ? 1 : 0.95) : 37 * 0.95", "c.soldier ? CH_DMG_SO * (c.robot ? 1 : 0.95) * (c.gtCar ? 0.8 : 1) /* c740: 건트럭 포탑 20% 낮춤 */ : 37 * 0.95")
rep("      landHit(car.gun, hit, hit === me && hasVest ? CH_SP_DMG * vestK(lvE('vest')) : CH_SP_DMG);", "      landHit(car.gun, hit, (hit === me && hasVest ? CH_SP_DMG * vestK(lvE('vest')) : CH_SP_DMG) * 0.8 /* c740: 장갑차 난사 20% 낮춤 */);")
pathlib.Path('c740_patch.py').write_text('C740_R = ' + repr(R) + '\n')
print(len(R))
