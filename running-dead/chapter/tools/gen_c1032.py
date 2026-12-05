import pathlib, re
s = pathlib.Path('c1031.mjs').read_text()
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

rep("const CH_GEM_CLR = { e: 10, n: 20, h: 30 }", "const CH_GEM_CLR = { e: 50, n: 50, h: 50 } /* c1032: 첫 클리어 보석 모두 50 */")
rep("CH_GEM_SUB = 5;", "CH_GEM_SUB = 10 /* c1032: 서브 미션 보석 10 */;")
rep("#outg .rw .gi{display:flex;align-items:center;gap:4px;background:#11161e;border-radius:10px;padding:4px 9px;", "#outg .rw .gi{display:flex;align-items:center;gap:3px;background:#11161e;border-radius:10px;padding:4px 7px;white-space:nowrap;")
rep("#outg .rw .lb{flex:1;line-height:1.3}", "#outg .rw .lb{flex:1;line-height:1.3;word-break:keep-all}")

pathlib.Path('c1032_patch.py').write_text('C1032_R = ' + repr(R) + '\n')
print(len(R))
