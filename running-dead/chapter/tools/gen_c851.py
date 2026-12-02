import pathlib, re
s = pathlib.Path('c850.mjs').read_text()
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


# ══ c851: 무기 강화 — 아래 무기 탭은 아이콘만 (이름 글자 없앰) ══
sub("const tabs = `<div class=\"eht\">", "${chWpnI(k, 28)}<span>${CH_ENH[k].wp}</span>", "${chWpnI(k, 30)}")
CSS = r'''#outg .eh2 .eht button{padding:7px 1px!important;justify-content:center}#outg .eh2 .eht button svg,#outg .eh2 .eht button img{width:30px!important;height:30px!important}
'''
rep("#outg .gmw b{color:#9cf0ff}", "#outg .gmw b{color:#9cf0ff}" + CSS)
pathlib.Path('c851_patch.py').write_text('C851_R = ' + repr(R) + '\n')
print(len(R))
