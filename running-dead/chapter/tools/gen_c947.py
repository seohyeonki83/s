import pathlib, re
s = pathlib.Path('c946.mjs').read_text()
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

# 군인 계열 캐릭터 = 더 밝은 갈색 (밝기 25% · 채도 10% ↑) — 나와 겹쳐도 보이게
subs("const COLOR = { me:", [("sniper: 0x6b592f ", "sniper: 0x8a7137 /* c947: 더 밝은 갈색 */ "), ("soldier: 0x7d6a3c ", "soldier: 0xa08647 /* c947: 더 밝은 갈색 */ ")])
rep("0x5b4f2c", "0x756434", 4)          # 군사 로봇 몸 · 기본색 · 파편
rep("'#5a471a'", "'#755a1d'")           # 군사 로봇 소개 아이콘
rep("color: 0x332910,", "color: 0x423412 /* c947 */,")   # 군사 로봇 테두리
rep("0x66593a", "0x827046", 7)          # 터렛
rep("'#817149'", "'#a58f58'"); rep("'#564b31'", "'#6e5f3b'")   # 공격 드론 팔 · 몸통
pathlib.Path('c947_patch.py').write_text('C947_R = ' + repr(R) + '\n')
print(len(R))
