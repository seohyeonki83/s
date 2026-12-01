import pathlib, re
s = pathlib.Path('c740.mjs').read_text()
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


# ══ c741: 건트럭 이동 속도 20% 더 느리게 ══
sub("    const spd = (car.tkSeen && !car.gt", "* (car.gt ? 0.85 * 0.8 : 1)   /* c631: 20% 더 · c628: 건트럭 15% 느리게 */", "* (car.gt ? 0.85 * 0.8 * 0.8 : 1)   /* c741: 20% 더 · c631: 20% 더 · c628: 건트럭 15% 느리게 */")
pathlib.Path('c741_patch.py').write_text('C741_R = ' + repr(R) + '\n')
print(len(R))
