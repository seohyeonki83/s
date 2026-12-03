import pathlib, re
s = pathlib.Path('c952.mjs').read_text()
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


subs("const COLOR = { me:", [("me: 0x2d653e ", "me: 0x266038 /* c953: 채도 12% ↑ · 밝기 8% ↓ */ "), ("sniper: 0x8e6633 ", "sniper: 0x885e2a /* c953: 채도 12% ↑ · 밝기 8% ↓ */ "), ("soldier: 0xa97c3e ", "soldier: 0xa17333 /* c953: 채도 12% ↑ · 밝기 8% ↓ */ ")])
rep("color: 0x1d4228 /* c952 */", "color: 0x193f24 /* c953 · c952 */")
sub("SNIPER_KD * 0.8 /* c898: 넉백 80% */", "SNIPER_KD * 0.8 /* c898: 넉백 80% */", "SNIPER_KD * 0.8 /* c898: 넉백 80% */ * 0.8 /* c953: 진압 넉백 거리 20% ↓ */")
pathlib.Path('c953_patch.py').write_text('C953_R = ' + repr(R) + '\n')
print(len(R))
