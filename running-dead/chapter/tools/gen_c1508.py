import pathlib
s = pathlib.Path('c1507.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# ── 1. 클리어 보상 — 처음부터 떠 있지 않고, 보상 하나씩 0.25초 간격으로 팡 튀어나와서 각 탭으로 꽂힌다 (종류마다 아이콘 하나 · 더 크게)
rep("const K = r.k === 'chr' ? 1 : r.k === 'genes' ? 5 : r.k === 'gem' ? (r.n >= 100 ? 6 : r.n >= 60 ? 5 : 4) : Math.max(1, Math.min(r.k === 'cat' || r.k === 'en' ? 3 : r.k === 'tp' ? 4 : 5, r.n)); for (let j = 0; j < K; j++) L.push({ r, j, dst, first: j === 0 }); }",
    "L.push({ r, j: 0, dst, first: true }); }   /* c1508: 종류마다 하나 (전: 유전자 5 · 보석 4~6 … 한꺼번에) */")
rep("const T1 = 300, HOLD = 240, GAP = 62, T2 = 460, slot = new Map(), a0 = Math.random() * Math.PI * 2;",
    "const T1 = 260, HOLD = 240, GAP = 250 /* c1508: 0.25초마다 하나씩 */, T2 = 480, slot = new Map(), a0 = Math.random() * Math.PI * 2;\n"
    "      if (rw.some((r) => r.k === 'chr')) dotSet('.bt .chb', false);   /* c1508: 캐릭터 빨간 점은 캐릭터가 꽂힐 때 켜진다 */")
rep("gvBump(dst); gvRing(C[0], C[1], big ? 96 : 50, col);",
    "gvBump(dst); if (big) dotSet('.bt .chb', chChars().some((c) => c.nw)); gvRing(C[0], C[1], big ? 96 : 50, col);")
rep("      L.forEach((q, i) => { const big = q.r.k === 'chr', w = big ? 66 : 34, ang",
    "      L.forEach((q, i) => setTimeout(() => { if (!from.isConnected && !ov.isConnected) return; const big = q.r.k === 'chr', w = big ? 84 : 48, ang")
rep("const T = T1 + HOLD + i * GAP + T2, o1 = T1 / T, o2 = (T1 + 110) / T, o3 = (T1 + HOLD + i * GAP) / T, f = gvFx('ic', x0 - w / 2, y0 - w / 2, `<div class=\"cfi\">${ICO(q.r, q.j, 34)}</div>`), g = f.firstChild;",
    "const T = T1 + HOLD + T2, o1 = T1 / T, o2 = (T1 + 110) / T, o3 = (T1 + HOLD) / T, f = gvFx('ic', x0 - w / 2, y0 - w / 2, `<div class=\"cfi\">${ICO(q.r, q.j, big ? 43 : 46)}</div>`), g = f.firstChild;   /* c1508: 하나씩 따로 — 튀어나와서 잠깐 떠 있다가 바로 탭으로 */\n"
    "        gvStars(x0, y0, 5, 40, [COL[q.r.k], '#fff']);   // 튀어나올 때 팡")
rep("{ duration: T, fill: 'both' }), f, () => land(q)); });   // 가로",
    "{ duration: T, fill: 'both' }), f, () => land(q)); }, i * GAP));   // 가로")
rep("return T1 + HOLD + (N - 1) * GAP + T2 + 120; };",
    "return (N - 1) * GAP + T1 + HOLD + T2 + 120; };")

# ── 2. 새 캐릭터 — 아래 캐릭터 탭 빨간 점 · 캐릭터 창에 NEW (창을 열면 표시를 지운다)
rep("const chCharAdd = (g) => { CH_SV.chN = (CH_SV.chN || 0) + 1; const c = { id: CH_SV.chN, g: [g] };",
    "const chCharAdd = (g) => { CH_SV.chN = (CH_SV.chN || 0) + 1; const c = { id: CH_SV.chN, g: [g], nw: 1 /* c1508: 새로 얻음 */ };")
rep("<span class=\"i\">${chFig(chCharUse() ? chCharUse().g : [], 24)}</span>캐릭터</button>",
    "<span class=\"i\">${chFig(chCharUse() ? chCharUse().g : [], 24)}</span>캐릭터${chChars().some((c) => c.nw) /* c1508 */ ? `<span class=\"bd2 dot\"></span>` : ''}</button>")
rep("dotSet('.sbt [data-sb=\"eqs\"]', w); };",
    "dotSet('.sbt [data-sb=\"eqs\"]', w); dotSet('.bt .chb', chChars().some((c) => c.nw)) /* c1508 */; };")
rep("let chrSel = null, chrFz = false, chrMat = null, chrCat = 0, chrPv = null;",
    "let chrSel = null, chrFz = false, chrMat = null, chrCat = 0, chrPv = null, chrNw = new Set() /* c1508: 이번에 연 캐릭터 창에서 NEW로 보여 줄 것 */;")
rep("if (mode === 'chr') { chrFz = false; chrSel = null; chrPv = null; chrSheet(); }",
    "if (mode === 'chr') { chrFz = false; chrSel = null; chrPv = null; chrNw = new Set(chChars().filter((c) => c.nw).map((c) => c.id)); if (chrNw.size) { for (const c of chChars()) delete c.nw; chSave(); tabDots(); } chrSheet(); }   /* c1508: 열면 빨간 점은 꺼지고, 이번 창에선 NEW */")
rep("${x.length > 1 ? `<span class=\"gn\">×${x.length}</span>` : ''}${chFig(x[0].g, 62)}",
    "${x.some((c) => chrNw.has(c.id)) ? `<span class=\"cnw\">NEW</span>` : ''}${x.length > 1 ? `<span class=\"gn\">×${x.length}</span>` : ''}${chFig(x[0].g, 62)}")
rep(".chc .gn{position:absolute;right:5px;top:4px;",
    ".chc .cnw~.gn{top:22px}.chc .cnw{position:absolute;right:4px;top:4px;font:900 10px system-ui,sans-serif;color:#fff;background:#ff3b5c;border-radius:7px;padding:1px 5px;z-index:1}.chc .gn{position:absolute;right:5px;top:4px;")

# ── 3. 결과창 '무기 강화제' — 글자는 가로 한 줄 · 아이콘이 넘치면 두 줄로 오른쪽 정렬
rep("<span style=\"flex:1;font:800 14px system-ui\">무기 강화제</span><span style=\"display:flex;align-items:center;gap:8px;font:900 14px system-ui\">",
    "<span style=\"flex:none;white-space:nowrap;font:800 14px system-ui\">무기 강화제</span><span style=\"flex:1;min-width:0;display:flex;flex-wrap:wrap;justify-content:flex-end;align-items:center;gap:4px 9px;font:900 14px system-ui\">")

# ── 4. 특성 비용 — 5부터, 늘어나는 폭이 매번 1씩 커진다 (5 · 7 · 10 · 14 · 19 …) — 전: 6 · 7 · 8 …
rep("const chTrCost = (lv) => 6 + lv", "const chTrCost = (lv) => 5 + lv * (lv + 3) / 2 /* c1508: 5 · 7 · 10 · 14 · 19 … (전: 6 + lv) */")

pathlib.Path('c1508_patch.py').write_text('C1508_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
