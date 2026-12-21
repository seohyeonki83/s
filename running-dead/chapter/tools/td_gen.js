  function chWorldGenD(M) {   /* c1614: 타입 D — 연구소 갈래 맵. 칸 한 개 = 보스 크기 (방 폭 = 복도 폭). 북쪽으로 6줄 · 줄마다 방 5개까지 · 남쪽 구멍 없음 · 끝에 결전의 방. 방 · 복도는 칸마다 네모 (벽은 아무도 못 부순다) · 방과 복도 사이는 좁은 문 (부숴야 열린다) */
    const U = CH_TD_U, C = 5, RMAX = 7, PX = 5, PY = 5, R = Math.random, ri = (n) => Math.floor(R() * n), chance = (p) => R() < p;
    const SH = { sq: [[0, 0]], h: [[0, 0], [1, 0]], v: [[0, 0], [0, 1]], L1: [[0, 0], [1, 0], [0, 1]], L2: [[0, 0], [1, 0], [1, 1]], L3: [[0, 0], [0, 1], [1, 1]], L4: [[1, 0], [0, 1], [1, 1]] }, KEYS = Object.keys(SH);
    const D4 = { n: [0, 1], s: [0, -1], e: [1, 0], w: [-1, 0] }, opp = { n: 's', s: 'n', e: 'w', w: 'e' };
    const gen = () => {   // 갈래 그래프 — 줄마다 방 (옆방 짝 · 북쪽 출구 · 결전의 방)
      for (let t = 0; t < 200000; t++) {
        const rooms = [{ r: 0, c: 2, n: false, lat: null, battle: false }], E = []; let entries = [2], ok = true, battles = 0, lastR = 0;
        for (let r = 1; r < RMAX && entries.length; r++) {
          lastR = r; const occ = new Map();
          for (const c of entries) occ.set(c, { r, c, n: false, lat: null, battle: false, entry: true });
          for (const c of [...entries]) { const A = occ.get(c); if (A.lat !== null || !chance(0.8)) continue; const d = chance(0.5) ? -1 : 1, c2 = c + d; if (c2 < 0 || c2 >= C || occ.has(c2)) continue; A.lat = c2; occ.set(c2, { r, c: c2, n: false, lat: c, battle: false, entry: false }); E.push([[r, c], [r, c2], 'w']); }
          if (occ.size > 5) { ok = false; break; }
          const last = r === RMAX - 1, next = [];
          for (const Q of [...occ.values()]) {
            if (Q.battle || (Q.lat !== null && occ.get(Q.lat) && occ.get(Q.lat).battle)) continue;
            if (Q.lat === null) {
              if (last || (r >= 3 && chance(0.28))) {
                const sd = [Q.c - 1, Q.c + 1].filter((c2) => c2 >= 0 && c2 < C && !occ.has(c2));
                if (sd.length && chance(0.5)) { const c2 = sd[ri(sd.length)]; Q.lat = c2; occ.set(c2, { r, c: c2, n: false, lat: Q.c, battle: true, entry: false }); E.push([[r, Q.c], [r, c2], 'w']); battles++; continue; }
                Q.battle = true; battles++; continue; }
              Q.n = true;
            } else if (!Q.entry) Q.n = true;
            else Q.n = last ? false : chance(0.75);
            if (last && Q.n) ok = false;
          }
          for (const Q of occ.values()) if (Q.lat !== null && !Q.n && !occ.get(Q.lat).n && !Q.battle && !occ.get(Q.lat).battle) ok = false;   // 짝마다 북쪽 출구나 결전의 방 — 갇히지 않게
          if (!ok) break;
          for (const Q of occ.values()) { rooms.push(Q); if (Q.n) { next.push(Q.c); E.push([[r, Q.c], [r + 1, Q.c], 'n']); } }
          entries = next;
        }
        if (!ok || entries.length) continue;
        if (battles < 2 || battles > 4 || lastR < 5) continue; { const cnt = {}; for (const Q of rooms) cnt[Q.r] = (cnt[Q.r] || 0) + 1; if (Math.max(...Object.values(cnt)) < 4) continue; }
        E.push([[0, 2], [1, 2], 'n']);
        return { rooms, E, lastR };
      }
      return null;
    };
    const nb = (Q, x, y) => Object.values(D4).filter(([dx, dy]) => Q.set.has((x + dx) + ',' + (y + dy))).length;
    const terms = (Q) => Q.cells.length === 1 || Q.battle ? [Q.cells[0]] : Q.cells.filter(([x, y]) => nb(Q, x, y) <= 1);   // 긴 방 · ㄱ자 방의 양 끝 칸
    const realize = (m, N) => {   // 방 모양 · 자리 + 복도 길 찾기 (복도 = 칸 폭 · 남쪽으로 안 내려감 · 남의 방 · 복도에 안 붙음)
      let BEST = null;
      for (let att = 0; att < N; att++) {
        const occ = new Map(), Ux = {}, rowOy = Array.from({ length: RMAX + 1 }, () => ri(2));
        for (const Q of m.rooms) {
          const k = Q.battle ? 'big' : Q.r === 0 ? 'sq' : KEYS[ri(KEYS.length)], sh = k === 'big' ? [[0, 0], [1, 0], [0, 1], [1, 1]] : SH[k];
          const w = Math.max(...sh.map((c) => c[0])) + 1, h = Math.max(...sh.map((c) => c[1])) + 1, ox = Q.c * PX + ri(PX - w), oy = Q.r * PY + Math.min(rowOy[Q.r], PY - 1 - h);
          Q.cells = sh.map(([a, b]) => [ox + a, oy + b]); Q.set = new Set(Q.cells.map((c) => c + '')); for (const c of Q.cells) occ.set(c + '', Q);
          Ux[Q.r + ',' + Q.c] = Q; Q.doors = []; Q.used = new Set();
        }
        const ins = new Map(); for (const [a, b, t] of m.E) if (t === 'n') ins.set(Ux[b + ''], Ux[a + '']);
        for (const Q of m.rooms) { Q.T = terms(Q); Q.ent = null; Q.ex = null; }
        const cor = new Set(), links = []; let fail = false, tot = 0, worst = 0, south = false, OK = new Set(), ENDS = new Set();
        const TOPY = Math.max(...m.rooms.flatMap((Q) => Q.cells.map((c) => c[1])));
        const D4V = Object.values(D4), GW = C * PX + 4, GH = 64, BG = new Uint8Array(GW * GH);
        const base = () => { for (let x = -2; x < GW - 2; x++) for (let y = -2; y < GH - 2; y++) { const k = x + ',' + y; let b = 0;   // 0 = 빈칸 · 1 = 막힘 · 2 = 방 옆 (끝 칸이면 따로 따짐)
            if (occ.has(k) || cor.has(k)) b = 1; else for (const [dx, dy] of D4V) { const q = (x + dx) + ',' + (y + dy); if (cor.has(q)) { b = 1; break; } if (occ.has(q)) b = 2; }
            BG[(x + 2) * GH + y + 2] = b; } };
        const corAdd = (x, y) => { cor.add(x + ',' + y); BG[(x + 2) * GH + y + 2] = 1; for (const [dx, dy] of D4V) { const X = x + dx + 2, Y = y + dy + 2; if (X >= 0 && X < GW && Y >= 0 && Y < GH) BG[X * GH + Y] = 1; } };
        const cost = (x, y) => { if (x < -1 || y < -1 || x > C * PX + 1 || y > TOPY) return Infinity; const k = x + ',' + y; if (occ.has(k) || cor.has(k)) return Infinity;
          for (const [dx, dy] of D4V) { const q = (x + dx) + ',' + (y + dy); if (cor.has(q)) return Infinity; const o = occ.get(q); if (o && !(OK.has(o) && ENDS.has(k))) return Infinity; }
          return 1; };
        const route = (s, d0, g, dg) => {   // 길 찾기 (꺾을 때 +8 · 남쪽 +12)
          const cst = (x, y) => { if (x < -1 || y < -1 || x > GW - 3 || y > TOPY) return Infinity; const b = BG[(x + 2) * GH + y + 2]; return b === 0 ? 1 : b === 1 || !ENDS.has(x + ',' + y) ? Infinity : cost(x, y); };
          if (!isFinite(cst(...s)) || !isFinite(cst(...g))) return null;
          const x0 = Math.min(s[0], g[0]) - 3, x1 = Math.max(s[0], g[0]) + 3, y0 = Math.min(s[1], g[1]) - 3, y1 = Math.max(s[1], g[1]) + 3, BW = x1 - x0 + 1, BH = y1 - y0 + 1;
          const DN = ['n', 's', 'e', 'w'], DX = DN.map((d) => D4[d][0]), DY = DN.map((d) => D4[d][1]), key = (x, y, d) => ((x - x0) * BH + (y - y0)) * 4 + d;
          const dist = new Float64Array(BW * BH * 4).fill(Infinity), prev = new Int32Array(BW * BH * 4).fill(-1), CC = new Float64Array(BW * BH).fill(-1), HV = [], HK = [];
          const push = (v, k) => { HV.push(v); HK.push(k); let i = HV.length - 1; while (i) { const q = (i - 1) >> 1; if (HV[q] <= HV[i]) break; [HV[q], HV[i]] = [HV[i], HV[q]]; [HK[q], HK[i]] = [HK[i], HK[q]]; i = q; } };
          const pop = () => { const k = HK[0], lv = HV.pop(), lk = HK.pop(); if (HV.length) { HV[0] = lv; HK[0] = lk; let i = 0; for (;;) { const a = 2 * i + 1, b = a + 1; let q = i; if (a < HV.length && HV[a] < HV[q]) q = a; if (b < HV.length && HV[b] < HV[q]) q = b; if (q === i) break; [HV[q], HV[i]] = [HV[i], HV[q]]; [HK[q], HK[i]] = [HK[i], HK[q]]; i = q; } } return k; };
          const di = DN.indexOf(d0), gi = DN.indexOf(dg), k0 = key(s[0], s[1], di), kg = key(g[0], g[1], gi); dist[k0] = 0; push(0, k0);
          while (HV.length) { const cd = HV[0], k = pop(); if (cd > dist[k]) continue;
            if (k === kg) { const p = []; let q = k; while (q >= 0) { const r4 = q >> 2; p.push([Math.floor(r4 / BH) + x0, (r4 % BH) + y0]); q = prev[q]; } return p.reverse(); }
            const d = k & 3, r4 = k >> 2, x = Math.floor(r4 / BH) + x0, y = (r4 % BH) + y0;
            for (let nd = 0; nd < 4; nd++) { if (DX[d] === -DX[nd] && DY[d] === -DY[nd]) continue; const nx = x + DX[nd], ny = y + DY[nd]; if (nx < x0 || nx > x1 || ny < y0 || ny > y1) continue;
              const ci = (nx - x0) * BH + (ny - y0); let c = CC[ci]; if (c < 0) { c = cst(nx, ny); CC[ci] = c; } if (c === Infinity) continue;
              if (nd !== d) c += 8; if (nd === 1) c += 12;
              const nk = ci * 4 + nd, v = cd + c; if (v < dist[nk]) { dist[nk] = v; prev[nk] = k; push(v, nk); } } }
          return null;
        };
        const free = (Q, c, sides) => sides.filter((sd) => { const [dx, dy] = D4[sd]; return !Q.set.has((c[0] + dx) + ',' + (c[1] + dy)) && !Q.used.has(c + sd); });
        const connect = (A, cas, B, cbs) => {   // A 출구 끝 칸 (북 · 동 · 서) → B 입구 끝 칸 (남 · 동 · 서)
          let best = null;
          const CB = [];
          for (const ca of cas) for (const sa of free(A, ca, ['n', 'e', 'w'])) for (const cb of cbs) for (const sb of free(B, cb, ['s', 'e', 'w'])) {
            const s = [ca[0] + D4[sa][0], ca[1] + D4[sa][1]], g = [cb[0] + D4[sb][0], cb[1] + D4[sb][1]]; CB.push([Math.abs(s[0] - g[0]) + Math.abs(s[1] - g[1]), ca, sa, cb, sb, s, g]); }
          CB.sort((a, b) => a[0] - b[0]);
          for (const [lb, ca, sa, cb, sb, s, g] of CB) { if (best && best.v <= lb + 1) break; ENDS = new Set([s + '', g + '']); OK = new Set([A, B]);
            if (s + '' === g + '') { if (!isFinite(cost(...s))) continue; if (!best || best.v > 0) best = { v: 0, p: [s], ca, sa, cb, sb }; continue; }
            const p = route(s, sa, g, opp[sb]); if (!p) continue;
            let st = false; for (let i = 0; i < p.length && !st; i++) for (let j = i + 2; j < p.length; j++) if (Math.abs(p[i][0] - p[j][0]) + Math.abs(p[i][1] - p[j][1]) === 1) { st = true; break; } if (st) continue;   // 복도가 자기 몸에 붙지 않게
            let v = p.length; for (let i = 2; i < p.length; i++) if (p[i - 1][0] - p[i - 2][0] !== p[i][0] - p[i - 1][0] || p[i - 1][1] - p[i - 2][1] !== p[i][1] - p[i - 1][1]) v += 4;
            if (!best || v < best.v) best = { v, p, ca, sa, cb, sb };
          }
          if (!best) return null;
          for (let i = 1; i < best.p.length; i++) if (best.p[i][1] < best.p[i - 1][1]) south = true;
          tot += best.v; worst = Math.max(worst, best.p.length / Math.max(1, Math.abs(best.p[0][0] - best.p[best.p.length - 1][0]) + Math.abs(best.p[0][1] - best.p[best.p.length - 1][1]) + 1));
          for (const c of best.p) corAdd(c[0], c[1]); A.used.add(best.ca + best.sa); B.used.add(best.cb + best.sb); A.doors.push([best.ca, best.sa]); B.doors.push([best.cb, best.sb]);
          links.push(best); return best;
        };
        base();
        const edges = m.E.map(([a, b, t]) => ({ A: Ux[a + ''], B: Ux[b + ''], t, r: a[0] }));
        for (let r = 0; r <= m.lastR && !fail; r++) {
          for (const e of edges.filter((q) => q.t !== 'n' && q.r === r)) {   // 옆방
            const X = ins.has(e.A) ? e.A : e.B, Y = X === e.A ? e.B : e.A;
            if (!X.ent) X.ent = X.T[0]; X.ex = X.T.length > 1 ? X.T.find((c) => c !== X.ent) : X.T[0];
            const res = connect(X, [X.ex], Y, Y.T); if (!res) { fail = true; break; }
            Y.ent = res.cb; Y.ex = Y.T.length > 1 ? Y.T.find((c) => c !== res.cb) : res.cb;
          }
          if (fail) break;
          for (const e of edges.filter((q) => q.t === 'n' && q.r === r)) {   // 북쪽
            const A = e.A, B = e.B; if (!A.ent) A.ent = A.T[0]; if (!A.ex) A.ex = A.T.length > 1 ? A.T.find((c) => c !== A.ent) : A.ent;
            const res = connect(A, [A.ex], B, B.T); if (!res) { fail = true; break; }
            B.ent = res.cb; B.ex = B.T.length > 1 ? B.T.find((c) => c !== res.cb) : res.cb;
          }
        }
        if (fail || south || worst > 2) continue;
        if (m.rooms.some((Q) => !Q.battle && Q.r > 0 && Q.T.length > 1 && !Q.T.every((t) => Q.doors.some((d) => d[0] + '' === t + '')))) continue;   // 양 끝 칸마다 문
        if (!BEST || tot < BEST.tot) BEST = { tot, links: links.map((q) => ({ p: q.p, ca: q.ca, sa: q.sa, cb: q.cb, sb: q.sb })), cells: m.rooms.map((Q) => Q.cells), doors: m.rooms.map((Q) => Q.doors.slice()) };
        if (BEST) break;
      }
      return BEST;
    };
    let m = null, Z = null;
    for (let t = 0; t < 400 && !Z; t++) { m = gen(); if (m) Z = realize(m, 12); }
    const b = M.b, wx = (gx) => (gx + 0.5) * U, wz = (gy) => -(gy + 0.5) * U, add = (gx, gy, t, open, ow, locks, kind) => b.push({ x: wx(gx), z: wz(gy), w: U, d: U, doors: [], open, ow, locks, kinds: {}, local: b.length, block: -1, t, zone: 0, tdK: kind });
    M.tdFloor = []; M.tdArrows = [];
    m.rooms.forEach((Q, i) => {   // 방 — 칸마다 네모. 같은 방 칸끼리는 통째로 트이고, 복도 쪽은 좁은 문 자리
      const cells = Z.cells[i], set = new Set(cells.map((c) => c + '')), kind = Q.r === 0 ? 'start' : Q.battle ? 'battle' : 'room';
      for (const c of cells) { const open = [], ow = {};
        for (const sd of ['n', 's', 'e', 'w']) { if (set.has((c[0] + D4[sd][0]) + ',' + (c[1] + D4[sd][1]))) { open.push(sd); ow[sd] = U; } else if (Z.doors[i].some((d) => d[0] + '' === c + '' && d[1] === sd)) open.push(sd); }
        add(c[0], c[1], 'lab', open, ow, [], kind); M.tdFloor.push([wx(c[0]), wz(c[1]), kind]); }
      if (Q.r === 0) M.tdStart = [wx(cells[0][0]), wz(cells[0][1])];
    });
    for (const L of Z.links) {   // 복도 — 칸 폭. 양 끝은 방 쪽으로 잠긴 문
      const p = L.p;
      p.forEach((c, i) => { const open = [], ow = {}, locks = [];
        for (const q of [p[i - 1], p[i + 1]]) if (q) { const sd = Object.keys(D4).find((k) => D4[k][0] === q[0] - c[0] && D4[k][1] === q[1] - c[1]); open.push(sd); ow[sd] = U; }
        if (i === 0) locks.push(opp[L.sa]); if (i === p.length - 1) locks.push(opp[L.sb]);
        add(c[0], c[1], 'labc', open, ow, locks, 'cor'); M.tdFloor.push([wx(c[0]), wz(c[1]), 'cor']);
        const dx = (p[i + 1] ? p[i + 1][0] : c[0] - D4[L.sb][0]) - c[0], dy = (p[i + 1] ? p[i + 1][1] : c[1] - D4[L.sb][1]) - c[1];
        if (i % 2 === 0 || (p[i - 1] && (c[0] - p[i - 1][0] !== dx || c[1] - p[i - 1][1] !== dy))) M.tdArrows.push([wx(c[0]), wz(c[1]), dx, -dy]);   // 진행 방향 화살표 (두 칸에 하나 + 꺾이는 칸)
      });
    }
    const xs = b.map((q) => q.x), zs = b.map((q) => q.z);
    M.mm = { x0: Math.min(...xs) - U, z0: Math.min(...zs) - U, x1: Math.max(...xs) + U, z1: Math.max(...zs) + U };
    return M;
  }
