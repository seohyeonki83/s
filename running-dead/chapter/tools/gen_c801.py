import pathlib, re
s = pathlib.Path('c800.mjs').read_text()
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

# ══ c801: 샷건 경찰 — 한 방 25 · 부채꼴 60° → 80° · 맞는 거리 1.1배 (다가가 쏘는 거리는 그대로) ══
rep("const dmg = 30 / (CH_EMUL * CH_E7);   /* c800: 한 방 30 (전: 26.18) */", "const dmg = 25 / (CH_EMUL * CH_E7);   /* c801: 한 방 25 */")
subs("const R = c.sight * 0.8 * 0.7 * 0.85   /* c640: 15% 줄임 */", [("const R = c.sight * 0.8 * 0.7 * 0.85   /* c640: 15% 줄임 */", "const R = c.sight * 0.8 * 0.7 * 0.85 * 1.1   /* c801: 1.1배 */   /* c640: 15% 줄임 */"), ("cs = Math.cos(Math.PI / 6);", "cs = Math.cos(SG_ARC / 2);   /* c801: 80° */")])
rep("  function chShotgun(c, z) {", "  const SG_ARC = Math.PI * 80 / 180;   /* c801: 샷건 부채꼴 80° (전 60°) */\n  function chShotgun(c, z) {")
rep("new THREE.RingGeometry(r0 || 0, r, 28, 1, -Math.PI / 6, Math.PI / 3)", "new THREE.RingGeometry(r0 || 0, r, 28, 1, -SG_ARC / 2, SG_ARC)")
rep("const a = a0 + (i / 17 - 0.5) * (Math.PI / 3) + rand(-0.04, 0.04)", "const a = a0 + (i / 17 - 0.5) * SG_ARC + rand(-0.04, 0.04)")
rep("const a = a0 + k * 0.21, d = 0.75", "const a = a0 + k * 0.21 * 4 / 3 /* c801 */, d = 0.75")
pathlib.Path('c801_patch.py').write_text('C801_R = ' + repr(R) + '\n')
print(len(R))
