import pathlib, re
s = pathlib.Path('c1053.mjs').read_text()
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

# c1054: 뽑기 정보 — 확률 빼고 합성 장수만
a = s.index("      const o = swPop(`<div class=\"t\">뽑기 정보</div>` +"); b = s.index("      o.querySelector('.bx').classList.add('gi2'); };", a)
rep(s[a:b], "      const o = swPop(`<div class=\"t\">뽑기 정보</div>` +\n        `<div class=\"gh\">합성 (같은 무기끼리 자동)</div><table class=\"gt\">${[0, 1, 2, 3].map((i) => `<tr><td>${gr(i)} ${CH_MG[i]}장</td><td>→</td><td>${gr(i + 1)} 1장</td></tr>`).join('')}</table>`);\n")

pathlib.Path('c1054_patch.py').write_text('C1054_R = ' + repr(R) + '\n')
print(len(R))
