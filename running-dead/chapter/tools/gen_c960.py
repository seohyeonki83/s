import pathlib, re
s = pathlib.Path('c959.mjs').read_text()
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


rep("    landHit(c, z, z === me && hasVest ? base * vestK(lvE('vest')) : base);   // 방탄복", "    const bk = CHAPTER && (c.sniper || (c.soldier && !c.gtCar)) ? 0.97 : 1;   /* c960: 저격수 · 군인 · 터렛 · 사각 로봇 3% ↓ (건트럭 그대로) */\n    landHit(c, z, z === me && hasVest ? base * bk * vestK(lvE('vest')) : base * bk);   // 방탄복")
sub("const base = CHAPTER ? (c.sniper ? CH_DMG_SN", ": 37 * 0.95 /* c959: 경찰 5% ↓ */", ": 37 * 27 / 28.267859704210423 /* c960: 경찰 한 발 27 (스테이지 1 기준) */ * 0.95 /* c959: 경찰 5% ↓ */")
sub("    me.maxHp = MY_HP * CH_UPK.hp * (CHAPTER ? 1.03 * 1.05 * 1.04 : 1)", "(CHAPTER ? 1.03 * 1.05", "(CHAPTER ? 1.03 /* c960: 3% ↑ */ * 1.03 * 1.05")
pathlib.Path('c960_patch.py').write_text('C960_R = ' + repr(R) + '\n')
print(len(R))
