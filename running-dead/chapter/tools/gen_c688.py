import pathlib
s = pathlib.Path('c687.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, (a[:90], s.count(a)); R.append((a, b))
def line(anchor):
    assert s.count(anchor) == 1; i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
# c688: 지도 붙박이 — 높이는 보스가 있는 스테이지 칸에 맞춰 한 번 정하고 그대로. 칸이 짧으면 아래 빈 곳이 넓어진다 (성장 · 설정은 칸이 아래에 붙고 그 위는 바다)
rep(line("    const fitMap = () => {"),
    "    let fixH = 0;\n"
    "    const fitMap = () => { const m = ov.querySelector('.map'), mid = ov.querySelector('.mid'), P = ov.querySelector('.pn'), I = m && m.querySelector('.in'); if (!m || !mid || !P) return;\n"
    "      if (!fixH) { const keep = P.innerHTML; P.style.flex = 'none'; P.innerHTML = `<div class=\"sh\">${stageHtml(1, 'e')}</div>`; fixH = mid.clientHeight ? P.offsetHeight : 0; P.innerHTML = keep; P.style.flex = ''; }   // 보스 그림이 있는 칸의 높이\n"
    "      m.style.flex = 'none'; m.style.height = Math.max(120, mid.clientHeight - fixH) + 'px'; if (I) I.style.height = ''; ov.classList.toggle('pnB', mode === 'ug' || mode === 'set'); };")
a = "#outg .pn .go:disabled{box-shadow:0 4px 0 #20262f}"
rep(a, a + "#outg .mid{background:#0f2236}#outg .pn{flex:1 1 0;max-height:none}#outg.pnB .pn{background:transparent;display:flex;flex-direction:column;justify-content:flex-end}#outg.pnB .pn .sh{background:#161c25;width:100%}")
rep("    draw(); document.body.appendChild(ov);", "    draw(); document.body.appendChild(ov); fitMap();   /* c688: 화면에 붙은 뒤에 지도 높이를 잰다 */")
pathlib.Path('c688_patch.py').write_text('C688_R = ' + repr(R) + '\n'); print(len(R))
