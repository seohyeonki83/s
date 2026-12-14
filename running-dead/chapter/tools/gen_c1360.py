import pathlib
s = pathlib.Path('c1359.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("BW = 70, BH = 86; let y = (jr.height ? jr.top : sr.bottom - 180) - sr.top; const x0 = sr.width - 6 - BW;   /* c1359: 오른쪽 끝 · 위 = 조이스틱 윗줄 */",
    "BW = 58, BH = 66; let y = (jr.height ? jr.top : sr.bottom - 180) - sr.top - 88 - BH / 2; const x0 = sr.width - 6 - BW;   /* c1360: 오른쪽 끝 · 가운데가 조이스틱 윗줄보다 88px 위 (무기 5개일 때 자리 · 무기 수와 상관없이 고정) */")
rep("<div style=\"margin-bottom:5px;text-align:center;font:900 13px/1 system-ui;", "<div style=\"margin-bottom:4px;text-align:center;font:900 10.5px/1 system-ui;")
rep("<button style=\"margin:0 auto;width:64px;height:64px;padding:0;border:0;border-radius:50%;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;",
    "<button style=\"margin:0 auto;width:51px;height:51px;padding:0;border:0;border-radius:50%;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;")
rep("box-shadow:0 3px 0 #8a4205,0 5px 12px rgba(0,0,0,.5),inset 0 0 0 2px rgba(255,255,255,.35);touch-action:manipulation\">", "box-shadow:0 2px 0 #8a4205,0 4px 10px rgba(0,0,0,.5),inset 0 0 0 2px rgba(255,255,255,.35);touch-action:manipulation\">")
rep("<span style=\"font:900 ${full ? 13 : 15}px/1 system-ui;color:#3a1a00\">", "<span style=\"font:900 ${full ? 10.5 : 12}px/1 system-ui;color:#3a1a00\">")
rep("gap:2px;font:900 15px/1 system-ui;color:#fff;text-shadow:0 1px 2px rgba(0,0,0,.6)\">${chLimKI(chLimKey(rw), 15)}${n}</span></button>`;", "gap:2px;font:900 12px/1 system-ui;color:#fff;text-shadow:0 1px 2px rgba(0,0,0,.6)\">${chLimKI(chLimKey(rw), 12)}${n}</span></button>`;   /* c1360: 버튼 · 글자 · 아이콘 20% 작게 */")
rep("position:absolute;right:6px;top:0;width:70px;", "position:absolute;right:6px;top:0;width:58px;")
import pathlib; pathlib.Path('c1360_patch.py').write_text('C1360_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
