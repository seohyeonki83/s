import pathlib, re
s = pathlib.Path('c799.mjs').read_text()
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

# ══ c800: 샷건 경찰 한 방 = 30 (스테이지 1 기준 · 스테이지 강화는 그대로 곱해짐) ══
rep("const dmg = CH_DMG_PO / 5 * 1.4 * 2 * 1.5;", "const dmg = 30 / (CH_EMUL * CH_E7);   /* c800: 한 방 30 (전: 26.18) */")
pathlib.Path('c800_patch.py').write_text('C800_R = ' + repr(R) + '\n')
print(len(R))
