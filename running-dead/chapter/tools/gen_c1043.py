import pathlib, re
s = pathlib.Path('c1042.mjs').read_text()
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

# c1043: 위 재화는 그 화면에 필요한 것만 — 지도 = 에너지 · 성장 = 유전자 + 특성 포인트 · 뽑기 · 상점 = 보석 · 무기 강화 · 설정 = 없음
rep("let h = `<div class=\"top\"><div class=\"gp\">${CH_GENE_I(20)}", "ov.dataset.m = mode || 'map';   /* c1043 */\n      let h = `<div class=\"top\"><div class=\"gp gnw\">${CH_GENE_I(20)}")
rep("const tabOn = () => { for (const b", "const tabOn = () => { ov.dataset.m = mode || 'map';   /* c1043 */ for (const b")
rep("#outg .gof:empty{display:none}", "#outg .gof:empty{display:none}\n#outg .top .gp{display:none}#outg[data-m=map] .top .enw,#outg[data-m=ug] .top .gnw,#outg[data-m=ug] .top .tpw,#outg[data-m=trs] .top .tpw,#outg[data-m=eqs] .top .gmw,#outg[data-m=shop] .top .gmw{display:flex}#outg .top .ttl{flex:1}")

pathlib.Path('c1043_patch.py').write_text('C1043_R = ' + repr(R) + '\n')
print(len(R))
