import pathlib, re
s = pathlib.Path('c1047.mjs').read_text()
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

# c1048: 소탕 보상 창 — 스테이지 · 에너지 줄 빼기
rep('<div class="t">소탕 보상</div><div class="s">스테이지 ${selN} · ${CH_DIF_NM[selD]} · ${CH_EN_I(14)}${CH_EN_SW} 소모</div>', '<div class="t">소탕 보상</div>')
rep("#outg .gof:empty{display:none}", "#outg .gof:empty{display:none}\n#outg .swp .t+table{margin-top:18px!important}")

pathlib.Path('c1048_patch.py').write_text('C1048_R = ' + repr(R) + '\n')
print(len(R))
