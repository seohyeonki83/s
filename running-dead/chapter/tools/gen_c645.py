import pathlib
s = pathlib.Path('c644.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c645: 감옥(철창 방) 뒤 바깥벽은 안 뚫린다 — 철창에 걸치거나 바로 옆(0.3칸)인 바깥벽 토막도 막고, 구멍 넓히기가 막힌 토막을 깎지 않게
rep("    for (const B of buildings) {\n      if (B.parent || !CH_WALL_T[B.type]) continue;\n      const out = []; let segs = B.walls;",
    """    const chNearJail = (B, q) => (B.rooms || []).some((J) => { if (J.type !== 'jail') return false; const hz = q[1] === q[3], k = hz ? q[1] : q[0];   // c645: 철창 방 가장자리 줄 위에서 철창 폭에 걸치거나 0.3칸 안
      if (hz ? Math.min(Math.abs(k - J.z0), Math.abs(k - J.z1)) > 0.05 : Math.min(Math.abs(k - J.x0), Math.abs(k - J.x1)) > 0.05) return false;
      const lo = Math.min(hz ? q[0] : q[1], hz ? q[2] : q[3]), hi = Math.max(hz ? q[0] : q[1], hz ? q[2] : q[3]), jl = hz ? J.x0 : J.z0, jh = hz ? J.x1 : J.z1; return Math.min(hi, jh) - Math.max(lo, jl) > -0.3; });
    for (const B of buildings) {
      if (B.parent || !CH_WALL_T[B.type]) continue;
      const out = []; let segs = B.walls;""")
rep("for (const q of out) { if (chOnJail(q) || (B.brk", "for (const q of out) { if (chOnJail(q) || chNearJail(B, q) || (B.brk")
rep("const n = B.wos.find((w) => !w.dead && (w.seg[1] === w.seg[3]) === hz", "const n = B.wos.find((w) => !w.dead && !w.seg.noBrk && (w.seg[1] === w.seg[3]) === hz")
rep("  function chWallBreak(B, sg, car) {\n", "  function chWallBreak(B, sg, car) {\n    if (!B.parent && (B.rooms || []).some((J) => { if (J.type !== 'jail') return false; const hz = sg[1] === sg[3], k = hz ? sg[1] : sg[0]; if (hz ? Math.min(Math.abs(k - J.z0), Math.abs(k - J.z1)) > 0.05 : Math.min(Math.abs(k - J.x0), Math.abs(k - J.x1)) > 0.05) return false; const lo = Math.min(hz ? sg[0] : sg[1], hz ? sg[2] : sg[3]), hi = Math.max(hz ? sg[0] : sg[1], hz ? sg[2] : sg[3]); return Math.min(hi, hz ? J.x1 : J.z1) - Math.max(lo, hz ? J.x0 : J.z0) > -0.3; })) { sg.noBrk = true; return; }   // c645: 감옥 뒤 바깥벽은 차도 못 뚫는다\n")
pathlib.Path('c645_patch.py').write_text('C645_R = ' + repr(R) + '\n')
print(len(R))
