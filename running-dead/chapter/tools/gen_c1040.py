import pathlib, re
s = pathlib.Path('c1039.mjs').read_text()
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

# c1040: 무기 등급 = 합성 (일반 10 → 고급 · 고급 8 → 전설 · 전설 3 → 신화 · 신화 2 → 초월) — 모이면 자동 합성
_L = pathlib.Path('c1039.mjs').read_text().split('\n')
_i = next(i for i, l in enumerate(_L) if l.startswith('  const CH_WC_T = [0, 10, 85, 240, 440];'))
assert _L[_i + 1].startswith('  const chWc = (k) =>') and _L[_i + 2].startswith('  const chWpGr = (k) =>')
rep('\n'.join(_L[_i:_i + 3]),
    "  const CH_MG = [10, 8, 3, 2];   /* c1040: 합성 장수 — 일반 10 → 고급 · 고급 8 → 전설 · 전설 3 → 신화 · 신화 2 → 초월 (뽑기 5장 · 보석 10 · 약 30스테이지에 초월) */\n"
    "  const chWpMg = (a) => { for (let g = 0; g < 4; g++) while (a[g] >= CH_MG[g]) { a[g] -= CH_MG[g]; a[g + 1]++; } return a; };   /* c1040: 자동 합성 */\n"
    "  const chWpS = (k) => { CH_SV.wp = CH_SV.wp || {};\n"
    "    if (!CH_SV.mg40) { CH_SV.mg40 = 1; const T = [0, 10, 85, 240, 440], V = [1, 10, 80, 240, 480];   /* c1040: c1039 누적 카드 → 장수 (등급은 그대로 지킨다) */\n"
    "      for (const [q, c0] of Object.entries(CH_SV.wc || {})) { let g = 0; for (let i = 4; i >= 1; i--) if (c0 >= T[i]) { g = i; break; } const a = [0, 0, 0, 0, 0]; if (g) a[g] = 1; let r = c0 - T[g]; for (let i = 3; i >= 0; i--) { const n = Math.floor(r / V[i]); a[i] += n; r -= n * V[i]; } CH_SV.wp[q] = a; }\n"
    "      delete CH_SV.wc; for (const q of Object.keys(CH_SV.wp)) chWpMg(CH_SV.wp[q] = (CH_SV.wp[q] || []).concat([0, 0, 0, 0, 0]).slice(0, 5)); }\n"
    "    return CH_SV.wp[k] || (CH_SV.wp[k] = [0, 0, 0, 0, 0]); };\n"
    "  const chWpPut = (k, g) => { const a = chWpS(k); a[g]++; chWpMg(a); };\n"
    "  const chWpGr = (k) => { const a = chWpS(k); for (let i = 4; i >= 1; i--) if (a[i] > 0) return i; return 0; };   /* c1040 */   // 가진 것 중 가장 높은 등급 (일반은 늘 있음)")
_j = next(i for i, l in enumerate(_L) if l.startswith('          `${(() => { const c = chWc(k), mx = gr >= 4'))
_old = _L[_j] + '\n' + _L[_j + 1]
assert 'c1039: 다음 등급까지 게이지' in _L[_j + 1]
rep(_old,
    "          `${(() => { const a = chWpS(k), mx = gr >= 4, N = CH_GR[Math.min(4, gr + 1)], need = CH_MG[Math.min(3, gr)], have = a[gr], pc = mx ? 100 : Math.max(0, Math.min(100, have / need * 100)), hot = nw && nw.some(([q]) => q === k), low = a.slice(0, gr).map((n, i) => n ? `<span style=\"color:${CH_GR[i].col}\">${CH_GR[i].nm} ${n}/${CH_MG[i]}</span>` : '').filter(Boolean).join(' · ');\n"
    "            return `<div class=\"wg${hot ? ' nw' : ''}\"><div class=\"wgb\"><i style=\"width:${pc.toFixed(1)}%;background:${mx ? CH_GR[4].col : CH_GR[gr].col}\"></i></div><div class=\"wgt\">${mx ? `<span>최고 등급</span><b>초월 ${have}</b>` : `<span><em style=\"color:${N.col}\">${N.nm}</em>까지 <em style=\"color:${CH_GR[gr].col}\">${CH_GR[gr].nm}</em></span><b>${have}<small>/${need}</small></b>`}</div>${low ? `<div class=\"wgl\">${low}</div>` : ''}</div>`; })()}</div></div>`; };   /* c1040: 그 등급 카드 장수 / 합성 장수 · 아래 등급 남은 장수 */")
rep("chWc(k); CH_SV.wc[k] = (CH_SV.wc[k] || 0) + (gr ? CH_WC_T[gr] : 1); got.push([k, gr]);   /* c1039: 고급 카드 = 10장 · 전설 카드 = 85장 */",
    "chWpPut(k, gr); got.push([k, gr]);   /* c1040: 뽑은 등급 카드 1장 + 자동 합성 */")
rep("#outg .wr .wg.nw .wgb{animation:gcnw .9s ease-out}", "#outg .wr .wg.nw .wgb{animation:gcnw .9s ease-out}#outg .wr .wgl{margin-top:4px;font:800 11px system-ui;color:#8fa0b8}")

rep("CH_GC_P = [99.45, 0.5, 0.05, 0, 0] /* c860: 고급 0.5 · 전설 0.05 */", "CH_GC_P = [99.5, 0.5, 0, 0, 0] /* c1040: 전설 이상은 합성으로만 */ /* c860: 고급 0.5 · 전설 0.05 */")

pathlib.Path('c1040_patch.py').write_text('C1040_R = ' + repr(R) + '\n')
print(len(R))
