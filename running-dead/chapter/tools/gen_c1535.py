import pathlib
s = pathlib.Path('c1534.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# ── 1. 타입 C — 집 구역 넓이 3분의 1 줄임 (한 변 16.1 → 13.2) · 건물 · 인원 · 보물상자도 3분의 1씩 (상자 6 → 4)
rep("CH_TC_W = 6.375, CH_TC_B = 22.5,", "CH_TC_W = 4.78 /* c1535: 십자 길 폭 4분의 1 줄임 (전 6.375) */, CH_TC_B = 4.78 + 13.166 /* c1535: 집 구역 넓이 2/3 (한 변 16.1 → 13.2) · 길이 좁아진 만큼 큰 사각형도 준다 (전 22.5) */,")
rep("if (!tr) { want = R() < 0.5 ? 2 : 3; K =", "if (!tr) { want = R() < 1 / 3 ? 1 : 2 /* c1535: 구역마다 1~2채 (평균 2.5 → 1.67) */; K =")
rep("if (put.length >= (tr < 60 ? want : 2)) break;", "if (put.length >= (tr < 60 ? want : 1)) break;")
rep("for (let i = 0, n = 4 + Math.floor(Math.random() * 4); i < n; i++) for (let t = 0; t < 80; t++) {", "for (let i = 0, n = 3 + (Math.random() < 2 / 3 ? 1 : 0) /* c1535: 구역 길거리 사람 3~4명 (전 4~7) */; i < n; i++) for (let t = 0; t < 80; t++) {")
rep("const d = 6 - a - b - c;", "const d = 4 /* c1535: 상자 4개 (전 6) */ - a - b - c;")

pathlib.Path('c1535_patch.py').write_text('C1535_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
