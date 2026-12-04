import pathlib, re
s = pathlib.Path('c994.mjs').read_text()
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


# 무기 강화: 강화제 줄 · 무기 줄 오른쪽 끝에 돋보기 → 설명 창
sub("      const bar = `<div class=\"ehw\">", "<b>${have(k)}</b></span>`).join('')}</div>`;", "<b>${have(k)}</b></span>`).join('')}<button class=\"ehq\" data-ehq=\"h\">${ZM}</button></div>`;   /* c995: 돋보기 */")
sub("      const tabs = `<div class=\"eht\">", "${n ? '<i></i>' : ''}</button>`; }).join('')}</div>`;", "${n ? '<i></i>' : ''}</button>`; }).join('')}<button class=\"ehq\" data-ehq=\"w\">${ZM}</button></div>`;   /* c995: 돋보기 */")
sub("        (b) => { if (b.dataset.zm) { ehZoom(+b.dataset.zm); return; }", "(b) => { if (b.dataset.zm) {", "(b) => { if (b.dataset.ehq) { ehInfo(b.dataset.ehq); return; } if (b.dataset.zm) {")
rep("    const ehZoom = (i) => {", """    const ehInfo = (w) => {   /* c995: 강화제 · 무기 설명 — 탭하면 닫힘 */
      const x = document.createElement('div'); x.className = 'ezm';
      const L = w === 'h' ? ['강화제', `<div class="ehi">${CH_EU_TABS.map((k) => `<span>${chEnhImg(k, 26)}</span>`).join('')}</div><div class="li">· 판 안에서 건물 안의 상자를 부수면 얻습니다.</div><div class="li">· 뽑기를 통해 얻을 수 있습니다.</div>`]
        : ['무기', `<div class="ehi">${CH_EU_TABS.map((k) => `<span>${chWpnI(k, 28)}</span>`).join('')}</div><div class="li">· 전투에서 직접 사용하는 무기들을 등급업 시킬 수 있습니다.</div><div class="li">· 등급업 될 때마다 능력이 해금됩니다.</div>`];
      x.innerHTML = `<div class="bx" style="--c:#5fd38f"><div class="t"><b>${L[0]}</b></div>${L[1]}</div>`;
      x.onpointerdown = (e) => { e.stopPropagation(); x.remove(); }; ov.appendChild(x);
      if (x.animate) x.firstChild.animate([{ transform: 'scale(.85)', opacity: 0 }, { transform: 'scale(1)', opacity: 1 }], { duration: 160, easing: 'ease-out' });
    };
    const ehZoom = (i) => {""")
L = line('#outg .eht button i{')
rep(L, L + '\n/* c995: 강화제 · 무기 줄 돋보기 */\n'
  "#outg .ehw .ehq,#outg .eht button.ehq{flex:none;width:34px;min-width:34px;display:flex;align-items:center;justify-content:center;padding:0;border:0;border-radius:10px;background:#2a3442;color:#c9d1dc}"
  "#outg .eht button.ehq{background:#2a3442;border:0}#outg .eht button.ehq svg,#outg .ehw .ehq svg{width:17px!important;height:17px!important}"
  "#outg .ezm .ehi{display:flex;gap:6px;margin:2px 0 10px}#outg .ezm .ehi span{width:40px;height:40px;border-radius:10px;background:#11161e;border:1px solid #2a3442;display:flex;align-items:center;justify-content:center}"
  "#outg .ezm .li{font:700 14px/1.5 system-ui;color:#e8ecf2;padding:2px 0;word-break:keep-all}")
pathlib.Path('c995_patch.py').write_text('C995_R = ' + repr(R) + '\n')
print(len(R))
