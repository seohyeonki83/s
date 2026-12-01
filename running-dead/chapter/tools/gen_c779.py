import pathlib, re
s = pathlib.Path('c778.mjs').read_text()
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


# ══ c779: 무기 상자 — 총 그림 없음 (어떤 무기인지 모르니까) ══
L = line("    g.fillStyle = '#e9edd8'; const u = w / 100, cx = x - w * 0.02, cy = y + h * 0.13;   // 총 (흰색 실루엣)")
L2 = line("    g.fillRect(cx - 22 * u, cy - 5 * u, 44 * u, 8 * u);")
rep(L + "\n" + L2 + "\n", "")
rep("function drawWpnBox(g, x, y, w) {           // c778: 무기 상자 — 군용 녹색 상자 · 나무 띠 · 가운데 흰 총 그림", "function drawWpnBox(g, x, y, w) {           // c778: 무기 상자 — 군용 녹색 상자 · 나무 띠 (c779: 총 그림 없음)")
pathlib.Path('c779_patch.py').write_text('C779_R = ' + repr(R) + '\n')
print(len(R))
