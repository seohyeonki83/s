import pathlib
s = pathlib.Path('c1292.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("    R.inner = [];\n    for (const [ax, az, bx, bz] of R.walls) {", "    R.inner = [];\n    for (const q of R.walls) { const [ax, az, bx, bz] = q;")
rep("      R.inner.push(flat(hz ? len : 0.09, hz ? 0.09 : len, (ax + bx) / 2, (az + bz) / 2, chBarMat, -0.505));\n      for (let i = 0; i <= n; i++) R.inner.push(flat(0.24, 0.24, ax + (bx - ax) * i / n, az + (bz - az) * i / n, chBarMat, -0.5045));",
"      const n0 = R.inner.length; R.inner.push(flat(hz ? len : 0.09, hz ? 0.09 : len, (ax + bx) / 2, (az + bz) / 2, chBarMat, -0.505));\n      for (let i = 0; i <= n; i++) R.inner.push(flat(0.24, 0.24, ax + (bx - ax) * i / n, az + (bz - az) * i / n, chBarMat, -0.5045));\n      q.bars = R.inner.slice(n0);   /* c1293: 이 토막의 창살 (철창 문이 부서질 때 옆 자투리도 같이 치운다) */")
rep("    const s = o.seg; if (!s) return;\n", """    const s = o.seg; if (!s) return;
    if (o.B && o.B.type === 'jail' && o.B.walls) {   /* c1293: 철창 문이 부서지면 양옆 철창 자투리 (문 폭보다 작은 것) 도 같이 */
      const B = o.B, h0 = Math.abs(s[1] - s[3]) < 1e-6, k0 = h0 ? s[1] : s[0], w0 = Math.hypot(s[2] - s[0], s[3] - s[1]);
      const I = (q) => h0 ? [Math.min(q[0], q[2]), Math.max(q[0], q[2])] : [Math.min(q[1], q[3]), Math.max(q[1], q[3])], [a0, b0] = I(s);
      for (const q of B.walls.slice()) { if (q === s || q.wo) continue; const on = h0 ? Math.abs(q[1] - k0) < 1e-3 && Math.abs(q[3] - k0) < 1e-3 : Math.abs(q[0] - k0) < 1e-3 && Math.abs(q[2] - k0) < 1e-3; if (!on) continue;
        const [a, b] = I(q); if (!(Math.abs(b - a0) < 0.02 || Math.abs(a - b0) < 0.02) || b - a >= w0 - 1e-6) continue;
        let i = walls.indexOf(q); if (i >= 0) walls.splice(i, 1); i = B.walls.indexOf(q); if (i >= 0) B.walls.splice(i, 1);
        for (const m of q.bars || []) { if (m.parent) m.parent.remove(m); const j = B.inner ? B.inner.indexOf(m) : -1; if (j >= 0) B.inner.splice(j, 1); } q.bars = null; }
    }
""")
pathlib.Path('c1293_patch.py').write_text('C1293_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
