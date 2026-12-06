import pathlib, re
s = pathlib.Path('c1082.mjs').read_text()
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

# c1083: 무기 강화 카드 — 열림 · 잠김 · 선택이 한눈에 갈리게
#   열림 = 등급 색 테두리 · 등급 색으로 물든 바탕 · 등급 이름이 등급 색 알약
#   잠김 = 어두운 바탕 · 회색 점선 테두리 · 내용은 흐린 회색 · 오른쪽 위에 '🔒 신화 등급에서 열림' (그 등급 색)
#   선택 = 초록 굵은 테두리 + 빛 (어느 등급 색과도 안 겹친다)
rep("#outg .eh2 .ehc.e2.sel{border-color:#5fd38f;background:#1c2a24;box-shadow:0 0 10px rgba(95,211,143,.3)}",
    "#outg .eh2 .ehc.e2.sel{border-color:#5fd38f;background:#1c2a24;box-shadow:0 0 10px rgba(95,211,143,.3)}"
    "#outg .eh2 .ehc.e2 .h{align-items:center}#outg .eh2 .ehc.e2 .n1 .gp{display:inline-flex;align-items:center;height:22px;padding:0 10px;border-radius:999px;font:900 13px system-ui;letter-spacing:1px}"
    "#outg .eh2 .ehc.e2.op{border-color:color-mix(in srgb,var(--gc) 60%,#2a3442);background:linear-gradient(140deg,color-mix(in srgb,var(--gc) 22%,#1e2530),#1e2530 60%)}"
    "#outg .eh2 .ehc.e2.op .gp{background:var(--gc);color:#0d1118;box-shadow:0 0 10px color-mix(in srgb,var(--gc) 55%,transparent)}"
    "#outg .eh2 .ehc.e2.op.sel{border:3px solid #5fd38f;padding:6px 10px 7px;background:linear-gradient(140deg,rgba(95,211,143,.26),#1a2620 60%);box-shadow:0 0 16px rgba(95,211,143,.5)}"
    "#outg .eh2 .ehc.e2.lk{opacity:1;background:#11151b;border:2px dashed #3a4350}"
    "#outg .eh2 .ehc.e2.lk .gp{color:#7b8696;box-shadow:inset 0 0 0 1.5px #444e5c}"
    "#outg .eh2 .ehc.e2.lk .bdy{opacity:.36;filter:grayscale(1)}"
    "#outg .eh2 .ehc.e2 .lkp{display:inline-flex;align-items:center;gap:4px;height:22px;padding:0 10px;border-radius:999px;background:#0a0d12;border:1.5px solid color-mix(in srgb,var(--gc) 65%,#3a4350);color:var(--gc);font:900 12px system-ui;white-space:nowrap}#outg .eh2 .ehc.e2 .lkp svg{display:block;flex:none}")
LK = '<svg viewBox="0 0 24 24" width="12" height="12"><rect x="4.5" y="10.5" width="15" height="11" rx="2.5" fill="currentColor"/><path d="M8 10.5V8a4 4 0 0 1 8 0v2.5" fill="none" stroke="currentColor" stroke-width="2.8"/></svg>'
rep("""if (!chEuOpen(ehSel, i)) { return `<div class="ehc e2 lk"><div class="h"><div class="n1" style="color:${UG.col}">${UG.nm}<button class="zm" data-zm="${i}">${ZM}</button></div><div class="lv lkg">🔒</div></div><div class="dd">${T.ds}</div><div class="de"><div><span>처음</span>${T.v(1)}</div><div><span>최대</span>${T.v(10)}</div></div></div>`; }   /* c843: 잠김 */""",
    """if (!chEuOpen(ehSel, i)) { return `<div class="ehc e2 lk" style="--gc:${UG.col}"><div class="h"><div class="n1"><b class="gp">${UG.nm}</b><button class="zm" data-zm="${i}">${ZM}</button></div><div class="lkp">""" + LK + """${UG.nm} 등급에서 열림</div></div><div class="bdy"><div class="dd">${T.ds}</div><div class="de"><div><span>처음</span>${T.v(1)}</div><div><span>최대</span>${T.v(10)}</div></div></div></div>`; }   /* c843: 잠김 · c1083: 회색 + 여는 등급 */""")
rep("""return `<div class="ehc e2${pop === u.id ? ' pop' : ''}${ehU === u.id ? ' sel' : ''}" data-u="${u.id}"><div class="h"><div class="n1" style="color:${UG.col}">${UG.nm}<button class="zm" data-zm="${i}">${ZM}</button></div>""",
    """return `<div class="ehc e2 op${pop === u.id ? ' pop' : ''}${ehU === u.id ? ' sel' : ''}" data-u="${u.id}" style="--gc:${UG.col}"><div class="h"><div class="n1"><b class="gp">${UG.nm}</b><button class="zm" data-zm="${i}">${ZM}</button></div>""")

pathlib.Path('c1083_patch.py').write_text('C1083_R = ' + repr(R) + '\n')
print(len(R))
