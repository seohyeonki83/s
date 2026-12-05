import pathlib, re
s = pathlib.Path('c1036.mjs').read_text()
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

rep("add += 500; R.push(['🎓', '튜토리얼 첫 클리어', 500, true]);",
    "add += 500; R.push(['🎓', '튜토리얼 첫 클리어 · 💎+' + CH_GEM_TUT, 500, true]); CH_SV.gem = (CH_SV.gem || 0) + CH_GEM_TUT;   /* c1037: 보석 30 */")
rep("CH_GEM_SUB = 10 /* c1032: 서브 미션 보석 10 */;", "CH_GEM_SUB = 10 /* c1032: 서브 미션 보석 10 */, CH_GEM_TUT = 30 /* c1037: 튜토리얼 첫 클리어 보석 */;")
rep("<div class=\"gi\">${CH_GENE_I()}500</div>", "<div class=\"gi\">${CH_GENE_I()}500 · ${CH_GEM_I(14)}${CH_GEM_TUT}</div>")
rep("genes: t2 ? 530 : 0, clr: {}", "genes: t2 ? 530 : 0, gem: t2 ? CH_GEM_TUT : 0 /* c1037 */, clr: {}")

pathlib.Path('c1037_patch.py').write_text('C1037_R = ' + repr(R) + '\n')
print(len(R))
