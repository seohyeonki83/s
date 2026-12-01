import pathlib, re
s = pathlib.Path('c747.mjs').read_text()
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


# ══ c748: 경찰 · 군인 공격력 5% 더 낮춤 (로봇 · 터렛 · 샷건 · 저격수 그대로) ══
rep("37 * 0.95 / (CH_EMUL", "37 * 0.95 * 0.95 /* c748 */ / (CH_EMUL", 2)
rep("CH_DMG_SO * (c.robot ? 1 : 0.95)", "CH_DMG_SO * (c.robot ? 1 : 0.95 * 0.95 /* c748 */)", 2)
pathlib.Path('c748_patch.py').write_text('C748_R = ' + repr(R) + '\n')
print(len(R))
