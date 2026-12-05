import pathlib, re
s = pathlib.Path('c1038.mjs').read_text()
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

# c1039: 무기 등급 = 합성(10개) 대신 누적 카드 — 고급 10 · 전설 +75 · 신화 +155 · 초월 +200 (누적 10 · 85 · 240 · 440)
rep("const chWpGr = (k) => { const a = (CH_SV.wp || {})[k] || []; for (let i = 4; i >= 1; i--) if (a[i] > 0) return i; return 0; };",
    "const CH_WC_T = [0, 10, 85, 240, 440];   /* c1039: 등급마다 누적 카드 (고급 10 · 전설 +75 · 신화 +155 · 초월 +200) — 뽑기 5장 · 보석 10 · 30스테이지에 6종 전부 초월 */\n"
    "  const chWc = (k) => { if (!CH_SV.wc) { CH_SV.wc = {}; for (const [q, a] of Object.entries(CH_SV.wp || {})) CH_SV.wc[q] = (a || []).reduce((s, n, i) => s + (n || 0) * (i ? CH_WC_T[i] : 1), 0); }   /* c1039: 예전 보관함 → 카드 수 (고급 1개 = 10장 · 전설 = 85장 …) */ return CH_SV.wc[k] || 0; };\n"
    "  const chWpGr = (k) => { const c = chWc(k); for (let i = 4; i >= 1; i--) if (c >= CH_WC_T[i]) return i; return 0; };   /* c1039 */")
rep("CH_GC_COST = 10, CH_GC_FREE = true;", "CH_GC_COST = 10, CH_GC_FREE = false /* c1039: 유료 — 보석 10 */;")
rep("chWpA(k)[gr]++; got.push([k, gr]);", "chWc(k); CH_SV.wc[k] = (CH_SV.wc[k] || 0) + (gr ? CH_WC_T[gr] : 1); got.push([k, gr]);   /* c1039: 고급 카드 = 10장 · 전설 카드 = 85장 */")
rep("  function chEqDrop(k, x, z, space) {          // c750", "  function chEqDrop(k, x, z, space) { if (CHAPTER) return;   /* c1039: 판 안 무기 카드 드롭 없음 (등급 곡선은 뽑기로만) */          // c750")
# 보관함 줄: 등급별 개수 + 합성 버튼 → 다음 등급까지 게이지
_L = pathlib.Path('c1038.mjs').read_text().split('\n')
_i = next(i for i, l in enumerate(_L) if l.startswith('      const row = (k) => { const a = chWpA(k), gr = chWpGr(k), mg = chMergeAt(k)'))
_old2 = _L[_i + 2]; _old3 = _L[_i + 3]
assert _old2.lstrip().startswith('`<div class="wc">') and _old3.lstrip().startswith('`<button class="mg"'), (_old2[:40], _old3[:40])
rep(_old2 + '\n' + _old3, "          `${(() => { const c = chWc(k), mx = gr >= 4, N = CH_GR[Math.min(4, gr + 1)], lo = CH_WC_T[gr], hi = CH_WC_T[Math.min(4, gr + 1)], pc = mx ? 100 : Math.max(0, Math.min(100, (c - lo) / (hi - lo) * 100)), hot = nw && nw.some(([q]) => q === k);\n"
    "            return `<div class=\"wg${hot ? ' nw' : ''}\"><div class=\"wgb\"><i style=\"width:${pc.toFixed(1)}%;background:${mx ? CH_GR[4].col : N.col}\"></i></div><div class=\"wgt\">${mx ? `<span>최고 등급</span><b>카드 ${c}</b>` : `<span><em style=\"color:${N.col}\">${N.nm}</em>까지</span><b>${c - lo}<small>/${hi - lo}</small></b>`}</div></div>`; })()}</div></div>`; };   /* c1039: 다음 등급까지 게이지 (합성 버튼 없음 · 자동) */")
rep("#outg .wr .wc{display:flex;gap:3px;margin-top:6px}",
    "#outg .wr .wc{display:flex;gap:3px;margin-top:6px}#outg .wr .wg{margin-top:8px}#outg .wr .wgb{height:10px;border-radius:5px;background:#121720;border:1px solid #2a3442;overflow:hidden}#outg .wr .wgb i{display:block;height:100%;border-radius:4px}#outg .wr .wgt{display:flex;justify-content:space-between;align-items:baseline;margin-top:5px;font:800 13px system-ui;color:#c9d2de}#outg .wr .wgt em{font-style:normal;font-weight:900}#outg .wr .wgt b{font:900 14px system-ui;color:#fff}#outg .wr .wgt small{font:800 11px system-ui;color:#8fa0b8}#outg .wr .wg.nw .wgb{animation:gcnw .9s ease-out}#outg .gcb .pull:disabled{filter:grayscale(1);opacity:.55}")
rep('<button class="pull" data-pull="1">', '<button class="pull" data-pull="1" ${!CH_GC_FREE && (CH_SV.gem || 0) < CH_GC_COST ? \'disabled\' : \'\'}>')

pathlib.Path('c1039_patch.py').write_text('C1039_R = ' + repr(R) + '\n')
print(len(R))
