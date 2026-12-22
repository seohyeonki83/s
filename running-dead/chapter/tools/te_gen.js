  function chWorldGenE(M, seed0) {              // c1642: 타입 E — 큰 단락 셋을 가로로 붙이고 (맞닿는 순환도로는 한 겹), 90° 눕힌 단락을 위아래로 한 장씩. 건널목 없음 · 네 귀퉁이와 바깥은 전부 산 · 가운데 단락 한가운데에서 시작
    let st = seed0 >>> 0; const rnd = () => { st = (st + 0x6D2B79F5) >>> 0; let t = st; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
    const ri = (n) => Math.floor(rnd() * n), R = M.ring;
    const SRC = M.zones.map(([x0, z0, x1, z1], zi) => ({ zi, x0, z0, w: x1 - x0, h: z1 - z0, big: z1 - z0 > 60 }));
    const bigs = SRC.filter((S) => S.big).map((S) => S.zi), s0 = ri(bigs.length), pick = (i) => bigs[(s0 + i) % bigs.length];   // 타입 A 큰 단락 원본들 — 이웃끼리 다른 것이 오게 번갈아
    const at = (S, k, f, x, z) => { let u = x - S.x0, v = z - S.z0, W = S.w, H = S.h; if (f) u = W - u; for (let i = 0; i < k; i++) { const t = u; u = H - v; v = t; const w = W; W = H; H = w; } return [u, v]; };   // chWorldBuild의 pt와 같은 변환 (단락 왼쪽 위에서 잰 자리)
    const mk = (si, k, f, g) => { const S = SRC[si]; return { si, k, f, W: k % 2 ? S.h : S.w, H: k % 2 ? S.w : S.h, g }; };
    const row = [mk(pick(1), 0, ri(2), 0), mk(pick(0), 0, ri(2), 4), mk(pick(1), 0, ri(2), 0)];   // 가로 셋 — 가로 대로가 한 줄로 이어지게 돌리지 않는다 (좌우 뒤집기만)
    let x = 0; for (const Z of row) { Z.x0 = x; Z.z0 = 0; Z.x1 = x + Z.W; Z.z1 = Z.H; x = Z.x1 - R; }   // 맞닿는 순환도로 한 겹 = 순환도로 폭만큼 겹친다
    const mid = row[1], Sm = SRC[mid.si], Am = M.ave[Sm.zi];
    const vx = mid.x0 + (Am.V ? at(Sm, mid.k, mid.f, Am.V.c, Sm.z0)[0] : mid.W / 2), hz = mid.z0 + (Am.H ? at(Sm, mid.k, mid.f, Sm.x0, Am.H.c)[1] : mid.H / 2);   // 가운데 단락의 세로 대로 · 가로 대로
    const tb = [0, 1].map((i) => { const Z = mk(pick(i), 1 + 2 * ri(2), ri(2), 0), S = SRC[Z.si], A = M.ave[S.zi], hx = A.H ? at(S, Z.k, Z.f, S.x0, A.H.c)[0] : Z.W / 2;   // 눕힌 단락 — 그 단락의 가로 대로(눕히면 세로)가 가운데 단락 세로 대로와 한 줄이 되게 옆으로 맞춘다
      Z.x0 = vx - hx; Z.x1 = Z.x0 + Z.W; if (i === 0) { Z.z1 = mid.z0 + R; Z.z0 = Z.z1 - Z.H; } else { Z.z0 = mid.z1 - R; Z.z1 = Z.z0 + Z.H; } return Z; });
    const list = [row[0], mid, row[2], tb[0], tb[1]], cx = (mid.x0 + mid.x1) / 2, cz = (mid.z0 + mid.z1) / 2;
    for (const Z of list) { Z.x0 -= cx; Z.x1 -= cx; Z.z0 -= cz; Z.z1 -= cz; }   // 가운데 단락 한가운데가 (0, 0)
    const out = chWorldBuild(Object.assign({}, M, { teLand: true }), SRC, list, [], seed0, rnd);
    out.startZ = [1]; out.typeE = { mid: 1 }; out.teStart = [vx - cx, hz - cz];
    return out;
  }
