import pathlib, re
s = pathlib.Path('c989.mjs').read_text()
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


# ── 성장 + 특성을 한 화면으로: 위 특성 · 아래 성장 · 스크롤 없이 ──
# 아래 탭: 특성 탭을 없애고 그 빨간 점은 성장 탭으로
TB = line('<button class="ugb trb')
A = "<span class=\"i\">💪</span>성장</button>"
i0 = TB.index('<button class="ugb trb'); i1 = TB.index('</button>', i0) + len('</button>')
trBtn = TB[i0:i1]
dot = trBtn[trBtn.index('특성') + 2:trBtn.rindex('</button>')]
assert dot.startswith('${CH_TR_ON.some('), dot[:40]
N = TB[:i0] + TB[i1:]
assert N.count(A) == 1
N = N.replace(A, '<span class="i">💪</span>성장' + dot + '</button>')
N = N.replace('/* c750: 장비 탭 */', '/* c990: 특성 탭은 성장 화면 안으로 */   /* c750: 장비 탭 */', 1)
rep(TB, N)
# 성장도 지도를 덮는 판으로
sub("      const full = mode === 'trs'", "const full = mode === 'trs'", "const full = mode === 'ug' /* c990 */ || mode === 'trs'")
sub("      if (mode !== 'ug' && mode !== 'set') stagePanel(); else fitMap();", "if (mode !== 'ug' && mode !== 'set')", "if (mode !== 'set' /* c990: 성장은 덮는 판 */)")
sub("ov.classList.toggle('pnB', mode === 'ug'", "ov.classList.toggle('pnB', mode === 'ug' || mode === 'set')", "ov.classList.toggle('pnB', mode === 'set')")
# 두 화면을 한 판에 — 한쪽을 다시 그릴 때 다른 쪽도 새로 (특성 포인트 · 유전자 수가 서로 걸려 있다)
rep("    const upSheet = (pop, unl) => {", "    const gsH = {};   /* c990: 성장 + 특성 한 판 — [글, 누르면] */\n    const gsOpen = (w, html, fn, only) => { gsH[w] = [html, fn]; if (only) return; if (w === 'u') trSheet(null, false, false, 1); else upSheet(null, false, 1);\n      openSheet(`<div class=\"gs\">${gsH.t[0]}<div class=\"gsu\">${gsH.u[0]}</div></div>`, (b) => (b.closest('.gsu') ? gsH.u : gsH.t)[1](b)); };\n    const upSheet = (pop, unl, only) => {")
rep("      openSheet(row('hp', '❤️', '내 체력')", "      gsOpen('u', row('hp', '❤️', '내 체력')")
rep("upSheet(null, opened); }, 1000); } } });", "upSheet(null, opened); }, 1000); } } }, only);")
rep("    const trSheet = (pop, stepUp, lvOpen) => {", "    const trSheet = (pop, stepUp, lvOpen, only) => {")
rep("      openSheet(`<div class=\"tr2\">", "      gsOpen('t', `<div class=\"tr2\">")
sub("      const row = (d) => { const l = chTrait(d.k)", "sl + '/10단계'", "sl + '/10' /* c990: 두 칸 배치라 '단계' 뺌 */")
rep("trSheet(k, (l + 1) % 3 === 0); });", "trSheet(k, (l + 1) % 3 === 0); }, only);")
# 촘촘하게
CSS = ("#outg .gs{display:flex;flex-direction:column;min-height:100%}"
  "#outg .gs .gsl{font:900 12px system-ui;color:#8fa0b8;letter-spacing:1px;margin:0 2px 5px}"
  "#outg .gs .gsu{margin-top:auto;padding-top:12px}#outg .gs .gsu .ug:last-child{margin-bottom:0}"
  "#outg .gs{position:relative}#outg .gs .tr2{height:auto;flex:none;position:static}#outg .gs .tr2 .lvp{border-radius:14px}"
  "#outg .gs .tr2 .ds2{flex:none;overflow:visible;padding:9px 42px 9px 12px;margin-bottom:6px;border-radius:12px}"
  "#outg .gs .tr2 .ds2 .tx{font:700 13.5px/1.4 system-ui}"
  "#outg .gs .tr2 .ds2 .de{margin-top:5px;font:700 13px/1.5 system-ui}"
  "#outg .gs .tr2 .ds2 .mg{top:7px;right:7px;width:28px;height:28px}"
  "#outg .gs .tr2 .wi{margin:6px 0 0;gap:6px}#outg .gs .tr2 .wi span{width:34px;height:34px;border-radius:9px}"
  "#outg .gs .tr2 .tl{display:grid;grid-template-columns:1fr 1fr;gap:5px}"
  "#outg .gs .tr2 .tt{padding:6px 7px;gap:7px;border-radius:11px}"
  "#outg .gs .tr2 .tt .ic{width:28px;height:28px;border-radius:8px;font-size:16px}"
  "#outg .gs .tr2 .tt .hd2,#outg .gs .tr2 .tt .hd2 b{font-size:14px;white-space:nowrap}#outg .gs .tr2 .tt .hd2{gap:4px}#outg .gs .tr2 .tt .hd2 span{min-width:0;overflow:hidden;text-overflow:ellipsis}"
  "#outg .gs .tr2 .tg30{margin-top:4px!important}#outg .gs .tr2 .tg30 i{height:7px!important}"
  "#outg .gs .tr2 .up{height:44px;margin-top:7px;font-size:16px}"
  "#outg .gs .ug{padding:7px 10px;margin-bottom:6px;gap:10px;border-radius:12px}"
  "#outg .gs .ug .ic{width:36px;height:36px;border-radius:10px;font-size:19px}"
  "#outg .gs .ug .n1{font-size:15px}#outg .gs .ug .gw{margin-top:5px}"
  "#outg .gs .ug .pc{font-size:19px;min-width:30px}"
  "#outg .gs .ub{padding:8px 10px;font-size:13px}#outg .gs .ug .ub.mxl{min-width:64px}"
  "#outg .bd.full .sh:has(.gs){padding-bottom:10px}"
  "#outg .bt .ugb{width:min(118px,30vw)!important}#outg .bt .ugb.ehb{width:min(130px,33vw)!important}")
L = line('#outg .ugb .bd2.dot{')
rep(L, L + '\n/* c990: 성장 + 특성 한 판 */\n' + CSS)
pathlib.Path('c990_patch.py').write_text('C990_R = ' + repr(R) + '\n')
print(len(R))
