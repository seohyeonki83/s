import pathlib
s = pathlib.Path('c1509.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# ── 1. 클리어 보상 — 스테이지 칸에서 사방으로 멀리 팡 (0.2초) → 잠깐 멈춤 (0.16초) → 가속하며 탭에 꽂힘 (0.42초) · 출발점은 튀어나오는 순간의 칸 자리
rep("const T1 = 260, HOLD = 240, GAP = 250 /* c1508: 0.25초마다 하나씩 */, T2 = 480,",
    "const T1 = 200, HOLD = 160, GAP = 250 /* c1508: 0.25초마다 하나씩 */, T2 = 420 /* c1510: 팡 0.2 · 멈춤 0.16 · 꽂힘 0.42 (전: 0.26 · 0.24 · 0.48 — 칸 옆에 박혀 있는 것처럼 보였다) */,")
rep("L.forEach((q, i) => setTimeout(() => { if (!from.isConnected && !ov.isConnected) return; const big = q.r.k === 'chr', w = big ? 84 : 48, ang = a0 + Math.PI * 2 * i / N + (Math.random() - 0.5) * 0.5, rad = 46 + (i % 3) * 20 + Math.random() * 10;",
    "L.forEach((q, i) => setTimeout(() => { if (!from.isConnected && !ov.isConnected) return; const Q0 = gvCtr(from), x0 = Q0[0], y0 = Q0[1];   /* c1510: 튀어나오는 순간의 칸 자리 */ const big = q.r.k === 'chr', w = big ? 84 : 48, ang = a0 + Math.PI * 2 * i / N + (Math.random() - 0.5) * 0.5, rad = 95 + (i % 2) * 30 + Math.random() * 15 /* c1510: 사방으로 멀리 (전: 46~96) */;")
rep("{ transform: `translateY(${sy + 4}px) scale(1)`, opacity: 1, offset: o3, easing: 'cubic-bezier(.75,0,1,.7)' }",
    "{ transform: `translateY(${sy + 4}px) scale(1)`, opacity: 1, offset: o3, easing: 'cubic-bezier(.5,0,.95,.45)' /* c1510: 가속 */ }")
rep("{ transform: `translateX(${sx}px)`, offset: o3, easing: 'cubic-bezier(.45,0,.9,.6)' }",
    "{ transform: `translateX(${sx}px)`, offset: o3, easing: 'cubic-bezier(.5,0,.95,.5)' /* c1510: 가속 */ }")

# ── 2. 건물 안에 들어간 건트럭 (보스 차) — 같은 건물 안 좀비는 노리고 때린다 (전: 안에 있는 좀비는 차를 아예 안 봤다 → 멀뚱멀뚱)
rep("  function chBossAg(z, go) {",
    "  const chTkSp = (T, z) => { const a = spaceOf(T.x, T.z), b = z.space, top = (s) => (s && s.parent) || s; return !!(a && b && top(a) === top(b)); };   /* c1510: 보스 차가 이 좀비와 같은 건물 안에 있나 (방이면 그 건물로) */\n"
    "  function chBossAg(z, go) {")
rep("    if (!CHAPTER || z.space) return null;\n    if (go && (go.kind !== 'citizen'",
    "    if (!CHAPTER) return null;   /* c1510: 건물 안 좀비도 — 아래에서 같은 건물 안 보스 차만 */\n    if (go && (go.kind !== 'citizen'")
rep("      if (T.wreck || !T.obj || T.obj.dead || T.obj.off) continue;\n      if (Math.abs(T.x - z.foot.x) > R + 8",
    "      if (T.wreck || !T.obj || T.obj.dead || T.obj.off) continue;\n      if (z.space && !chTkSp(T, z)) continue;   /* c1510 */\n      if (Math.abs(T.x - z.foot.x) > R + 8")
rep("if (o.type === 'car' ? z.space && z.space !== o.car.tutS : (",
    "if (o.type === 'car' ? z.space && z.space !== o.car.tutS && !(CHAPTER && o.car.tank && chTkSp(o.car, z)) /* c1510: 같은 건물 안 보스 차는 친다 */ : (")

pathlib.Path('c1510_patch.py').write_text('C1510_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
