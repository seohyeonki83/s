import pathlib, re
s = pathlib.Path('c779.mjs').read_text()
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


# ══ c780: 무기 상자 — 가운데 흰 주먹 아이콘 ══
rep("    g.fillRect(x - w / 2, y - h / 2 + lid - o * 0.5, w, o);                           // 뚜껑 이음\n",
    "    g.fillRect(x - w / 2, y - h / 2 + lid - o * 0.5, w, o);                           // 뚜껑 이음\n"
    "    { const u = w / 100, cx = x, cy = y + h * 0.14, R = (a, b, c, d, r) => { g.beginPath(); g.roundRect(cx + a * u, cy + b * u, c * u, d * u, r * u); g.fill(); };   /* c780: 주먹 */\n"
    "      g.fillStyle = 'rgba(0,0,0,0.55)'; R(-15, -13, 32, 30, 8);\n"
    "      g.fillStyle = '#eef0e2'; R(-13, -11, 28, 26, 7); R(-18, -3, 9, 14, 4);\n"
    "      g.fillStyle = '#4f6a2c'; for (const fx of [-6, 1, 8]) g.fillRect(cx + fx * u, cy - 11 * u, 1.6 * u, 11 * u); g.fillRect(cx - 9 * u, cy, 24 * u, 1.6 * u); }\n")
rep("// c778: 무기 상자 — 군용 녹색 상자 · 나무 띠 (c779: 총 그림 없음)", "// c778: 무기 상자 — 군용 녹색 상자 · 나무 띠 (c779: 총 그림 없음 · c780: 주먹)")
pathlib.Path('c780_patch.py').write_text('C780_R = ' + repr(R) + '\n')
print(len(R))
