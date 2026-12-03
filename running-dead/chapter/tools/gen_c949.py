import pathlib, re
s = pathlib.Path('c948.mjs').read_text()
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

# 군인 계열 캐릭터 = 빨강 쪽으로 8도 + 채도 10% ↑
subs("const COLOR = { me:", [("sniper: 0x8a7137 ", "sniper: 0x8e6633 /* c949: 빨강 살짝 · 채도 ↑ */ "), ("soldier: 0xa48843 ", "soldier: 0xa97c3e /* c949: 빨강 살짝 · 채도 ↑ */ ")])
rep("0x756434", "0x785c31", 4); rep("'#755a1d'", "'#794f19'"); rep("color: 0x423412 /* c947 */,", "color: 0x442e10 /* c949 · c947 */,")
rep("0x827046", "0x856843", 7); rep("'#a58f58'", "'#a98554'"); rep("'#6e5f3b'", "'#715938'")
pathlib.Path('c949_patch.py').write_text('C949_R = ' + repr(R) + '\n')
print(len(R))
