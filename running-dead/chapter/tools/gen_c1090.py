import pathlib, re, json
s = pathlib.Path('c1089.mjs').read_text()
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
def before(anchor, new):
    L = line(anchor); rep(L + '\n', new.strip('\n') + '\n' + L + '\n')

# c1090: 시작 장비 — 장비마다 돋보기 (누르면 그 장비 설명)
KS = ['book', 'bag', 'rage', 'crowbar', 'vest', 'shoes', 'catalyst', 'blood', 'revive', 'teeth', 'acid', 'acidp', 'parasite', 'linger']
D = {}
for k in KS:
    m = re.search(r"^      " + k + r": \['(.*?)', '(.*?)', (?:'(.*?)'|\()", s, re.M); assert m, k
    D[k] = m.group(3) or m.group(2)
before("  const chWpnI = (k, px) => { let b = CH_WPN_SVG[k];", "  const CH_GEAR_DS = " + json.dumps(D, ensure_ascii=False) + ";   // c1090: 장비 설명 (로비 돋보기)")
subs("      return `<div class=\"de\"><div><span>제외</span>${X.length}/${S}</div></div><div style=\"display:grid;grid-template-columns:repeat(7,1fr);gap:5px;margin-top:7px\">`",
     [("grid-template-columns:repeat(7,1fr);gap:5px;margin-top:7px", "grid-template-columns:repeat(4,auto);justify-content:space-between;gap:8px 4px;margin:8px -32px 0 0")])
subs("        return `<button data-gx=\"${k}\" aria-label=\"${nm}\" style=\"position:relative;aspect-ratio:1;min-width:0;padding:0;",
     [("return `<button data-gx=", "return `<span style=\"display:flex;align-items:center;gap:3px\"><button data-gx="),
      ("position:relative;aspect-ratio:1;min-width:0;padding:0;", "position:relative;width:40px;height:40px;flex:none;padding:0;"),
      ("</button>`; }).join('')", "</button><button data-gi=\"${k}\" aria-label=\"${nm} 설명\" style=\"width:28px;height:28px;flex:none;padding:0;border-radius:9px;background:#252e3b;display:flex;align-items:center;justify-content:center\">${CH_MIS_MAG0}</button></span>`; }).join('')")])
sub("        (b) => { if (b.dataset.gx) {", "(b) => { if (b.dataset.gx) {",
    "(b) => { if (b.dataset.gi) { const q = CH_GEAR.find((g) => g[0] === b.dataset.gi); swPop(`<div class=\"t\" style=\"display:flex;align-items:center;justify-content:center;gap:8px\"><svg viewBox=\"0 0 24 24\" width=\"26\" height=\"26\">${q[2]}</svg>${q[1]}</div><div style=\"font:700 15px/1.55 system-ui;color:#d9e1ec;word-break:keep-all;text-align:left;margin:4px 2px 10px\">${CH_GEAR_DS[q[0]]}</div>`); return; }   /* c1090 */ if (b.dataset.gx) {")
pathlib.Path('c1090_patch.py').write_text('C1090_R = ' + repr(R) + '\n')
print('GEN_OK', len(R))
