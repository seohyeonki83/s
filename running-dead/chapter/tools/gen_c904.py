import pathlib, re
s = pathlib.Path('c903.mjs').read_text()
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


# ══ c904: 저격수 · 경찰(일반 · 사건) · 사각 로봇 · 터렛 · 빨강 — 체력 7% ↓ · 공격력 3% ↓ / 특공대 군인 1.25배 없앰 ══
# 체력
rep("c.hp = c.maxHp = c.sniper ? POLICE_HP * 2 * 1.1 / 2 * (CHAPTER ? 1.2 * 1.3 * 1.1 * 1.3 /* c769 */ : 1)", "c.hp = c.maxHp = c.sniper ? POLICE_HP * 2 * 1.1 / 2 * (CHAPTER ? 1.2 * 1.3 * 1.1 * 1.3 * 0.93 /* c904 · c769 */ : 1)")
rep("if (CHAPTER && c.police && !c.military) { c.hp = c.maxHp = c.maxHp * 0.95 * 0.95 /* c820 */ * 0.95 /* c866 */; c.po95 = true; c.po866 = true; }", "if (CHAPTER && c.police && !c.military) { c.hp = c.maxHp = c.maxHp * 0.95 * 0.95 /* c820 */ * 0.95 /* c866 */ * 0.93 /* c904 */; c.po95 = true; c.po866 = true; c.po904 = true; }")
rep("/ (c.po866 ? 0.95 : 1) /* c866 · c815: 샷건은 그대로 */", "/ (c.po866 ? 0.95 : 1) / (c.po904 ? 0.93 : 1) /* c904 · c866 · c815: 샷건(제압 로봇)은 그대로 */")
rep("* 750 / 832.0821574453016 /* c879: 사각 로봇 750 (스테이지 1) · 군인 조정은 안 물려받음 */", "* 750 / 832.0821574453016 /* c879: 사각 로봇 750 (스테이지 1) · 군인 조정은 안 물려받음 */ * 0.93 /* c904 */")
rep("* 3 * 1.05 * 0.8160744632294774 * 1300 / 1500 /* c882: 1300 · c880: 1838.1 → 1500 */", "* 3 * 1.05 * 0.8160744632294774 * 1300 / 1500 * 0.93 /* c904 · c882: 1300 · c880: 1838.1 → 1500 */", 4)
rep("* 0.9 * 1.1 * 1.1 * 0.95 /* c820: 5% · c771 · c723: 빨강 10% 올림 */;", "* 0.9 * 1.1 * 1.1 * 0.95 * 0.93 /* c904 · c820: 5% · c771 · c723: 빨강 10% 올림 */;")
# 공격력 — 맞는 쪽이 나 · 동료일 때
rep("    if (CHAPTER && a && v && (v === me || isZombie(v)) && !isZombie(a) && !a.mad &&", "    if (CHAPTER && a && v && (v === me || isZombie(v)) && !a.mad && !isZombie(a) && (a.sniper || (a.police && !a.sg && !a.military) || (a.robot && !a.gtCar) || (a.vig && !a.boss))) dmg *= 0.97;   /* c904: 저격수 · 경찰 · 사각 로봇 · 터렛 · 빨강 3% */\n    if (CHAPTER && a && v && (v === me || isZombie(v)) && !isZombie(a) && !a.mad &&")
# 특공대 군인 1.25배 없앰
rep("    if (!(CHAPTER && chMixOn() /* c802 */)) return;\n    const g = groups.reduce(", "    return;   /* c904: 특공대 군인 1.25배 없앰 */\n    const g = groups.reduce(")
pathlib.Path('c904_patch.py').write_text('C904_R = ' + repr(R) + '\n')
print(len(R))
