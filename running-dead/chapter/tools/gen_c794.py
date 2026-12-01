import pathlib, re
s = pathlib.Path('c793.mjs').read_text()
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

# ══ c794: 보물상자에서 나오는 판 안 장비 14종은 원래대로 (크기 1.65 · 그리는 순서 원래) — 박스 장비 5종만 1.5배 · 맨 위 ══
rep("const eqK = CHAPTER && ITEM[kind] && ITEM[kind].passive ? 1.5 : 1;   /* c793: 2배 → 1.5배 */", "const eqK = 1;   /* c794: 상자 장비는 원래 크기 */")
pathlib.Path('c794_patch.py').write_text('C794_R = ' + repr(R) + '\n')
print(len(R))
