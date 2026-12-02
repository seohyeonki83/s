import pathlib, re
s = pathlib.Path('c849.mjs').read_text()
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


# ══ c850: 무기 강화 머리칸 — 위에 붙박이 (스크롤 밖) · 아이콘 · 이름 (왼쪽) · 등급 (오른쪽) · 설명·뽑기 버튼 없앰 ══
subs("const gr = chWpGr(ehSel), G = CH_GR[gr], head = ", [
  ("""<div class="t"><div class="n">${CH_ENH[ehSel].wp} <b>${G.nm}</b></div><div class="s">${CH_WP_BASE[ehSel]}</div></div><button class="go2" data-gcgo="1">뽑기</button></div>`""", """<div class="n">${CH_ENH[ehSel].wp}</div><b class="gr">${G.nm}</b></div>`"""),
  ("chWpImg(ehSel, gr, 46)", "chWpImg(ehSel, gr, 34)"),
  ('<div class="ehg" style=', '<div class="ehg e3" style=')])
rep("""openSheet(`<div class="eh2"><div class="cs">${head}${cards}</div>""", """openSheet(`<div class="eh2">${head}<div class="cs">${cards}</div>""")
CSS = r'''#outg .eh2 .ehg.e3{flex:none!important;margin:0 0 8px;padding:6px 12px;gap:10px}#outg .eh2 .ehg.e3 .n{flex:1;min-width:0;font:900 17px system-ui;color:#e8ecf2;text-align:left}#outg .eh2 .ehg.e3 .gr{flex:none;font:900 16px system-ui;color:var(--c)}
'''
rep("#outg .gmw b{color:#9cf0ff}", "#outg .gmw b{color:#9cf0ff}" + CSS)
pathlib.Path('c850_patch.py').write_text('C850_R = ' + repr(R) + '\n')
print(len(R))
