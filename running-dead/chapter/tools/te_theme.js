  // ── c1642: 타입 E — 대도시 테마. 건물 · 안쪽은 그대로, 바닥 · 길 · 공원 · 길거리 소품만 차분한 잿빛 석재 느낌으로 (세기는 타입 A만큼 — 사람 · 좀비가 먼저 보이게) ──
  const CH_TE_COL = { pave: '#a4a8ac', band: '#9a9fa4', joint: '#90959b', road: 0x72767c, lot: 0x8b9096, kerb: 0xc2c6ca, strip: 0x93989e, edge: 0xf1f1ec, tact: 0xd9b63c };
  const CH_TE_K = { tile: 4, strip: 0.8, kerb: 0.13, minRoad: 9, minEdge: 1.2 };   // 보도 무늬 한 벌 (칸) · 길가 짙은 띠 폭 · 경계석 폭 · 차선을 긋는 길의 최소 길이 · 가장자리 줄 토막의 최소 길이
  function chTeGroundTex() {   // 보도 — 1칸 판석 (줄눈은 타입 A보다 옅게) + 4칸마다 반 칸짜리 살짝 짙은 띠 (큰 격자)
    const P = CH_TE_K.tile, U = 128, c = document.createElement('canvas'); c.width = c.height = P * U;
    const g = c.getContext('2d');
    g.fillStyle = CH_TE_COL.pave; g.fillRect(0, 0, P * U, P * U);
    g.fillStyle = CH_TE_COL.band; g.fillRect(0, 0, P * U, U / 2); g.fillRect(0, 0, U / 2, P * U);
    g.fillStyle = CH_TE_COL.joint; for (let i = 0; i < P; i++) { g.fillRect(0, i * U, P * U, 3); g.fillRect(i * U, 0, 3, P * U); }
    g.fillRect(0, U / 2, P * U, 2); g.fillRect(U / 2, 0, 2, P * U);
    const t = new THREE.CanvasTexture(c);
    t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(GROUND / P, GROUND / P); t.anisotropy = renderer.capabilities.getMaxAnisotropy();
    return t;
  }
  function chTeFloor() {       // 길가 — 길 네모를 조금 키운 판 둘을 길 밑에 깐다: 짙은 판석 띠 (보도 쪽) · 밝은 경계석 (길 바로 옆). 단락 밖(산)으로는 안 나간다
    const strip = flatMat(CH_TE_COL.strip), kerb = flatMat(CH_TE_COL.kerb);
    const seen = new Set();
    for (const Z of CH_MAP.zones) for (const [x0, z0, x1, z1] of CH_MAP.roads) {
      const key = [Z[0], Z[1], x0, z0, x1, z1].map((v) => v.toFixed(2)).join(); if (seen.has(key)) continue; seen.add(key);
      if (x0 < Z[0] - 0.01 || z0 < Z[1] - 0.01 || x1 > Z[2] + 0.01 || z1 > Z[3] + 0.01) continue;
      for (const [k, mat, o] of [[CH_TE_K.strip, strip, -0.935], [CH_TE_K.kerb, kerb, -0.905]]) {
        const a = Math.max(Z[0], x0 - k), b = Math.max(Z[1], z0 - k), c = Math.min(Z[2], x1 + k), d = Math.min(Z[3], z1 + k);
        flat(c - a, d - b, (a + c) / 2, (b + d) / 2, mat, o);
      }
    }
  }
  function chTeRoadLines() {   // 겹치거나 이어진 길 네모를 한 줄씩으로 합친다 (맞닿은 단락의 한 겹 순환도로) — { h: 가로 길인가 · c: 한가운데 · hw: 반폭 · a ~ b }
    const M = [], S = CH_MAP.roads.filter(([x0, z0, x1, z1]) => Math.max(x1 - x0, z1 - z0) >= CH_TE_K.minRoad).map(([x0, z0, x1, z1]) => x1 - x0 > z1 - z0 ? { h: true, c: (z0 + z1) / 2, hw: (z1 - z0) / 2, a: x0, b: x1 } : { h: false, c: (x0 + x1) / 2, hw: (x1 - x0) / 2, a: z0, b: z1 }).sort((p, q) => p.a - q.a);
    for (const s of S) { const m = M.find((q) => q.h === s.h && Math.abs(q.c - s.c) < 0.05 && Math.abs(q.hw - s.hw) < 0.05 && s.a <= q.b + 0.05); if (m) m.b = Math.max(m.b, s.b); else M.push(s); }
    return M;
  }
  function chTeMarks(yq) {     // 차선 — 네거리 · 횡단보도에서는 끊는다. 대로 = 노란 두 줄 · 순환도로 = 노란 점선 (yq = 노란 줄 네모를 받는 함수) · 양 가장자리 흰 실선 · 횡단보도 앞 점자 블록
    const M = chTeRoadLines(), ring = CH_MAP.ring / 2, wp = [], tp = [];
    const q6 = (P, x0, z0, x1, z1) => P.push(x0, 0, z0, x0, 0, z1, x1, 0, z1, x0, 0, z0, x1, 0, z1, x1, 0, z0);
    const cut = (iv, lo, hi, min = 0.35) => iv.flatMap(([a, b]) => hi <= a || lo >= b ? [[a, b]] : [[a, lo], [hi, b]].filter(([p, q]) => q - p > min));
    for (const R of M) {
      let mid = [[R.a, R.b]]; const side = { '-1': [[R.a, R.b]], 1: [[R.a, R.b]] };
      for (const Q of M) {       // 만나는 길
        if (Q.h === R.h || Q.c + Q.hw < R.a + 0.01 || Q.c - Q.hw > R.b - 0.01 || Q.a > R.c + R.hw - 0.01 || Q.b < R.c - R.hw + 0.01) continue;
        mid = cut(mid, Q.c - Q.hw - 0.5, Q.c + Q.hw + 0.5);
        if (Q.a < R.c - R.hw - 0.1) side[-1] = cut(side[-1], Q.c - Q.hw, Q.c + Q.hw, CH_TE_K.minEdge);   // 그쪽으로 길이 뻗어 나가는 쪽만 가장자리 줄이 끊긴다
        if (Q.b > R.c + R.hw + 0.1) side[1] = cut(side[1], Q.c - Q.hw, Q.c + Q.hw, CH_TE_K.minEdge);
      }
      for (const z of chZebras) {   // 이 길을 건너는 횡단보도 (정지선까지)
        const [lo, hi, p, q] = R.h ? [z[0], z[2], z[1], z[3]] : [z[1], z[3], z[0], z[2]];
        if (hi - lo > 2 || q < R.c - R.hw + 0.01 || p > R.c + R.hw - 0.01 || hi < R.a || lo > R.b) continue;
        mid = cut(mid, lo - 0.95, hi + 0.95); for (const s of [-1, 1]) side[s] = cut(side[s], lo - 0.12, hi + 0.12, CH_TE_K.minEdge);
      }
      const put = (P, a, b, off, t) => R.h ? q6(P, a, R.c + off - t, b, R.c + off + t) : q6(P, R.c + off - t, a, R.c + off + t, b);
      const yel = []; for (const [a, b] of mid) { if (R.hw > ring + 0.1) { put(yel, a, b, -0.1, 0.035); put(yel, a, b, 0.1, 0.035); } else for (let u = a + 0.4; u + 1.1 <= b - 0.3; u += 2.4) put(yel, u, u + 1.1, 0, 0.06); }
      for (let i = 0; i < yel.length; i += 18) yq(yel[i], yel[i + 2], yel[i + 6], yel[i + 5]);
      for (const s of [-1, 1]) for (const [a, b] of side[s]) put(wp, a, b, s * (R.hw - 0.34), 0.035);
    }
    for (const [x0, z0, x1, z1] of chZebras) {   // 점자 블록 — 횡단보도 양 끝 보도 위
      if (x1 - x0 > z1 - z0) { q6(tp, x0 - 0.66, z0 + 0.12, x0 - 0.22, z1 - 0.12); q6(tp, x1 + 0.22, z0 + 0.12, x1 + 0.66, z1 - 0.12); }
      else { q6(tp, x0 + 0.12, z0 - 0.66, x1 - 0.12, z0 - 0.22); q6(tp, x0 + 0.12, z1 + 0.22, x1 - 0.12, z1 + 0.66); }
    }
    for (const [P, col, op, o] of [[wp, CH_TE_COL.edge, 0.4, -0.896], [tp, CH_TE_COL.tact, 0.5, -0.904]]) { if (!P.length) continue;
      const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(new Float32Array(P), 3));
      const m = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: op, depthTest: false, depthWrite: false, side: THREE.DoubleSide })); m.position.y = 0.031; m.renderOrder = o; m.frustumCulled = false; scene.add(m); }
  }
  const chTeRR = (g, x, y, w, h, r) => { g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r); g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath(); };
  function chTePark(g, w, h, K, A, rs) {   // 공원 — 짜임은 타입 A 그대로 (십자 길 · 가운데 둥근 마당 · 화단 여섯 · 분수/동상 받침). 석재 포장 · 깎은 잔디 결 · 다듬은 네모 화단
    g.fillStyle = '#578b53'; g.fillRect(0, 0, w, h);
    for (let x = 0, i = 0; x < w; x += 1.1 * K, i++) { g.fillStyle = i % 2 ? 'rgba(255, 255, 255, 0.05)' : 'rgba(0, 0, 0, 0.035)'; g.fillRect(x, 0, 1.1 * K, h); }
    const cx = w / 2, cz = h / 2 - 0.2 * K;
    g.fillStyle = '#9aa0a5'; g.fillRect(0, cz - 0.95 * K, w, 1.9 * K); g.fillRect(cx - 0.95 * K, 0, 1.9 * K, h); g.beginPath(); g.arc(cx, cz, 2.95 * K, 0, 6.283); g.fill();
    g.fillStyle = '#c5c9cd'; g.fillRect(0, cz - 0.8 * K, w, 1.6 * K); g.fillRect(cx - 0.8 * K, 0, 1.6 * K, h); g.beginPath(); g.arc(cx, cz, 2.8 * K, 0, 6.283); g.fill();
    g.strokeStyle = 'rgba(0, 0, 0, 0.07)'; g.lineWidth = 1;
    for (let x = 0; x < w; x += K * 0.8) { g.beginPath(); g.moveTo(x, cz - 0.8 * K); g.lineTo(x, cz + 0.8 * K); g.stroke(); }
    for (let y = 0; y < h; y += K * 0.8) { g.beginPath(); g.moveTo(cx - 0.8 * K, y); g.lineTo(cx + 0.8 * K, y); g.stroke(); }
    g.strokeStyle = 'rgba(0, 0, 0, 0.1)'; g.lineWidth = 2; g.beginPath(); g.arc(cx, cz, 2.2 * K, 0, 6.283); g.stroke();
    for (const [fx, fz] of [[0.14, 0.2], [0.86, 0.2], [0.14, 0.82], [0.86, 0.82], [0.3, 0.16], [0.7, 0.86]]) {
      const px = fx * w, pz = fz * h;
      chTeRR(g, px - 1.0 * K, pz - 0.6 * K, 2.0 * K, 1.2 * K, 0.22 * K); g.fillStyle = '#3d7645'; g.fill();
      chTeRR(g, px - 0.84 * K, pz - 0.44 * K, 1.68 * K, 0.88 * K, 0.14 * K); g.fillStyle = '#4a8851'; g.fill();
      for (let i = 0; i < 10; i++) { g.beginPath(); g.arc(px + (rs() * 2 - 1) * 0.7 * K, pz + (rs() * 2 - 1) * 0.32 * K, 2, 0, 6.283); g.fillStyle = i % 3 ? '#f2f2ee' : '#ffb3c4'; g.fill(); }
    }
    if (A.v === 'fountain') { g.beginPath(); g.arc(cx, cz, 1.45 * K, 0, 6.283); g.fillStyle = '#8d9399'; g.fill(); g.beginPath(); g.arc(cx, cz, 1.36 * K, 0, 6.283); g.fillStyle = '#b9bec3'; g.fill(); g.beginPath(); g.arc(cx, cz, 1.14 * K, 0, 6.283); g.fillStyle = '#5aa9d8'; g.fill();
      g.strokeStyle = 'rgba(255, 255, 255, 0.35)'; g.lineWidth = 1.5; for (const r of [0.45, 0.75, 1.0]) { g.beginPath(); g.arc(cx, cz, r * K, 0, 6.283); g.stroke(); } }
    else { g.fillStyle = '#8d9399'; g.fillRect(cx - 0.95 * K, cz - 0.95 * K, 1.9 * K, 1.9 * K); g.fillStyle = '#b9bec3'; g.fillRect(cx - 0.82 * K, cz - 0.82 * K, 1.64 * K, 1.64 * K); }
    g.strokeStyle = '#9aa0a5'; g.lineWidth = 5; g.strokeRect(2.5, 2.5, w - 5, h - 5);
  }
  function chTeCourt(g, w, h, K) {   // 농구장 — 줄은 그대로, 바닥은 청록빛 우레탄
    g.fillStyle = '#3d5f6e'; g.fillRect(0, 0, w, h); g.fillStyle = '#4f7b8c'; g.fillRect(0.35 * K, 0.35 * K, w - 0.7 * K, h - 0.7 * K);
    const cx = w / 2, by = 0.9 * K, kw = 1.7 * K, kd = 4.3 * K;
    g.fillStyle = '#44697a'; g.fillRect(cx - kw, by, kw * 2, kd);
    g.strokeStyle = '#f2f2ee'; g.lineWidth = 3; g.strokeRect(0.35 * K, 0.35 * K, w - 0.7 * K, h - 0.7 * K); g.strokeRect(cx - kw, by, kw * 2, kd);
    g.beginPath(); g.arc(cx, by + kd, 1.25 * K, 0, 6.283); g.stroke();
    g.beginPath(); g.arc(cx, by + 0.3 * K, 4.35 * K, 0.12, Math.PI - 0.12); g.stroke();
    g.beginPath(); g.arc(cx, by + 0.3 * K, 0.95 * K, 0, Math.PI); g.stroke();
  }
