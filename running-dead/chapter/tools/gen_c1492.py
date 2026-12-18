import pathlib
s = pathlib.Path('c1491.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# 한계 도전 '-N' — 왼쪽 → 위(가운데)에서 · 글자 1.2배
rep("fl.style.cssText = 'position:absolute;z-index:60;left:' + Math.round(r.left - sr.left - 6) + 'px;top:' + Math.round(r.top - sr.top + r.height / 2 - 10) + 'px;font:900 19px/1 system-ui;color:#ff5a4a;text-shadow:0 1px 3px rgba(0,0,0,.95),0 0 6px rgba(0,0,0,.6);white-space:nowrap;pointer-events:none;transform-origin:100% 50%';",
    "fl.style.cssText = 'position:absolute;z-index:60;left:' + Math.round(r.left - sr.left + r.width / 2) + 'px;top:' + Math.round(r.top - sr.top - 30) + 'px;font:900 22.8px/1 system-ui;color:#ff5a4a;text-shadow:0 1px 3px rgba(0,0,0,.95),0 0 6px rgba(0,0,0,.6);white-space:nowrap;pointer-events:none;transform-origin:50% 100%';   /* c1492: 위 가운데 · 1.2배 */")
rep("fl.animate([{ transform: 'translate(-100%,4px) scale(.6)', opacity: 0 }, { transform: 'translate(-100%,0) scale(1.35)', opacity: 1, offset: 0.18 }, { transform: 'translate(-100%,-6px) scale(1)', opacity: 1, offset: 0.45 }, { transform: 'translate(-100%,-28px) scale(1)', opacity: 0 }]",
    "fl.animate([{ transform: 'translate(-50%,4px) scale(.6)', opacity: 0 }, { transform: 'translate(-50%,0) scale(1.35)', opacity: 1, offset: 0.18 }, { transform: 'translate(-50%,-6px) scale(1)', opacity: 1, offset: 0.45 }, { transform: 'translate(-50%,-30px) scale(1)', opacity: 0 }]")
rep("fl.style.cssText = 'position:absolute;right:100%;top:50%;margin:-9px 5px 0 0;font:900 17px/1 system-ui;", "fl.style.cssText = 'position:absolute;left:50%;bottom:100%;margin-bottom:2px;z-index:2;transform-origin:50% 100%;font:900 20.4px/1 system-ui;")
rep("fl.animate([{ transform: 'translateY(4px) scale(.6)', opacity: 0 }, { transform: 'translateY(0) scale(1.35)', opacity: 1, offset: 0.18 }, { transform: 'translateY(-6px) scale(1)', opacity: 1, offset: 0.45 }, { transform: 'translateY(-26px) scale(1)', opacity: 0 }]",
    "fl.animate([{ transform: 'translate(-50%,4px) scale(.6)', opacity: 0 }, { transform: 'translate(-50%,0) scale(1.35)', opacity: 1, offset: 0.18 }, { transform: 'translate(-50%,-6px) scale(1)', opacity: 1, offset: 0.45 }, { transform: 'translate(-50%,-30px) scale(1)', opacity: 0 }]")
pathlib.Path('c1492_patch.py').write_text('C1492_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
