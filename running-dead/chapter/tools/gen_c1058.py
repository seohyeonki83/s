import pathlib, re
s = pathlib.Path('c1057.mjs').read_text()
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

# c1058: 등급별 장수 — 합성까지 몇 장인지 (12/10 · 3/8)
rep("${a.map((n, i) => n ? `<span><em style=\"color:${CH_GR[i].col}\">${CH_GR[i].nm}</em> ${n}</span>` : '').join('')}",
    "${a.map((n, i) => n ? `<span><em style=\"color:${CH_GR[i].col}\">${CH_GR[i].nm}</em> ${i < 4 ? `<b${n >= CH_MG[i] ? ' class=\"ok\"' : ''}>${n}</b><small>/${CH_MG[i]}</small>` : n}</span>` : '').join('')}")
rep("#outg .wr .wgl span{color:#c9d2de}", "#outg .wr .wgl span{color:#c9d2de}#outg .wr .wgl b{font-weight:900;color:#fff}#outg .wr .wgl b.ok{color:#5fd38f}#outg .wr .wgl small{font:800 11px system-ui;color:#8fa0b8}")

pathlib.Path('c1058_patch.py').write_text('C1058_R = ' + repr(R) + '\n')
print(len(R))
