import pathlib, re
s = pathlib.Path('c852.mjs').read_text()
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


# ══ c853: 무기 강화 카드마다 돋보기 (등급 옆 · 칸 높이 그대로) — 누르면 1 ~ 10단계 값 목록 팝업 ══
rep("""<div class="ehc e2 lk"><div class="h"><div class="n1" style="color:${UG.col}">${UG.nm}</div>""",
    """<div class="ehc e2 lk"><div class="h"><div class="n1" style="color:${UG.col}">${UG.nm}<button class="zm" data-zm="${i}">${ZM}</button></div>""")
rep("""data-u="${u.id}"><div class="h"><div class="n1" style="color:${UG.col}">${UG.nm}</div>""",
    """data-u="${u.id}"><div class="h"><div class="n1" style="color:${UG.col}">${UG.nm}<button class="zm" data-zm="${i}">${ZM}</button></div>""")
rep("    const ehSheet = (pop) => {   // c693",
    r'''    const ZM = '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5 21 21"/></svg>';   /* c853: 돋보기 */
    const ehZoom = (i) => {   /* c853: 그 능력치의 1 ~ 10단계 값 목록 — 지금 단계 표시 · 탭하면 닫힘 */
      const u = CH_EU[ehSel][i], T = CH_EU2[ehSel][i], G = CH_GR[i + 1], L = chEuOpen(ehSel, i) ? chEu(u.id) : 0;
      const x = document.createElement('div'); x.className = 'ezm';
      x.innerHTML = `<div class="bx" style="--c:${G.col}"><div class="t"><b>${G.nm}</b>${T.ds}</div>${Array.from({ length: 10 }, (_, j) => `<div class="r${j + 1 === L ? ' on' : ''}${j + 1 < L ? ' dn' : ''}"><span>${j + 1}단계</span>${T.v(j + 1)}</div>`).join('')}</div>`;
      x.onpointerdown = (e) => { e.stopPropagation(); x.remove(); }; ov.appendChild(x);
      if (x.animate) x.firstChild.animate([{ transform: 'scale(.85)', opacity: 0 }, { transform: 'scale(1)', opacity: 1 }], { duration: 160, easing: 'ease-out' });
    };
    const ehSheet = (pop) => {   // c693''')
sub("(b) => { if (b.dataset.ehw) { ehSel = b.dataset.ehw; ehSheet(); return; }", "(b) => { if (b.dataset.ehw)", "(b) => { if (b.dataset.zm) { ehZoom(+b.dataset.zm); return; } if (b.dataset.ehw)")
sub("if (sheet) sheet.querySelectorAll('.ehc.e2[data-u]')", "cd.onclick = () => { if (ehU === cd.dataset.u) return;", "cd.onclick = (e) => { if (e.target.closest('.zm') || ehU === cd.dataset.u) return;")
CSS = r'''#outg .eh2 .ehc .n1{display:flex;align-items:center}#outg .eh2 .ehc .zm{display:inline-flex;align-items:center;justify-content:center;width:24px;height:20px;margin:-4px 0 -4px 6px;padding:0;border:0;border-radius:7px;background:#2a3442;color:#c9d1dc}#outg .eh2 .ehc.lk .zm{opacity:1}
#outg .ezm{position:absolute;inset:0;z-index:60;background:rgba(5,7,10,.72);display:flex;align-items:center;justify-content:center;touch-action:none}#outg .ezm .bx{width:min(330px,86%);background:#1e2530;border:2px solid var(--c);border-radius:16px;padding:12px 14px 10px;box-shadow:0 0 18px color-mix(in srgb,var(--c) 40%,transparent)}#outg .ezm .t{font:800 13px system-ui;color:#d9e1ec;margin-bottom:8px;line-height:1.4}#outg .ezm .t b{color:var(--c);font:900 15px system-ui;margin-right:6px}#outg .ezm .r{display:flex;gap:10px;padding:5px 8px;border-radius:8px;font:700 13px system-ui;color:#d9e1ec}#outg .ezm .r:nth-child(odd){background:#161c25}#outg .ezm .r span{flex:none;width:42px;color:#8fa0b8;font-weight:900}#outg .ezm .r.dn{color:#7f8a99}#outg .ezm .r.on{background:#1c3328;color:#fff;box-shadow:inset 0 0 0 1.5px #5fd38f}#outg .ezm .r.on span{color:#5fd38f}
'''
rep("#outg .gmw b{color:#9cf0ff}", "#outg .gmw b{color:#9cf0ff}" + CSS)
pathlib.Path('c853_patch.py').write_text('C853_R = ' + repr(R) + '\n')
print(len(R))
