import pathlib, re
s = pathlib.Path('c1065.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor))
    i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def subs(anchor, pairs):
    L = line(anchor); N = L
    for x, y in pairs:
        assert N.count(x) == 1, (anchor[:60], x[:80], N.count(x)); N = N.replace(x, y)
    rep(L, N)
def sub(anchor, x, y): subs(anchor, [(x, y)])

# c1066: 단락 열기 — 랜드마크만이 아니라 그 단락 보물상자 전부 (창고 · 집 포함)
rep("if (B.parent || !CH_LM.has(B.type) || !(B.safe || B.done)) continue;", "if (B.parent || !(B.safe || B.done)) continue;   /* c1066: 보물상자가 있던 건물 전부 */")
rep("/* c1063: 내 단락 랜드마크 보물상자 획득률", "/* c1066: 내 단락 보물상자(창고 · 집 · 랜드마크 전부) 획득률")

pathlib.Path('c1066_patch.py').write_text('C1066_R = ' + repr(R) + '\n')
print(len(R))
