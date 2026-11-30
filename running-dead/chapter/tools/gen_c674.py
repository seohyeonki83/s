import pathlib, re
s = pathlib.Path('c673.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):                              # 그 글이 든 줄 전체 (한 줄뿐이어야 한다)
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor))
    i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def subs(anchor, pairs):
    L = line(anchor); N = L
    for x, y in pairs:
        assert N.count(x) == 1, (anchor[:60], x[:80], N.count(x)); N = N.replace(x, y)
    rep(L, N)
def sub(anchor, x, y): subs(anchor, [(x, y)])
def cut(a, z):
    assert s.count(a) == 1 and s.count(z) == 1, (a[:60], s.count(a), z[:60], s.count(z))
    i = s.index(a); j = s.index(z); assert i < j; return s[i:j]

# ══ c674-1: 강화제 박스 — 표식(아이콘) 없음 · 크기 3분의 2 · 체력: 대자리 = 보물상자의 3분의 2, 중자리 = 3분의 1 ══
OLD_DRAW = cut("  const chEbDraw = (k, big) => (g, w, h) => {  // 강화제 박스 — 뚜껑 달린 단단한 상자.", "  const CH_PROP = {\n")
rep(OLD_DRAW,
    "  const chEbDraw = (k, big) => (g, w, h) => {  // 강화제 박스 — 뚜껑 달린 단단한 상자. 모양은 다섯 종류가 같고 색만 다르다 (c674: 가운데 표식 없음)\n"
    "    const [c0, c1, c2] = CH_ENH[k].box, lid = Math.round(h * 0.27), top = 7, by = top + lid - 3, bh = h - by - 7, sx = Math.round(w * 0.21), sw = big ? 12 : 9, sh = Math.round(bh * 0.2);\n"
    "    chBx(g, 9, by, w - 18, bh, c0);                                             // 몸통\n"
    "    chFl(g, 9, by + bh - sh, w - 18, sh, 'rgba(0, 0, 0, 0.22)');                // 아래 그늘\n"
    "    for (const x of [sx, w - sx]) { chFl(g, x - sw / 2, by, sw, bh, 'rgba(0, 0, 0, 0.3)'); chFl(g, x - sw / 4, by + 3, sw / 2, bh - 6, 'rgba(255, 255, 255, 0.16)'); }   // 띠 둘\n"
    "    chBx(g, 5, top, w - 10, lid, c1);                                           // 뚜껑\n"
    "    chFl(g, 5, top, w - 10, Math.max(4, Math.round(lid * 0.24)), c2);           // 뚜껑 윗면 빛\n"
    "    for (const x of [sx, w - sx]) { chFl(g, x - sw * 0.55, top + lid - sw * 0.8, sw * 1.1, sw * 1.5, '#12161c'); chFl(g, x - sw * 0.32, top + lid - sw * 0.55, sw * 0.64, sw, '#d9dde3'); }   // 걸쇠\n"
    "  };\n")
rep("    CH_PROP['ebM_' + k] = { r: 0.56, w: 1.25, h: 1.1, hits: 3.75, f: 1.2, bits: 'eb_' + k, px: [160, 140], draw: chEbDraw(k, false) };",
    "    CH_PROP['ebM_' + k] = { r: 0.37, w: 0.83, h: 0.73, hits: 3.75 / 3, f: 0.9, bits: 'eb_' + k, px: [106, 94], draw: chEbDraw(k, false) };   /* c674: 크기 3분의 2 · 체력 = 보물상자의 3분의 1 */")
rep("    CH_PROP['ebL_' + k] = { r: 0.8, w: 1.8, h: 1.55, hits: 3.75, f: 2, bits: 'eb_' + k, px: [230, 198], draw: chEbDraw(k, true) };",
    "    CH_PROP['ebL_' + k] = { r: 0.53, w: 1.2, h: 1.03, hits: 3.75 * 2 / 3, f: 1.5, bits: 'eb_' + k, px: [154, 132], draw: chEbDraw(k, true) };   /* c674: 크기 3분의 2 · 체력 = 보물상자의 3분의 2 */")
# 자리 — 크기를 줄이지 않는다. 자리가 없으면 보통 사물을 빼고 놓는다 (그래도 안 되면 그때만 중자리로)
sub("while (T.bxPlan && T.bxPlan.length) { const q = T.bxPlan[0], ty = (q.big ? 'ebL_' : 'ebM_') + q.k;",
    "{ if (q.big && S.parent) { q.big = false; continue; }   /* 방에도 대자리가 안 들어가면 중자리로 */ break; }",
    "break;   /* c674: 크기는 안 줄인다 — 못 놓은 박스는 chEbForce가 보통 사물을 빼고 놓는다 */")
L_F1 = line("while (B.bxPlan.length) { const q = B.bxPlan[0]; q.big = false; const ty = 'ebM_' + q.k, r = CH_PROP[ty].r; let best = null, bg = -Infinity;")
rep(L_F1, "    while (B.bxPlan.length) { const q = B.bxPlan[0]; let ty = (q.big ? 'ebL_' : 'ebM_') + q.k, r = CH_PROP[ty].r, best = null, bg = -Infinity;   /* c674: 제 크기 그대로 (대자리가 정말 안 들어갈 때만 아래에서 중자리로) */")
rep("      if (!best || bg < 0) break;\n", "      if ((!best || bg < 0) && q.big) { q.big = false; continue; }   /* 방 · 문 앞 · 금고에 걸려 대자리 자리가 아예 없으면 중자리로 한 번 더 */\n      if (!best || bg < 0) break;\n")
sub("function chEbForce(B) {                      // 자리를 못 잡은 박스 (좁은 건물)", "가장 떨어진 자리에 중자리로 놓고, 겹치는 보통 사물은 뺀다", "가장 떨어진 자리에 놓고, 겹치는 보통 사물은 뺀다")

