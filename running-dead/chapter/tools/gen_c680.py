import pathlib
s = pathlib.Path('c679.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, (a[:90], s.count(a)); R.append((a, b))
# c680: 성장 · 설정 칸 = 아래에 붙고, 지도 그림은 스테이지 칸일 때 높이 그대로 아래에 둔다 — 늘어난 위쪽은 바다
rep("    const stagePanel = () => { const P = ov.querySelector('.pn'); if (!P) return; P.innerHTML = `<div class=\"sh\">${stageHtml(selN, selD)}</div>`; P.scrollTop = 0;",
    "    let mapH = 0;   // c680: 스테이지 칸일 때의 지도 높이\n"
    "    const fitMap = () => { const m = ov.querySelector('.map'), I = m && m.querySelector('.in'); if (!I) return; if (!mode) { I.style.height = ''; mapH = m.clientHeight; } else if (mapH && (mode === 'ug' || mode === 'set')) I.style.height = Math.min(mapH, m.clientHeight) + 'px'; };\n"
    "    const stagePanel = () => { const P = ov.querySelector('.pn'); if (!P) return; P.innerHTML = `<div class=\"sh\">${stageHtml(selN, selD)}</div>`; P.scrollTop = 0; fitMap();")
rep("if (mode === 'ug') upSheet(); else if (mode === 'trs') trSheet(); else if (mode === 'ehs') ehSheet(); else if (mode === 'set') setSheet(); else stagePanel(); };",
    "if (mode === 'ug') upSheet(); else if (mode === 'trs') trSheet(); else if (mode === 'ehs') ehSheet(); else if (mode === 'set') setSheet(); else stagePanel(); fitMap(); };")
rep("#outg .map{flex:1 1 0}\n", "#outg .map{flex:1 1 0;align-items:flex-end}\n")
rep("      if (mode !== 'ug' && mode !== 'set') stagePanel();   // 성장 · 설정은 부른 쪽이 곧바로 다시 그린다", "      if (mode !== 'ug' && mode !== 'set') stagePanel(); else fitMap();   // 성장 · 설정은 부른 쪽이 곧바로 다시 그린다")
pathlib.Path('c680_patch.py').write_text('C680_R = ' + repr(R) + '\n')
print(len(R))
