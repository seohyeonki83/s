import pathlib, re
s = pathlib.Path('c755.mjs').read_text()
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


# ══ c756: 저격수 · 군인 이동 속도 2.4 (경찰 · 사각 로봇은 2.9 그대로) · 저격수 체력 20% 올림 ══
rep("  const copSpeed = (c) => c.military ? PANIC_SPEED * POLICE_PACE * 0.95 :", "  const copSpeed = (c) => CHAPTER && c.military && !c.robot ? 2.4 /* c756: 저격수 · 군인 2.4 */ : c.military ? PANIC_SPEED * POLICE_PACE * 0.95 :")
rep("      c.hp = c.maxHp = c.sniper ? POLICE_HP * 2 * 1.1 / 2 :", "      c.hp = c.maxHp = c.sniper ? POLICE_HP * 2 * 1.1 / 2 * (CHAPTER ? 1.2 : 1) /* c756: 저격수 체력 20% */ :")
pathlib.Path('c756_patch.py').write_text('C756_R = ' + repr(R) + '\n')
print(len(R))
