import pathlib, re
s = pathlib.Path('c777.mjs').read_text()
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


# ══ c778: 랜드마크 보물상자 = 무기 상자 (군용 상자 그림 · 무기만 나옴) · 집 · 창고 상자는 무기 + 장비 완전 랜덤 · 첫 상자 무기는 c630 그대로 ══
rep("  const chestTex = (() => {                  // v557: 금고 그림 — 정사각 판에 보물상자\n",
    "  function drawWpnBox(g, x, y, w) {           // c778: 무기 상자 — 군용 녹색 상자 · 나무 띠 · 가운데 흰 총 그림\n"
    "    const h = w * 0.72, lid = h * 0.3, o = Math.max(2, w * 0.06);\n"
    "    g.lineJoin = 'round'; g.lineWidth = o * 2; g.strokeStyle = 'rgba(0,0,0,0.85)'; g.strokeRect(x - w / 2, y - h / 2, w, h);\n"
    "    g.fillStyle = '#4f6a2c'; g.fillRect(x - w / 2, y - h / 2 + lid, w, h - lid);   // 몸통\n"
    "    g.fillStyle = '#62823a'; g.fillRect(x - w / 2, y - h / 2, w, lid);              // 뚜껑\n"
    "    g.fillStyle = '#2f4119'; for (const fx of [-0.36, 0.36]) g.fillRect(x + w * fx - w * 0.05, y - h / 2, w * 0.1, h);   // 양쪽 띠\n"
    "    g.fillRect(x - w / 2, y - h / 2 + lid - o * 0.5, w, o);                           // 뚜껑 이음\n"
    "    g.fillStyle = '#e9edd8'; const u = w / 100, cx = x - w * 0.02, cy = y + h * 0.13;   // 총 (흰색 실루엣)\n"
    "    g.fillRect(cx - 22 * u, cy - 5 * u, 44 * u, 8 * u); g.fillRect(cx + 18 * u, cy - 3 * u, 10 * u, 4 * u); g.fillRect(cx - 14 * u, cy + 2 * u, 8 * u, 13 * u); g.fillRect(cx - 30 * u, cy - 4 * u, 9 * u, 11 * u);\n"
    "  }\n"
    "  const chWpnBoxTex = (() => { const c = document.createElement('canvas'); c.width = c.height = 256; drawWpnBox(c.getContext('2d'), 128, 128, 232); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; })();   /* c778 */\n"
    "  const chestTex = (() => {                  // v557: 금고 그림 — 정사각 판에 보물상자\n")
rep("      if (b.kind !== 'safe' || b.dead || !b.mesh || b.mesh.material.map !== chestTex) continue;",
    "      if (b.kind !== 'safe' || b.dead || !b.mesh || (b.mesh.material.map !== chestTex && b.mesh.material.map !== chWpnBoxTex)) continue;   /* c778: 무기 상자도 */")
rep("      const s = B.safe; s.B = B; s.loot = chLoot(B.type); s.dud = !s.loot;",
    "      const s = B.safe; s.B = B; s.loot = chLoot(B.type); s.dud = !s.loot; if (CH_LM_SAFE.has(B.type) && s.mesh) { s.mesh.material.map = chWpnBoxTex; s.wpnBox = true; }   /* c778: 랜드마크 = 무기 상자 */")
rep(", G = !E.length ? W : !W.length ? E : Math.random() < 0.6 ? W : E; return G.length ? G[Math.floor(Math.random() * G.length)] : null; };   /* c777: 랜드마크 = 무기 60% · 장비 40% */",
    "; return W.length ? W[Math.floor(Math.random() * W.length)] : null; };   /* c778: 랜드마크 무기 상자 = 무기만 (c777 60 · 40 취소) */")
rep("    if (b.B && CH_LM_SAFE.has(b.B.type)) return chLmPick(un.length ? un : upg);   /* c777: 다 찬 것 바꿀 때도 60 · 40 */",
    "    if (b.B && CH_LM_SAFE.has(b.B.type)) { const k = chLmPick(un.some((q) => CH_WPN5.includes(q)) ? un : upg); if (k) return k; if (Math.random() < 0.5) chHeartDrop(b.foot.x, b.foot.z, b.space); else chGeneDrop(b.foot.x, b.foot.z, b.space); return null; }   /* c778: 무기가 다 찼으면 하트나 유전자 */")
pathlib.Path('c778_patch.py').write_text('C778_R = ' + repr(R) + '\n')
print(len(R))
