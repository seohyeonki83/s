import pathlib
s = pathlib.Path('c1511.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# ── 한계 도전 [다음 웨이브] 버튼 — 초가 줄 때마다 숫자가 뿅 (커졌다 작아짐) + 버튼 왼쪽에 '-1' (빨강 · 검은 테두리 · 보상 '-N'의 1.1배)
rep("`<span style=\"font:900 ${full ? 10.5 : 12}px/1 system-ui;color:#3a1a00\">${full ? '10/10' : sec + '초'}</span>",
    "`<span class=\"sc\" style=\"display:inline-block;font:900 ${full ? 10.5 : 12}px/1 system-ui;color:#3a1a00\">${full ? '10/10' : sec + '초'}</span>")
rep("    { const pk = chLim.w + ':' + chLimKey(rw), o = chLimB._pn; chLimB._pn = { pk, n };",
    "    { const os = chLimB._sc; chLimB._sc = { w: chLim.w, sec, full };   /* c1512: 초가 1 줄 때마다 — 숫자 뿅 + 왼쪽에 '-1' */\n"
    "      if (os && os.w === chLim.w && !full && !os.full && sec < os.sec && document.body.animate) { const e = chLimB.querySelector('.sc'), r = e && e.getBoundingClientRect(), sr = stage.getBoundingClientRect();\n"
    "        if (e) e.animate([{ transform: 'scale(1.75)', color: '#b3000f' }, { transform: 'scale(.82)', offset: 0.45 }, { transform: 'scale(1)' }], { duration: 300, easing: 'ease-out' });\n"
    "        if (r && r.width) { const fl = document.createElement('b'); fl.textContent = '-' + (os.sec - sec); fl.style.cssText = 'position:absolute;z-index:60;right:' + Math.round(sr.right - r.left + 22) + 'px;top:' + Math.round(r.top - sr.top + r.height / 2) + 'px;font:900 25.1px/1 system-ui;color:#ff2d2d;-webkit-text-stroke:3px #000;paint-order:stroke fill;text-shadow:0 2px 3px rgba(0,0,0,.6);white-space:nowrap;pointer-events:none;transform-origin:100% 50%';   /* 보상 '-N' (22.8px)의 1.1배 · 빨강 + 검은 테두리 */ stage.appendChild(fl);\n"
    "          fl.animate([{ transform: 'translate(6px,-50%) scale(.5)', opacity: 0 }, { transform: 'translate(0,-50%) scale(1.3)', opacity: 1, offset: 0.16 }, { transform: 'translate(0,-50%) scale(1)', opacity: 1, offset: 0.4 }, { transform: 'translate(0,-140%) scale(1)', opacity: 0 }], { duration: 800, easing: 'ease-out' }).onfinish = () => fl.remove(); } } }\n"
    "    { const pk = chLim.w + ':' + chLimKey(rw), o = chLimB._pn; chLimB._pn = { pk, n };")

pathlib.Path('c1512_patch.py').write_text('C1512_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
