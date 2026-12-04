import pathlib, re
s = pathlib.Path('c1007.mjs').read_text()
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


# ── 스테이지 강화에서 빠져 있던 나머지 두 곳 ──
# ① 차에 치이는 피해 — 좀비는 이미 스테이지 강화를 받고 있었고, 사람(적)이 치일 때만 고정이었다 → 사람도 체력이 오른 만큼
rep("const dmg = CAR_HIT_DMG * se / CAR_SPEED * (CHAPTER && isZombie(b) ? CH_SK * (car.tr ? 1 : 0.95 /* c897 */) : 1);   /* c505 */",
    "const dmg = CAR_HIT_DMG * se / CAR_SPEED * (CHAPTER && isZombie(b) ? CH_SK * (car.tr ? 1 : 0.95 /* c897 */) : CHAPTER && b.kind === 'citizen' ? CH_SK /* c1008: 사람이 치일 때도 스테이지 강화 */ : 1);   /* c505 */")
rep("* (CHAPTER && isZombie(b) ? CH_SK : 1)   /* c505: 장갑차 밀기 = 불도저 1.5배 · 스테이지 강화 */;",
    "* (CHAPTER && (isZombie(b) || b.kind === 'citizen') ? CH_SK : 1)   /* c1008: 사람이 치일 때도 스테이지 강화 · c505: 장갑차 밀기 = 불도저 1.5배 · 스테이지 강화 */;")
# ② 기지 수호 로봇 (2스테이지 어려움 보스) 체력도 스테이지 강화 — 보스는 다 같이 오른다
subs("c.hp = c.maxHp = c.maxHp / CH_SK * 5 / 0.95 /* c820: 수호 로봇 그대로 */;", [
    ("c.hp = c.maxHp = c.maxHp / CH_SK * 5 / 0.95 /* c820: 수호 로봇 그대로 */;", "c.hp = c.maxHp = c.maxHp * 5 / 0.95 /* c1008: 수호 로봇 체력도 스테이지 강화 (보스는 다 같이 오른다) · c820 */;"),
    ("체력 사각의 5배 (스테이지 강화 빼고)", "체력 사각의 5배 (c1008: 스테이지 강화 포함)")])
pathlib.Path('c1008_patch.py').write_text('C1008_R = ' + repr(R) + '\n')
print(len(R))
