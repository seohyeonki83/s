import pathlib, re
s = pathlib.Path('c716.mjs').read_text()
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


# ══ c717: 경보 출동 간격 40 · 25 · 23 · 22 · 22초 · 수상함(과 그 전)에는 랜드마크 사수 출동 없음 ══
sub("  const CH_DISP_N = [[2, 2], [2, 3], [3, 4], [4, 4], [5, 6]], CH_DISP_T = [35, 30, 25, 23.5, 22];", "CH_DISP_T = [35, 30, 25, 23.5, 22];", "CH_DISP_T = [40, 25, 23, 22, 22];   /* c717 */")
rep("      if (B.called || !CH_LM.has(B.type)) continue;\n", "      if (B.called || !CH_LM.has(B.type)) continue;\n      if (chALv() <= 1) continue;   /* c717: 수상함(과 그 전)에는 랜드마크 사수 출동 없음 — 경계부터 (그때 안에 있으면 그때 출동) */\n")
pathlib.Path('c717_patch.py').write_text('C717_R = ' + repr(R) + '\n')
print(len(R))
