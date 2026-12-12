import pathlib
s = pathlib.Path('c1281.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("  function breakObj(o) {\n", """  function chDoorStub(o) {                    // c1282: 문이 부서질 때 양옆 자투리 벽 (문 폭의 절반 이하) 도 같이 부서진다
    const s = o.seg, B = o.B; if (!s || !B || !B.walls) return;
    const hz = Math.abs(s[1] - s[3]) < 1e-6, k = hz ? s[1] : s[0], dw = Math.hypot(s[2] - s[0], s[3] - s[1]);
    const iv = (q) => hz ? [Math.min(q[0], q[2]), Math.max(q[0], q[2])] : [Math.min(q[1], q[3]), Math.max(q[1], q[3])];
    const col = (q) => hz ? Math.abs(q[1] - k) < 1e-3 && Math.abs(q[3] - k) < 1e-3 : Math.abs(q[0] - k) < 1e-3 && Math.abs(q[2] - k) < 1e-3;
    const line = B.walls.filter((q) => q !== s && col(q)), [d0, d1] = iv(s);
    for (const [p, dir] of [[d0, -1], [d1, 1]]) {
      let cur = p, len = 0, ok = true; const run = [];
      for (;;) { const nx = line.find((q) => !run.includes(q) && Math.abs((dir < 0 ? iv(q)[1] : iv(q)[0]) - cur) < 0.02); if (!nx) break;
        if (!nx.wo || nx.wo.dead || nx.noBrk) { ok = false; break; }   // 안 부서지는 벽 (철창 곁) 에 이어진 쪽은 그대로
        run.push(nx); const [a, b] = iv(nx); len += b - a; cur = dir < 0 ? a : b; if (len > dw / 2 + 1e-6) { ok = false; break; } }
      if (ok && run.length) for (const q of run) if (!q.wo.dead) breakObj(q.wo);
    }
  }
  function breakObj(o) {
""")
rep("if (CHAPTER) debris(o.L.cx, o.L.cz, 7, DOOR_BITS, 0.85, 5);   /* c822: 큰 덩어리 */", "if (CHAPTER) debris(o.L.cx, o.L.cz, 7, DOOR_BITS, 0.85, 5);   /* c822: 큰 덩어리 */ if (CHAPTER) chDoorStub(o);   /* c1282 */")
pathlib.Path('c1282_patch.py').write_text('C1282_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
