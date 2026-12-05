import pathlib, re
s = pathlib.Path('c1019.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor))
    i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def subs(anchor, pairs):
    L = line(anchor); N = L
    for x, y in pairs:
        assert N.count(x) == 1, (anchor[:60], x[:80], N.count(x)); N = N.replace(x, y)
    rep(L, N)
def sub(anchor, x, y): subs(anchor, [(x, y)])

# ── 뽑기 화면: 뽑기 버튼을 아래 탭 바로 위로 붙여 무기 6줄이 스크롤 없이 들어가게 ──
rep("#outg .gc2 .gcb{flex:none;padding-top:8px}", "#outg .gc2 .gcb{flex:none;padding-top:6px}#outg .sh:has(.gc2){padding-bottom:6px!important}")
rep("#outg .gc2 .gcs{flex:1 1 auto;min-height:0;overflow-y:auto;-webkit-overflow-scrolling:touch;display:flex;flex-direction:column;gap:9px;padding-bottom:6px}", "#outg .gc2 .gcs{flex:1 1 auto;min-height:0;overflow-y:auto;-webkit-overflow-scrolling:touch;display:flex;flex-direction:column;gap:8px;padding-bottom:2px}")

pathlib.Path('c1020_patch.py').write_text('C1020_R = ' + repr(R) + '\n')
print(len(R))
