import pathlib
s = pathlib.Path('c669.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c670: 찍어 둔 특성을 한 번 초기화 — 쓴 포인트는 전부 돌려받는다 (유전자 · 성장 · 클리어 기록은 그대로)
rep("    if (!o.t668) { o.tr = {}; o.t668 = 1; }", "    if (!o.t670) { o.tr = {}; o.t670 = 1; }   /* c670: 특성 초기화 (포인트 전부 반환) */\n    if (!o.t668) { o.tr = {}; o.t668 = 1; }")
pathlib.Path('c670_patch.py').write_text('C670_R = ' + repr(R) + '\n')
print(len(R))
