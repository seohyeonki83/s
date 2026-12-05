import pathlib, re
s = pathlib.Path('c1046.mjs').read_text()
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

# c1047: 소탕 보상 창 — '현재' 글씨 빼기 (파란 테두리만)
rep("`<th${on(q)}>${q === p ? '<em>현재</em>' : ''}서브 미션 완료", "`<th${on(q)}>서브 미션 완료")
rep("#outg .gof:empty{display:none}", "#outg .gof:empty{display:none}\n#outg .swp table{margin-top:2px!important}")

pathlib.Path('c1047_patch.py').write_text('C1047_R = ' + repr(R) + '\n')
print(len(R))
