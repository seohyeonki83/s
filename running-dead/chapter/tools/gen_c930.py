import pathlib, re
s = pathlib.Path('c929.mjs').read_text()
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

AL, ME = '0x7d9450', '0x3f5226'
subs("const COLOR = { me: 0x3366f2,", [("me: 0x3366f2,", "me: " + ME + " /* c930: 진한 썩은 녹색 */,"), ("ally: 0x8aa4f5,", "ally: " + AL + " /* c930: 썩은 녹색 */,")])
sub("puff(x, 0.6, z, i % 2 ? 0x7ed3a0 : 0x8aa4f5", "0x8aa4f5", AL)
sub("type === 'zombie' ? '#8aa4f5'", "'#8aa4f5'", "'#7d9450'")
# 좀비 피 = 밝은 녹색
rep("(G ? (i % 3 ? 0x3fae2a : 0x7fe04a)", "(G ? (i % 3 ? 0x6aef2a : 0x9dff3a)")
rep("(g ? (i % 3 ? 0x3fae2a : 0x7fe04a)", "(g ? (i % 3 ? 0x6aef2a : 0x9dff3a)")
rep("(i ? 0x2a7a1a : 0x3c9e24)", "(i ? 0x5fd02a : 0x7ae83a)")
rep("(i % 2 ? 0x2f8f1f : 0x3fae2a)", "(i % 2 ? 0x6aef2a : 0x9dff3a)")
pathlib.Path('c930_patch.py').write_text('C930_R = ' + repr(R) + '\n')
print(len(R))
