import pathlib
s = pathlib.Path('c1455.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("${chLimKI(chLimKey(rw), 12)}${n}</span></button>`;   /* c1360: 버튼 · 글자 · 아이콘 20% 작게 */", """${chLimKI(chLimKey(rw), 12)}${n}</span></button>`;   /* c1360: 버튼 · 글자 · 아이콘 20% 작게 */
    { const pk = chLim.w + ':' + chLimKey(rw), o = chLimB._pn; chLimB._pn = { pk, n };   /* c1456: 한계 도전 1 — 버튼 보상이 깎이면 깎인 수만큼 '-N'이 크게 떴다가 위로 사라진다 (버튼은 1초마다 다시 그려져서 화면 위에 따로 띄운다) */
      if (o && o.pk === pk && n < o.n && document.body.animate) { const e = chLimB.querySelector('.rw'), r = e && e.getBoundingClientRect(), sr = stage.getBoundingClientRect(); if (r && r.width) { const fl = document.createElement('b'); fl.textContent = '-' + (o.n - n); fl.style.cssText = 'position:absolute;z-index:60;left:' + Math.round(r.left - sr.left - 6) + 'px;top:' + Math.round(r.top - sr.top + r.height / 2 - 10) + 'px;font:900 19px/1 system-ui;color:#ff5a4a;text-shadow:0 1px 3px rgba(0,0,0,.95),0 0 6px rgba(0,0,0,.6);white-space:nowrap;pointer-events:none;transform-origin:100% 50%'; stage.appendChild(fl);
        fl.animate([{ transform: 'translate(-100%,4px) scale(.6)', opacity: 0 }, { transform: 'translate(-100%,0) scale(1.35)', opacity: 1, offset: 0.18 }, { transform: 'translate(-100%,-6px) scale(1)', opacity: 1, offset: 0.45 }, { transform: 'translate(-100%,-28px) scale(1)', opacity: 0 }], { duration: 900, easing: 'ease-out' }).onfinish = () => fl.remove(); } } }""")
import pathlib; pathlib.Path('c1456_patch.py').write_text('C1456_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
