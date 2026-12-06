import pathlib
s = pathlib.Path('c1090.mjs').read_text()
R = []
A = "      if (pop && sheet) {   // 강화 연출 — 방금 찬 칸이 톡 · 한 묶음이 다 차면 단계 글자가 팡\n"
assert s.count(A) == 1
R.append((A, "      if (lvOpen && sheet) { const l = sheet.querySelector('.lvp'), g = sheet.querySelector('.gs'), P = g && g.parentElement; if (l && P) { const a = g.getBoundingClientRect(), b = P.getBoundingClientRect(); Object.assign(l.style, { inset: 'auto', left: '0', right: '0', top: Math.max(0, b.top - a.top) + 'px', height: Math.max(200, Math.min(a.bottom, b.bottom - (parseFloat(getComputedStyle(P).paddingBottom) || 0)) - Math.max(a.top, b.top)) + 'px' }); } }   /* c1091: 단계 목록은 보이는 화면 안에 — 닫기까지 스크롤 없이 */\n" + A))
pathlib.Path('c1091_patch.py').write_text('C1091_R = ' + repr(R) + '\n'); print('GEN_OK')
