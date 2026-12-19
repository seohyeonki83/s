import pathlib, re
s = pathlib.Path('c1512.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# ── 한계 도전 [다음 웨이브] — 초는 '다음 웨이브' 밑 글자로 · 버튼 안은 보상 아이콘(검은 테두리) + 검은 숫자만 (줄 때마다 뿅) · 깎일 때 '-N' 하나만 (빨강 + 검은 테두리, 진하게) — c1512의 초 '-1'은 뺀다
rep("BW = 58, BH = 66; let y = (jr.height ? jr.top : sr.bottom - 180) - sr.top - 88 - BH / 2;",
    "BW = 58, BH = 80 /* c1513: 초 글자 한 줄 (+14) */; let y = (jr.height ? jr.top : sr.bottom - 180) - sr.top - 88 - 33 - 14 /* c1513: 버튼 자리는 그대로 · 글자만 위로 */;")
rep("white-space:nowrap\">다음 웨이브</div>` /* c1339 */ + `",
    "white-space:nowrap\">다음 웨이브</div>` /* c1339 */ + `<div class=\"sc\" style=\"margin:-1px 0 4px;text-align:center;font:900 12px/1 system-ui;color:#fff;text-shadow:0 1px 3px rgba(0,0,0,.95);white-space:nowrap\">${full ? '10/10' : sec + '초'}</div>` /* c1513: 초는 글자로 */ + `")
rep("`<span class=\"sc\" style=\"display:inline-block;font:900 ${full ? 10.5 : 12}px/1 system-ui;color:#3a1a00\">${full ? '10/10' : sec + '초'}</span><span class=\"rw\" style=\"display:flex;align-items:center;gap:2px;font:900 12px/1 system-ui;color:#fff;text-shadow:0 1px 2px rgba(0,0,0,.6)\">${chLimKI(chLimKey(rw), 12)}${n}</span></button>`;",
    "`<span class=\"rw\" style=\"display:flex;align-items:center;gap:2px;font:900 18px/1 system-ui;color:#000\"><span style=\"display:flex;filter:drop-shadow(1.2px 0 0 #000) drop-shadow(-1.2px 0 0 #000) drop-shadow(0 1.2px 0 #000) drop-shadow(0 -1.2px 0 #000)\">${chLimKI(chLimKey(rw), 17)}</span><b class=\"rn\" style=\"display:inline-block\">${n}</b></span></button>`;   /* c1513: 버튼 안은 보상 아이콘 (검은 테두리) + 검은 숫자만 */")
# c1512 초 '-1' 블록 통째로 빼기
a = s.index("    { const os = chLimB._sc; chLimB._sc = { w: chLim.w, sec, full };")
b = s.index("    { const pk = chLim.w + ':' + chLimKey(rw), o = chLimB._pn; chLimB._pn = { pk, n };")
rep(s[a:b], "")
# 보상 '-N' — 진하게 (빨강 + 검은 테두리 · 1.1배) + 숫자 뿅
rep("font:900 22.8px/1 system-ui;color:#ff5a4a;text-shadow:0 1px 3px rgba(0,0,0,.95),0 0 6px rgba(0,0,0,.6);white-space:nowrap;pointer-events:none;transform-origin:50% 100%';   /* c1492: 위 가운데 · 1.2배 */ stage.appendChild(fl);",
    "font:900 25.1px/1 system-ui;color:#ff2d2d;-webkit-text-stroke:3px #000;paint-order:stroke fill;text-shadow:0 2px 3px rgba(0,0,0,.6);white-space:nowrap;pointer-events:none;transform-origin:50% 100%';   /* c1513: 진하게 — 빨강 + 검은 테두리 · 1.1배 (c1492: 위 가운데 · 1.2배) */ stage.appendChild(fl);\n"
    "        { const rn = chLimB.querySelector('.rn'); if (rn) rn.animate([{ transform: 'scale(1.7)', color: '#b3000f' }, { transform: 'scale(.82)', offset: 0.45 }, { transform: 'scale(1)' }], { duration: 300, easing: 'ease-out' }); }   /* c1513: 보상 숫자 뿅 */")

pathlib.Path('c1513_patch.py').write_text('C1513_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
