import pathlib
s = pathlib.Path('c689.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, (a[:90], s.count(a)); R.append((a, b))
# c690: 성장 · 설정 = 지도가 위로, 누르는 칸은 아래 (아래 탭 위에 붙는다 · 사이는 바다)
rep("if (I) I.style.height = ''; if (mode) { const F = ov.querySelector('.gof'); if (F) F.innerHTML = ''; } };",
    "if (I) I.style.height = ''; if (mode) { const F = ov.querySelector('.gof'); if (F) F.innerHTML = ''; } ov.classList.toggle('pnB', mode === 'ug' || mode === 'set'); };")
a = "#outg .gof .go:disabled{box-shadow:0 4px 0 #20262f,0 8px 18px rgba(0,0,0,.55)}"
rep(a, a + "#outg.pnB .pn{order:1;padding-top:0;background:transparent;display:flex;flex-direction:column;justify-content:flex-end}#outg.pnB .pn .sh{background:#161c25;width:100%;border-top:3px solid #2a3442}#outg.pnB .map{border-top:0}")
pathlib.Path('c690_patch.py').write_text('C690_R = ' + repr(R) + '\n'); print(len(R))
