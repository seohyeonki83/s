import pathlib, re
s = pathlib.Path('c999.mjs').read_text()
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


# 성장 화면: 제목 — 위 '특성' · 아래 '성장' (아래는 위와 선으로 나눈다)
rep('openSheet(`<div class="gs">${gsH.t[0]}<div class="gsu">${gsH.u[0]}</div></div>`', 'openSheet(`<div class="gs"><div class="gsl">특성</div>${gsH.t[0]}<div class="gsu"><div class="gsl">성장</div>${gsH.u[0]}</div></div>`')   # c1000
L = line('#outg .gs .tr2 .tl{margin-top:auto;margin-bottom:0}')
rep(L, L + '\n/* c1000: 특성 · 성장 제목 — 가운데 · 크게 · 양옆 선 */\n#outg .gs .gsl{font:900 17px/1 system-ui;color:#e8ecf2;letter-spacing:1px;margin:0 0 8px;display:flex;align-items:center;gap:10px}#outg .gs .gsl::before,#outg .gs .gsl::after{content:"";flex:1;height:2px;border-radius:1px;background:linear-gradient(90deg,transparent,#c79bff)}#outg .gs .gsl::after{background:linear-gradient(90deg,#c79bff,transparent)}#outg .gs .gsu>.gsl::before{background:linear-gradient(90deg,transparent,#4fc3f7)}#outg .gs .gsu>.gsl::after{background:linear-gradient(90deg,#4fc3f7,transparent)}#outg .gs .gsu{margin-top:6px;padding-top:0;border-top:0}#outg .bd.full .sh:has(.gs){padding-top:calc(58px + env(safe-area-inset-top,0px))}')

# 특성도 성장처럼: 줄마다 오른쪽 강화 버튼 (그 특성 비용) · 큰 강화 버튼 없앰 · 줄을 누르면 위 설명이 그 특성으로
subs("      const row = (d) => { const l = chTrait(d.k)", [
  ('return `<button class="tt${', 'return `<div class="tt${'),
  ("${g30(l)}</span></button>`; };", "${g30(l)}</span>${l >= CH_TR_MAX ? `<button class=\"ub tub mxl\" disabled>MAX</button>` : `<button class=\"ub tub\" data-tr=\"${d.k}\" ${tp < chTrCost(l) ? 'disabled' : ''}>+ ${CH_TP_I(14)}${chTrCost(l)}</button>`}</div>`; };   /* c1000: 줄마다 강화 버튼 */")])
rep("(mx ? `<button class=\"up\" disabled>MAX</button>` : `<button class=\"up\" data-tr=\"${D.k}\" ${tp < c ? 'disabled' : ''}>강화 · ${CH_TP_I(18)} ${c}</button>`)", "''   /* c1000: 큰 강화 버튼 없앰 — 줄마다 버튼 */")
rep("const k = b.dataset.tr; if (!k) return; const l = chTrait(k); if (l >= CH_TR_MAX || chTpLeft() < chTrCost(l)) return;", "const k = b.dataset.tr; if (!k) return; const l = chTrait(k); if (l >= CH_TR_MAX || chTpLeft() < chTrCost(l)) return; trSel = k;   /* c1000: 올린 특성이 설명에 */")
rep("(b) => (b.closest('.gsu') ? gsH.u : gsH.t)[1](b)); };", "(b) => (b.closest('.gsu') ? gsH.u : gsH.t)[1](b));\n      if (sheet) sheet.querySelectorAll('.gs .tt[data-sel]').forEach((r) => { r.onclick = (e) => { if (e.target.closest('button') || trSel === r.dataset.sel) return; trSel = r.dataset.sel; trSheet(); }; }); };   /* c1000: 줄(버튼 말고)을 누르면 그 특성 설명 */")
L = line('#outg .gs .tr2 .tl{margin-top:auto;margin-bottom:0}')
rep(L, L + '\n/* c1000: 특성 줄 오른쪽 버튼 · 성장 버튼과 같은 폭 */\n#outg .gs .tr2 .tt{cursor:pointer;box-sizing:border-box;min-width:0}#outg .gs .tr2 .tt .tx{min-width:0}#outg .gs .tub{flex:none;background:#7a35d0;color:#fff;border:0}#outg .gs .tub:disabled{background:#3a4250;color:#8a93a3}#outg .gs .tub.mxl{background:#3a3220;color:#ffd34d;border:1px solid #8a6a1e}#outg .gs .ub{min-width:72px;justify-content:center;box-sizing:border-box}#outg .gs .tr2 .tl{margin-bottom:0}')
pathlib.Path('c1000_patch.py').write_text('C1000_R = ' + repr(R) + '\n')
print(len(R))
