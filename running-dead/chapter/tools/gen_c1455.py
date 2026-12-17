import pathlib
s = pathlib.Path('c1454.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("if (CH_RUN && !CH_LIM) { chStartAllies(); chStartGear(); /* c1089 */ } if (CH_LIM) chLimSetup();", "if (CH_RUN && !CH_LIM) { chStartAllies(); chStartGear(); /* c1089 */ } if (CH_LIM) { chLimSetup(); chStartAllies(); chStartGear(); /* c1455: 한계 도전도 특성 — 시작 동료 · 시작 장비 (세팅한 것에 더해서 · 가운데로 옮긴 뒤) */ }")
rep("if (e._n !== n) { const nb = e.querySelector('.n'), o = e._n; e._n = n; nb.textContent = n;", "if (e._n !== n) { const nb = e.querySelector('.n'), o = e._n; e._n = n; nb.textContent = n;\n        if (o !== undefined && n < o && e.animate) { const fl = document.createElement('b'); fl.textContent = '-' + (o - n); fl.style.cssText = 'position:absolute;right:100%;top:50%;margin:-9px 5px 0 0;font:900 17px/1 system-ui;color:#ff5a4a;text-shadow:0 1px 3px rgba(0,0,0,.95),0 0 6px rgba(0,0,0,.6);white-space:nowrap;pointer-events:none'; e.appendChild(fl); fl.animate([{ transform: 'translateY(4px) scale(.6)', opacity: 0 }, { transform: 'translateY(0) scale(1.35)', opacity: 1, offset: 0.18 }, { transform: 'translateY(-6px) scale(1)', opacity: 1, offset: 0.45 }, { transform: 'translateY(-26px) scale(1)', opacity: 0 }], { duration: 900, easing: 'ease-out' }).onfinish = () => fl.remove(); }   /* c1455: 보상이 깎이면 깎인 수만큼 '-N'이 크게 떴다가 위로 사라진다 */")
import pathlib; pathlib.Path('c1455_patch.py').write_text('C1455_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
