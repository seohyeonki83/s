import pathlib, re
s = pathlib.Path('c958.mjs').read_text()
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


rep("    return;   /* c904: 특공대 군인 1.25배 없앰 */\n    const g = groups.reduce((n, L) => n + L.filter((t) => t === 'soldier').length, 0), add = Math.round(g * CH_MORE) - g;",
    "    if (CH_DIF !== 'h') return;   /* c959: 어려움만 특공대 군인 20% 더 (소수점은 확률로) · c904: 1.25배 없앰 */\n    const g = groups.reduce((n, L) => n + L.filter((t) => t === 'soldier').length, 0), x = g * 0.2, add = Math.floor(x) + (Math.random() < x % 1 ? 1 : 0);")
sub("const [lo, hi] = CH_DISP_N[", "(lo + Math.floor(Math.random() * (hi - lo + 1)))", "(lo + Math.floor(Math.random() * (hi - lo + 1))) * (CH_DIF === 'h' ? 1.2 : 1) /* c959: 어려움 출동 경찰 20% 더 */")
sub("const base = CHAPTER ? (c.sniper ? CH_DMG_SN", ": 37 * 0.95 * 0.95 * 0.95 * 0.95 * 1.05", ": 37 * 0.95 /* c959: 경찰 5% ↓ */ * 0.95 * 0.95 * 0.95 * 0.95 * 1.05")
sub("  const allyMaxHp = () => (CHAPTER ? 1.03 * 1.05", "(CHAPTER ? 1.03 * 1.05", "(CHAPTER ? 1.03 /* c959: 3% ↑ */ * 1.03 * 1.05")
pathlib.Path('c959_patch.py').write_text('C959_R = ' + repr(R) + '\n')
print(len(R))