# ══ c674-2: 수송차 — 지붕 표식(아이콘) 없음 (물음표가 뜨니까). 그 자리에는 지붕 해치만 ══
sub("g.beginPath(); g.arc(96, 64, 31, 0, Math.PI * 2); g.fillStyle = '#12161c'; g.fill(); g.beginPath(); g.arc(96, 64, 26, 0, Math.PI * 2); g.fillStyle = '#f6f7f9'; g.fill(); chEnhPic(g, k, 96, 64, 19, true);",
    "g.beginPath(); g.arc(96, 64, 31, 0, Math.PI * 2); g.fillStyle = '#12161c'; g.fill(); g.beginPath(); g.arc(96, 64, 26, 0, Math.PI * 2); g.fillStyle = '#f6f7f9'; g.fill(); chEnhPic(g, k, 96, 64, 19, true);",
    "g.strokeStyle = dk ? 'rgba(255, 255, 255, 0.22)' : 'rgba(0, 0, 0, 0.38)'; g.lineWidth = 3; g.strokeRect(62, 40, 68, 48); g.beginPath(); g.moveTo(96, 40); g.lineTo(96, 88); g.stroke();   /* c674: 표식 대신 지붕 해치 */")

# ══ c674-3: 강화제 탭 — 무기 탭 · 머리에는 무기 아이콘 (강화제 그림은 재화 자리에만: 보유량 · 비용) ══
IC5 = {}
for k in ['taser', 'cash', 'awaken', 'mutate', 'bomb']:
    L = line("    " + k + ": svgI('<")
    m = re.match(r"^    " + k + r": svgI\('(.*?)'\),(.*)$", L); assert m, L[:80]
    IC5[k] = m.group(1); rep(L, "    " + k + ": svgI(CH_WPN_SVG." + k + ")," + m.group(2))
TOP = ("  const CH_WPN_SVG = {                        // c674: 무기 5종 아이콘 (24 × 24 SVG 속) — 아웃게임 강화제 탭도 쓰려고 앞으로 옮겼다 (판 안 아이콘 IC도 이걸 쓴다)\n" +
       "".join("    " + k + ": '" + v + "',\n" for k, v in IC5.items()) +
       "  };\n"
       "  const chWpnI = (k, px) => { let b = CH_WPN_SVG[k]; if (k === 'taser' && !chEu('taser_dur')) b = b.split('#ffd23a').join('#f2f6fb');   /* 테이저 — 지속력을 찍기 전에는 흰색 */ return `<svg viewBox=\"0 0 24 24\" width=\"${px}\" height=\"${px}\" style=\"display:block;flex:none\">${b}</svg>`; };\n")
rep("  const CH_EU_TABS = ['cash', 'taser', 'bomb', 'awaken', 'mutate'];", TOP + "  const CH_EU_TABS = ['cash', 'taser', 'bomb', 'awaken', 'mutate'];")
sub("const tabs = `<div class=\"eht\">${CH_EU_TABS.map((k) => {", "data-ehw=\"${k}\">${chEnhImg(k, 26)}<span>${CH_ENH[k].wp}</span>", "data-ehw=\"${k}\">${chWpnI(k, 28)}<span>${CH_ENH[k].wp}</span>")
sub("`<div class=\"ehn\">${chEnhImg(ehSel, 18)}<span>${CH_ENH[ehSel].nm} <b>${have(ehSel)}</b>개 · ${CH_ENH[ehSel].wp} 강화에 씁니다</span></div>` + CH_EU[ehSel].map(card).join(''),",
    "`<div class=\"ehn\">${chEnhImg(ehSel, 18)}<span>${CH_ENH[ehSel].nm} <b>${have(ehSel)}</b>개 · ${CH_ENH[ehSel].wp} 강화에 씁니다</span></div>`",
    "`<div class=\"ehh\"><div class=\"ic\">${chWpnI(ehSel, 36)}</div><div><div class=\"n1\">${CH_ENH[ehSel].wp}</div><div class=\"n2\">${chEnhImg(ehSel, 16)}<span>${CH_ENH[ehSel].nm} <b>${have(ehSel)}</b>개 보유</span></div></div></div>`   /* c674: 머리 = 무기 아이콘 · 그 아래 가진 재화 */")
rep("#outg .ehn{display:flex;align-items:center;gap:5px;font:800 12px system-ui;color:#9aa6b8;margin:0 0 8px}#outg .ehn b{color:#fff}",
    "#outg .ehh{display:flex;align-items:center;gap:12px;margin:2px 0 10px}#outg .ehh .ic{width:54px;height:54px;border-radius:14px;background:#11161e;border:2px solid #2f6b4c;display:flex;align-items:center;justify-content:center;flex:none}#outg .ehh .n1{font-weight:900;font-size:19px}#outg .ehh .n2{display:flex;align-items:center;gap:5px;font:800 12px system-ui;color:#9aa6b8;margin-top:4px}#outg .ehh .n2 b{color:#fff}#outg .ehw::before{content:'보유';flex:none;align-self:center;font:800 11px system-ui;color:#8fa0b8;margin-right:1px}")
pathlib.Path('c674_patch.py').write_text('C674_R = ' + repr(R) + '\n')
print(len(R))
