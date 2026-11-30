import pathlib
s = pathlib.Path('c688.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, (a[:90], s.count(a)); R.append((a, b))
# c689: 스테이지 칸이 위 · 지도가 아래 (붙박이) · 시작하기 버튼은 같은 자리에서 판 없이 지도 위에 떠 있다
rep('</div></div><div class="pn"></div></div><div class="bt">', '</div></div><div class="pn"></div><div class="gof"></div></div><div class="bt">')
rep("CH_SV.last = selN + selD; chSave();   /* c678: 마지막에 한 곳 — 다음에 지도를 열면 여기부터 */ ov.remove(); go(selN, selD); }; };",
    "CH_SV.last = selN + selD; chSave();   /* c678: 마지막에 한 곳 — 다음에 지도를 열면 여기부터 */ ov.remove(); go(selN, selD); };\n"
    "      { const F = ov.querySelector('.gof'), g = P.querySelector('.go'); if (F) { F.innerHTML = ''; if (g) F.appendChild(g); F.onclick = P.onclick; } } };   /* c689: 시작하기 = 지도 위에 떠 있는 버튼 */")
rep("P.innerHTML = `<div class=\"sh\">${stageHtml(1, 'e')}</div>`; fixH = mid.clientHeight ? P.offsetHeight : 0;",
    "P.innerHTML = `<div class=\"sh\">${stageHtml(1, 'e')}</div>`; { const g = P.querySelector('.go'); if (g) g.remove(); } fixH = mid.clientHeight ? P.offsetHeight : 0;")
rep("if (I) I.style.height = ''; ov.classList.toggle('pnB', mode === 'ug' || mode === 'set'); };",
    "if (I) I.style.height = ''; if (mode) { const F = ov.querySelector('.gof'); if (F) F.innerHTML = ''; } };")
a = "#outg .pn .go:disabled{box-shadow:0 4px 0 #20262f}"
rep(a, a + "#outg .pn{order:-1;padding-top:calc(52px + env(safe-area-inset-top,0px))}#outg .map{border-bottom:0;border-top:3px solid #2a3442}"
    "#outg .gof{position:absolute;left:16px;right:16px;bottom:12px;z-index:4;max-width:488px;margin:0 auto}#outg .gof:empty{display:none}"
    "#outg .gof .go{margin:0;height:50px;padding:0;line-height:1;display:flex;align-items:center;justify-content:center;box-sizing:border-box;box-shadow:0 4px 0 #8a4205,0 8px 18px rgba(0,0,0,.55)}#outg .gof .go:disabled{box-shadow:0 4px 0 #20262f,0 8px 18px rgba(0,0,0,.55)}")
pathlib.Path('c689_patch.py').write_text('C689_R = ' + repr(R) + '\n'); print(len(R))
