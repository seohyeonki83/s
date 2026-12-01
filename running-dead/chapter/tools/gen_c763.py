import pathlib, re
s = pathlib.Path('c762.mjs').read_text()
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


# ══ c763: 특공대 사각 로봇 1대 — 다시 늘 (c755 50% 취소) ══
rep("      if (Math.random() < 0.5) P[0][1].push('robot');   /* c755: 50% · c714: 특공대마다 사각 로봇 1 */", "      P[0][1].push('robot');   /* c763: 다시 늘 (c755 취소) · c714: 특공대마다 사각 로봇 1 */")
rep("const C1 = [S_, G_, G_, G_].concat(Math.random() < 0.5 ? ['robot'] : []);   /* c755: 50% · c714 */", "const C1 = [S_, G_, G_, G_, 'robot'];   /* c763 · c714 */")
rep("if (Math.random() < 0.5) L[0].push('robot');   /* c755: 50% · c714: 특공대마다 사각 로봇 1 */", "L[0].push('robot');   /* c763: 다시 늘 · c714: 특공대마다 사각 로봇 1 */")
pathlib.Path('c763_patch.py').write_text('C763_R = ' + repr(R) + '\n')
print(len(R))
