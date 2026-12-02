import pathlib, re
s = pathlib.Path('c848.mjs').read_text()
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


# ══ c849: 무기 강화 — 카드마다 있던 강화 버튼 없앰 · 카드를 눌러 고르고 맨 아래 붙박이 강화 버튼 하나로 강화 ══
rep("    let ehSel = 'cash';", "    let ehU = null;   /* c849: 무기 강화 — 고른 능력치 */\n    let ehSel = 'cash';")
sub("const card = (u, i) => { const L = chEu(u.id)", "const card = (u, i) => {", "const card = (u, i) => { if (chEuOpen(ehSel, i) && !ehU) ehU = u.id;")
sub("return `<div class=\"ehc e2${pop === u.id ? ' pop' : ''}\" data-u=", "${pop === u.id ? ' pop' : ''}", "${pop === u.id ? ' pop' : ''}${ehU === u.id ? ' sel' : ''}")
rep("""          (mx ? `<div class="mxb">MAX</div>` : `<button class="up" data-eu="${u.id}" ${have(ehSel) >= c ? '' : 'disabled'}>강화 · ${chEnhImg(ehSel, 20)} ${c}</button>`) + `</div>`; };""",
    """          `</div>`; };""")
rep("""      openSheet(`<div class="eh2"><div class="cs">${head}${CH_EU[ehSel].map(card).join('')}</div><div class="bt2">${bar}${tabs}</div></div>`,""",
    """      if (ehU && !CH_EU[ehSel].some((u, i) => u.id === ehU && chEuOpen(ehSel, i))) ehU = null;   /* c849: 다른 무기로 바꾸면 그 무기의 첫 능력치 */
      const cards = CH_EU[ehSel].map(card).join(''), uL = ehU ? chEu(ehU) : 0, uC = chEuCost(uL);
      const upb = !ehU ? `<button class="up1" disabled>강화</button>` : uL >= 10 ? `<button class="up1" disabled>MAX</button>` :
        `<button class="up1" data-eu="${ehU}" ${have(ehSel) >= uC ? '' : 'disabled'}>강화 · ${chEnhImg(ehSel, 22)} ${uC}</button>`;
      openSheet(`<div class="eh2"><div class="cs">${head}${cards}</div><div class="bt2">${bar}${tabs}${upb}</div></div>`,""")
# 카드 누르면 고르기 (버튼이 아니라 openSheet 손잡이가 못 받는다 — 따로 붙임)
rep("""      if (pop && sheet) {   // 강화 연출 — 방금 찬 칸이 톡 · 단계 숫자가 팡 · 가진 강화제 숫자가 깜빡""",
    """      if (sheet) sheet.querySelectorAll('.ehc.e2[data-u]').forEach((cd) => { cd.onclick = () => { if (ehU === cd.dataset.u) return; ehU = cd.dataset.u; const sc = sheet.querySelector('.eh2 .cs'), t = sc ? sc.scrollTop : 0; ehSheet(); const s2 = sheet && sheet.querySelector('.eh2 .cs'); if (s2) s2.scrollTop = t; }; });   /* c849 */
      if (pop && sheet) {   // 강화 연출 — 방금 찬 칸이 톡 · 단계 숫자가 팡 · 가진 강화제 숫자가 깜빡""")
# 강화 후에도 스크롤 자리 유지
sub("CH_SV.enh[ehSel] = have(ehSel) - c; CH_SV.eu[id] = L + 1;", "ehSheet(id); });", "{ const sc = sheet && sheet.querySelector('.eh2 .cs'), t = sc ? sc.scrollTop : 0; ehSheet(id); const s2 = sheet && sheet.querySelector('.eh2 .cs'); if (s2) s2.scrollTop = t; } });")
CSS = r'''#outg .eh2 .ehc.e2[data-u]{cursor:pointer;transition:border-color .12s}#outg .eh2 .ehc.e2.sel{border-color:#5fd38f;background:#1c2a24;box-shadow:0 0 10px rgba(95,211,143,.3)}#outg .eh2 .ehc.e2{margin-bottom:0}#outg .eh2 .bt2 .eht{margin:0 0 7px}#outg .eh2 .up1{display:flex;align-items:center;justify-content:center;gap:6px;width:100%;height:50px;border:0;border-radius:14px;background:linear-gradient(#3fcf8e,#16935a);box-shadow:0 3px 0 #0b5a35;font:900 18px system-ui;color:#fff}#outg .eh2 .up1:disabled{background:#3a4250;box-shadow:none;color:#8a93a3}
'''
rep("#outg .gmw b{color:#9cf0ff}", "#outg .gmw b{color:#9cf0ff}" + CSS)
pathlib.Path('c849_patch.py').write_text('C849_R = ' + repr(R) + '\n')
print(len(R))
