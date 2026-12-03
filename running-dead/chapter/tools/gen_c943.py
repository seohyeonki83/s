import pathlib, re
s = pathlib.Path('c942.mjs').read_text()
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

subs("const COLOR = { me:", [("me: 0x3f5028 ", "me: 0x2b4d36 /* c943: 좀비 녹색 (살짝 청록 · 채도 낮게) */ "), ("ally: 0x4c5c32 ", "ally: 0x355941 /* c943: 좀비 녹색 (살짝 청록 · 채도 낮게) */ ")])
rep("puff(x, 0.6, z, i % 2 ? 0x7ed3a0 : 0x4c5c32", "puff(x, 0.6, z, i % 2 ? 0x7ed3a0 : 0x355941")
rep("type === 'zombie' ? '#4c5c32'", "type === 'zombie' ? '#355941'")
pathlib.Path('c943_patch.py').write_text('C943_R = ' + repr(R) + '\n')
print(len(R))
