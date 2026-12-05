import pathlib, re
s = pathlib.Path('c1075.mjs').read_text()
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

# c1076: 상점 전체 — 카드 · 패스 · 일일 상점(무료 · 광고 · 보석 교환) · 패키지 · 보석 · 에너지 (가상 결제)
SHOP = pathlib.Path('c1076_shop.js').read_text()
i = s.index("    const shopSheet = (pop) => {"); j = s.index("shopSheet(true); }); };", i) + len("shopSheet(true); }); };")
rep(s[i:j], SHOP.rstrip('\n'))
CSS = ("#outg[data-m=shop] .top .gnw{display:flex}#outg[data-m=shop] .top{background:linear-gradient(#161c25 75%,rgba(22,28,37,0))}"
  "#outg .shp .pk{display:flex;flex-wrap:wrap;align-items:center;gap:8px 10px;padding:11px 12px;border-radius:16px;background:linear-gradient(#232c3a,#1a212c);border:2px solid #3a4a62}"
  "#outg .shp .pk.cd2.on{border-color:#ffd34d}"
  "#outg .shp .pn2{flex:1 1 100%;display:flex;flex-direction:column;font:900 15px system-ui;color:#fff}#outg .shp .pn2 small{font:700 12px system-ui;color:#9aa6b8;margin-top:2px}"
  "#outg .shp .pk .pr{flex:1;display:flex;flex-wrap:wrap;gap:4px 10px}#outg .shp .pk .sb{width:auto;flex:none;min-width:112px;padding:9px 12px}"
  "#outg .shp .ri{display:inline-flex;align-items:center;gap:3px;font:900 14px system-ui;color:#e8ecf2}"
  "#outg .shp .sg .si{flex-wrap:wrap;justify-content:center;min-height:44px}#outg .shp .sg .si .ri{flex-direction:column;gap:0;font-size:13px}"
  "#outg .shp .sb.won{background:linear-gradient(#5be38a,#23a85a)}#outg .shp .sb.gold{background:linear-gradient(#ffd34d,#f0a012);color:#2b1400}#outg .shp .sb.ad{background:linear-gradient(#c79bff,#8a52e6)}"
  "#outg .shp .sb:disabled{background:#2c3442;color:#6b7686}"
  "#outg .swp .py .pr.big{display:flex;flex-wrap:wrap;justify-content:center;gap:6px 14px}#outg .swp .py .ri{display:inline-flex;align-items:center;gap:4px;font:900 18px system-ui;color:#fff}#outg .swp .py small{text-align:center;line-height:1.5}"
  "#outg .swp .rgot{display:flex;flex-wrap:wrap;justify-content:center;gap:10px 16px;margin:10px 0 14px}#outg .swp .rgot span{display:flex;flex-direction:column;align-items:center;gap:3px}#outg .swp .rgot b{font:900 16px system-ui;color:#ffd34d}"
  "#outg .adx{position:absolute;inset:0;z-index:80;background:#000;display:flex;align-items:center;justify-content:center}#outg .adx .adb{display:flex;flex-direction:column;align-items:center;gap:8px}#outg .adx .adl{padding:2px 8px;border-radius:5px;background:#ffd34d;color:#000;font:900 13px system-ui}#outg .adx .adm{font:900 30px system-ui;color:#fff}#outg .adx .ads{font:700 13px system-ui;color:#8a96a8}"
  "#outg .adx .adt{position:absolute;top:calc(14px + env(safe-area-inset-top,0px));right:14px;width:36px;height:36px;border-radius:50%;background:rgba(255,255,255,.15);display:flex;align-items:center;justify-content:center;font:900 16px system-ui;color:#fff}#outg .adx .adt.cx{background:rgba(255,255,255,.3)}")
rep("@keyframes shpPop{", CSS + "@keyframes shpPop{")
# 프리미엄 패스 — 클리어 보상 (판 유전자 + 첫 클리어 · 서브 미션) +50% · 클리어마다 보석 5
rep("    CH_SV.genes += add; chSave();\n    const G = CH_GENE_I(16);", "    if (CH_RUN && win && CH_SV.shop && CH_SV.shop.pass) { const pb = Math.round((chRunGenes + add) * 0.5); add += pb; CH_SV.gem = (CH_SV.gem || 0) + 5; R.push(['🎟️', '프리미엄 패스 +50% · 💎+5', pb, true]); }   /* c1076 */\n    CH_SV.genes += add; chSave();\n    const G = CH_GENE_I(16);")
# 프리미엄 패스 — 소탕 +50%
rep("const p = chSwPct(key), r = chSwRw(selD, p), K = CH_EU_TABS.slice(), got = {};", "const p = chSwPct(key), r0 = chSwRw(selD, p), pz = !!(CH_SV.shop && CH_SV.shop.pass), r = pz ? { g: Math.round(r0.g * 1.5), e: Math.round(r0.e * 1.5) } : r0 /* c1076: 프리미엄 패스 +50% */, K = CH_EU_TABS.slice(), got = {};")

pathlib.Path('c1076_patch.py').write_text('C1076_R = ' + repr(R) + '\n')
print(len(R))
