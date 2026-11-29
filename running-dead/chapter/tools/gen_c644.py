import pathlib
s = pathlib.Path('c643.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c644: 왼쪽 위 서브 미션 진행도 1.5배 (글자 10 → 15px · 마름모 11 → 17px) — 유전자 숫자는 그만큼 아래로
rep("font:800 10px/1 system-ui,sans-serif;color:#e8ecf2;text-shadow:0 1px 3px rgba(0,0,0,0.9)}#chmis .r{display:flex;align-items:center;gap:4px;margin-bottom:3px}",
    "font:800 15px/1 system-ui,sans-serif;color:#e8ecf2;text-shadow:0 1px 3px rgba(0,0,0,0.9)}#chmis .r{display:flex;align-items:center;gap:6px;margin-bottom:5px}")
rep("#gene{top:calc(57px + env(safe-area-inset-top, 0px))!important}", "#gene{top:calc(70px + env(safe-area-inset-top, 0px))!important}")
rep("r.innerHTML = CH_DIA(on, 11) + '<span>' + t + '</span>';", "r.innerHTML = CH_DIA(on, 17) + '<span>' + t + '</span>';   /* c644 */")
pathlib.Path('c644_patch.py').write_text('C644_R = ' + repr(R) + '\n')
print(len(R))
