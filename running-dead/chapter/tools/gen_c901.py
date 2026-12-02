import pathlib, re
s = pathlib.Path('c900.mjs').read_text()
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


# ══ c901: 샷건 경찰 → '제압 로봇' — 사각 로봇 모양(둥근 네모 몸 · 테두리 · 회전축) · 보라 · 사각 로봇 몸의 85% 크기 (능력치는 그대로) ══
rep("c.baseCol = 0x5c1470;   /* c582: 더 어두운 보라 */ c.mesh.material.color.setHex(c.baseCol);",
    "c.baseCol = 0x5c1470;   /* c582: 더 어두운 보라 */ c.mesh.material.color.setHex(c.baseCol); if (CHAPTER) { c.mesh.geometry = chRSqGeo; c.r = BODY * 1.35 * 0.85 * CH_UK * 1.2; c.halfH = RADIUS * 1.35 * 0.85; c.mesh.scale.setScalar(1.35 * 0.85); chRoboBody(c); }   /* c901: 제압 로봇 — 사각 로봇 모양 · 보라 · 사각 로봇의 85% */")
rep("sg: { col: '#8a2aa8', name: '샷건 경찰', say: '샷건을 든 경찰입니다.' }", "sg: { col: '#8a2aa8', name: '제압 로봇', say: '산탄을 쏘는 제압용 로봇입니다.' }   /* c901 */")
pathlib.Path('c901_patch.py').write_text('C901_R = ' + repr(R) + '\n')
print(len(R))
