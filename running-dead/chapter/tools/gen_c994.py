import pathlib, re
s = pathlib.Path('c993.mjs').read_text()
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


# 첫 클리어 보석: 쉬움 10 · 보통 20 · 어려움 30 (전: 어려움만 30)
sub("  const CH_GEM_CLR = 30, CH_GEM_SUB = 5;", "const CH_GEM_CLR = 30, CH_GEM_SUB = 5;", "const CH_GEM_CLR = { e: 10, n: 20, h: 30 } /* c994: 첫 클리어 보석 쉬움 10 · 보통 20 · 어려움 30 */, CH_GEM_SUB = 5;")
sub("<div class=\"lb\">클리어 보상</div><div class=\"gi\">${CH_GENE_I()}${g}", "${d === 'h' ? ` · ${CH_GEM_I(14)}${CH_GEM_CLR}` : ''}", " · ${CH_GEM_I(14)}${CH_GEM_CLR[d]}")
subs("      if (!CH_SV.clr[key]) { chAnimKey", [("(CH_DIF === 'h' ? ' · 💎+' + CH_GEM_CLR : '')", "' · 💎+' + CH_GEM_CLR[CH_DIF]"), ("if (CH_DIF === 'h') CH_SV.gem = (CH_SV.gem || 0) + CH_GEM_CLR;", "CH_SV.gem = (CH_SV.gem || 0) + CH_GEM_CLR[CH_DIF];")])
pathlib.Path('c994_patch.py').write_text('C994_R = ' + repr(R) + '\n')
print(len(R))
