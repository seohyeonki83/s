import pathlib, re
s = pathlib.Path('c910.mjs').read_text()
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


# ══ c911: 진압 로봇 = 기계 — 감염 안 됨 · 체력 0이면 터짐 · 현금에 안 홀림 · 오작동 대상 (군사 로봇과 같은 '로봇' 취급) / 나 · 동료 체력 5% ↑ ══
rep("chRoboBody(c); }   /* c901: 제압 로봇 — 사각 로봇 모양 · 보라 · 사각 로봇의 85% */", "chRoboBody(c); c.robot = true; c.noLure = true; chRobotAny = true; }   /* c911: 기계 취급 · c901: 제압 로봇 — 사각 로봇 모양 · 보라 · 사각 로봇의 85% */")
rep("(a.robot && !a.gtCar) || (a.vig && !a.boss))) dmg *= 0.97;", "(a.robot && !a.gtCar && !a.sg) || (a.vig && !a.boss))) dmg *= 0.97;")
rep("const k = b.turret ? 'turret' : b.robot ? 'robot' : b.sg ? 'sg' :", "const k = b.turret ? 'turret' : b.sg ? 'sg' : b.robot ? 'robot' :")
rep("me.maxHp = MY_HP * CH_UPK.hp * (CHAPTER ? 1.03 : 1) /* c906 */;", "me.maxHp = MY_HP * CH_UPK.hp * (CHAPTER ? 1.03 * 1.05 : 1) /* c911 · c906 */;")
rep("const allyMaxHp = () => (CHAPTER ? 1.03 : 1) /* c906 */ * ALLY_HP", "const allyMaxHp = () => (CHAPTER ? 1.03 * 1.05 : 1) /* c911 · c906 */ * ALLY_HP")
pathlib.Path('c911_patch.py').write_text('C911_R = ' + repr(R) + '\n')
print(len(R))
