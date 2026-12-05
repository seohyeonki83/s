import pathlib, re
s = pathlib.Path('c1044.mjs').read_text()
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

# c1045: 뽑기 게이지 — 아래 등급 카드도 조각으로 게이지에 찬다 (일반 1장 = 고급 1/10장 …) · 다 찬 장수는 진하게, 조각은 옅게
rep("pc = mx ? 100 : Math.max(0, Math.min(100, have / need * 100)),",
    "pc = mx ? 100 : Math.max(0, Math.min(100, have / need * 100)), pf = mx ? 0 : Math.max(0, Math.min(100 - pc, a.slice(0, gr).reduce((t, n, i) => t + n / CH_MG.slice(i, gr).reduce((m, x) => m * x, 1), 0) / need * 100)),   /* c1045: 아래 등급 조각 */")
rep('<div class="wgb"><i style="width:${pc.toFixed(1)}%;background:${mx ? CH_GR[4].col : CH_GR[gr].col}"></i></div>',
    '<div class="wgb"><i style="width:${pc.toFixed(1)}%;background:${mx ? CH_GR[4].col : CH_GR[gr].col}"></i><i class="pf" style="width:${pf.toFixed(1)}%;background:${CH_GR[gr].col}"></i></div>')
rep("#outg .wr .wgb i{display:block;height:100%;border-radius:4px}", "#outg .wr .wgb i{display:block;height:100%;border-radius:4px}#outg .wr .wgb{display:flex}#outg .wr .wgb i{flex:none}#outg .wr .wgb i.pf{opacity:.4;border-radius:0 4px 4px 0}#outg .wr .wgb i:first-child[style*='width:0.0%']+i.pf{border-radius:4px}")

pathlib.Path('c1045_patch.py').write_text('C1045_R = ' + repr(R) + '\n')
print(len(R))
