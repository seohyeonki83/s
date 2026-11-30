import pathlib, re
s = pathlib.Path('c707.mjs').read_text()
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


# ══ c708: 특공대 출동 연출 3분의 1 짧게 (2.2초 → 1.47초) · 보스 출동은 그대로 ══
rep("      const D = boss ? 2800 : 2200;\n", "      const D = boss ? 2800 : Math.round(2200 * 2 / 3);   /* c708: 특공대 출동 3분의 1 짧게 */\n")
sub("fxTimer(fx, () => { el.remove(); squadAnim = false;", "}, 3050);   // v486", "}, CHAPTER && !boss ? Math.round(3050 * 2 / 3) : 3050);   /* c708 */   // v486")
pathlib.Path('c708_patch.py').write_text('C708_R = ' + repr(R) + '\n')
print(len(R))
