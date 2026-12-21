import pathlib
s = pathlib.Path('c1624.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
OLD = pathlib.Path('td_gen_c1624.js').read_text()
NEW = pathlib.Path('td_gen.js').read_text()
rep(OLD.rstrip('\n'), NEW.rstrip('\n'))   # c1625: 타입 D 칸막이 — 벽 줄에서 비켜 놓기 · ㄴ자 칸
# 나무 칸막이 그림
rep("q.wo = o; B.wos.push(o);", "q.wo = o; if (CH_TL && B.type === 'lab') q.wood = true; /* c1625: 타입 D 칸막이 = 나무 */ B.wos.push(o);")
rep("sg.m = flat(Math.abs(bx - ax) + WALL, Math.abs(bz - az) + WALL, (ax + bx) / 2, (az + bz) / 2, wallMat, -0.505); }   /* c122",
    "sg.m = sg.wood ? chWoodWall(sg) : flat(Math.abs(bx - ax) + WALL, Math.abs(bz - az) + WALL, (ax + bx) / 2, (az + bz) / 2, wallMat, -0.505); }   /* c122")
rep("  function flat(w, d, x, z, mat, order) {    // 바닥에 눕힌 네모 (원들 밑에 깔린다)",
    """  let chWoodTex = null;
  function chWoodWall(s) {   /* c1625: 타입 D 칸막이 — 갈색 나무판 (벽보다 두껍게) */
    if (!chWoodTex) { const c = document.createElement('canvas'); c.width = 128; c.height = 32; const g = c.getContext('2d'); g.fillStyle = '#9a6a3c'; g.fillRect(0, 0, 128, 32); g.fillStyle = '#b98552'; g.fillRect(0, 14, 128, 3); g.fillStyle = '#6e4823'; for (const x of [0, 42, 85]) g.fillRect(x, 0, 3, 32); g.fillRect(0, 0, 128, 3); g.fillRect(0, 29, 128, 3); chWoodTex = new THREE.CanvasTexture(c); chWoodTex.colorSpace = THREE.SRGBColorSpace; chWoodTex.wrapS = THREE.RepeatWrapping; }
    const [ax, az, bx, bz] = s, len = Math.hypot(bx - ax, bz - az), th = 0.55, t = chWoodTex.clone(); t.needsUpdate = true; t.repeat.set(Math.max(1, len / 2.5), 1);
    const mat = new THREE.MeshBasicMaterial({ map: t, transparent: true, depthTest: false, depthWrite: false }), m = flat(len + th, th, (ax + bx) / 2, (az + bz) / 2, mat, -0.505);
    s.r0 = -Math.atan2(bz - az, bx - ax); m.rotation.y = s.r0; s.mat0 = mat; return m;
  }
  function flat(w, d, x, z, mat, order) {    // 바닥에 눕힌 네모 (원들 밑에 깔린다)""")
rep("if (o.seg.m) o.seg.m.material = wallMat;", "if (o.seg.m) o.seg.m.material = o.seg.mat0 || wallMat;")
rep("m.rotation.y = [0, 0.045, 0.11][st] * o.wS;", "m.rotation.y = (o.seg.r0 || 0) + [0, 0.045, 0.11][st] * o.wS;")
rep("s.m = flat(Math.abs(s[2] - s[0]) + WALL, Math.abs(s[3] - s[1]) + WALL, (s[0] + s[2]) / 2, (s[1] + s[3]) / 2, wallMat, -0.505);",
    "s.m = s.wood ? chWoodWall(s) : flat(Math.abs(s[2] - s[0]) + WALL, Math.abs(s[3] - s[1]) + WALL, (s[0] + s[2]) / 2, (s[1] + s[3]) / 2, wallMat, -0.505);")
# 문 화살표 (문 양쪽 · 문을 가리킨다)
rep("m.rotation.y = Math.atan2(-D.nz, D.nx); m.renderOrder = -0.59; scene.add(m); } }",
    "m.rotation.y = Math.atan2(-D.nz, D.nx); m.renderOrder = -0.59; scene.add(m); }\n        if (CH_TL) { const g2 = new THREE.PlaneGeometry(2.2, 2.2).rotateX(-Math.PI / 2); for (const B of T) if (B.type === 'labc') for (const D of B.locks) for (const sg of [-1, 1]) { const m = new THREE.Mesh(g2, mat); m.position.set(D.cx + sg * D.nx * 1.7, 0.025, D.cz + sg * D.nz * 1.7); m.rotation.y = Math.atan2(sg * D.nz, -sg * D.nx); m.renderOrder = -0.59; scene.add(m); } }   /* c1625: 타입 D — 문 양쪽에 노란 세모 (문을 가리킨다) */ }")
# 바닥 — 칸마다 (방 = 튜토리얼 타일 · 복도 = 연구소 복도)
rep("      for (const B of T) { const t = chTexOf(64, 64, (g) => { g.fillStyle = B.type === 'lot'",
    "      if (CH_TL) chTdFloor(); else for (const B of T) { const t = chTexOf(64, 64, (g) => { g.fillStyle = B.type === 'lot'")
rep("  function chFogInit() {", """  function chTdFloor() {   /* c1625: 타입 D 바닥 — 칸마다 한 장 (조각난 칸도). 방 = 튜토리얼 하얀 타일 · 복도 = 연구소 복도 (벽 쪽 어두운 띠 + 이음매) */
    const U = CH_TD_U, cache = {};
    const roomT = () => cache.r || (cache.r = (() => { const t = chTexOf(64, 64, (g) => { g.fillStyle = '#c9d0d6'; g.fillRect(0, 0, 64, 64); g.fillStyle = 'rgba(80,95,110,0.35)'; g.fillRect(0, 0, 64, 2); g.fillRect(0, 0, 2, 64); }); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(U, U); return t; })());
    for (const [x, z, k] of CH_MAP.tdFloor || []) { let t;
      if (k !== 'cor') t = roomT();
      else { const B = buildings.find((q) => q.type === 'labc' && Math.abs((q.x0 + q.x1) / 2 - x) < 0.01 && Math.abs((q.z0 + q.z1) / 2 - z) < 0.01); if (!B) continue;
        const op = (sd) => B.doors.some((d) => d.side === sd) || B.locks.some((d) => d.side === sd), key = ['n', 's', 'e', 'w'].map((sd) => op(sd) ? 1 : 0).join('');
        t = cache[key] || (cache[key] = chTexOf(160, 160, (g) => { const [n, s, e, w] = key.split('').map(Number), vert = n || s, hor = e || w;
          g.fillStyle = '#a7b0b8'; g.fillRect(0, 0, 160, 160); g.fillStyle = '#98a1a9';
          for (let i = 1; i < 3; i++) { if (vert || !hor) g.fillRect(0, i * 160 / 3 - 1, 160, 2); if (hor) g.fillRect(i * 160 / 3 - 1, 0, 2, 160); }
          const bw = 19; g.fillStyle = '#8a939b'; if (!n) g.fillRect(0, 0, 160, bw); if (!s) g.fillRect(0, 160 - bw, 160, bw); if (!w) g.fillRect(0, 0, bw, 160); if (!e) g.fillRect(160 - bw, 0, bw, 160); })); }
      const m = new THREE.Mesh(new THREE.PlaneGeometry(U, U).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ map: t, transparent: true, depthTest: false, depthWrite: false })); m.position.set(x, 0.02, z); m.renderOrder = -0.595; scene.add(m); }
  }
  function chFogInit() {""")
rep("    for (const D of B.doors) doorGap(D).visible = true;", "    for (const D of B.doors) if (!(CH_TL && D.w && Math.abs(D.w - DOOR) > 1e-6)) doorGap(D).visible = true;   /* c1625: 타입 D — 방 조각끼리 트인 자리 · 칸막이 틈은 문틀 없이 */")
pathlib.Path('c1625_patch.py').write_text('C1625_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
