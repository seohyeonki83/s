import pathlib, re
s = pathlib.Path('c909.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):                              # 그 글이 든 줄 전체 (한 줄뿐이어야 한다)
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor))
    i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def subs(anchor, pairs):
    L = line(anchor); N = L
    for x, y in pairs:
        assert N.count(x) == 1, (anchor[:60], x[:80], N.count(x)); N = N.replace(x, y)
    rep(L, N)
def sub(anchor, x, y): subs(anchor, [(x, y)])
def cut(a, z):
    assert s.count(a) == 1 and s.count(z) == 1, (a[:60], s.count(a), z[:60], s.count(z))
    i = s.index(a); j = s.index(z); assert i < j; return s[i:j]


# ══ c910: 첫 발견 소개 — 뒤 배경 더 어둡게 (지도 어둡게 0.45 → 0.65 · 화면 글자·버튼 밝기 55% → 40%) ══
rep("const HI = 1e6, HI_DIM = 0.45, HI_T = 0.25;", "const HI = 1e6, HI_DIM = CHAPTER ? 0.65 : 0.45 /* c910 */, HI_T = 0.25;")
rep("#stage #tut .nm { animation-duration: ' + 0.35 * CH_TUT_FX + 's !important; }';", "#stage #tut .nm { animation-duration: ' + 0.35 * CH_TUT_FX + 's !important; } #stage.hiDim > :not(#view):not(#tut) { filter: brightness(0.4) !important; }';   /* c910: 더 어둡게 */")
pathlib.Path('c910_patch.py').write_text('C910_R = ' + repr(R) + '\n')
print(len(R))
