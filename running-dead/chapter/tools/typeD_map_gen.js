const C = 5, RMAX = 7;
const ri = (n) => Math.floor(Math.random() * n), chance = (p) => Math.random() < p;
function gen() {
  for (let t = 0; t < 200000; t++) {
    const rooms = [{ r: 0, c: 2, n: false, lat: null, battle: false }], E = [];
    let entries = [2], ok = true, battles = 0, lastR = 0;
    for (let r = 1; r < RMAX && entries.length; r++) {
      lastR = r; const occ = new Map();
      for (const c of entries) occ.set(c, { r, c, n: false, lat: null, battle: false, entry: true });
      // lateral partner (group size <= 2)
      for (const c of [...entries]) { const A = occ.get(c); if (A.lat !== null || !chance(0.8)) continue; const d = chance(0.5) ? -1 : 1, c2 = c + d; if (c2 < 0 || c2 >= C) continue; if (occ.has(c2)) continue; if (occ.has(c2 + d) && occ.get(c2 + d).lat === null) {} const B = { r, c: c2, n: false, lat: c, battle: false, entry: false }; A.lat = c2; occ.set(c2, B); E.push([[r, c], [r, c2], 'w']); }
      if (occ.size > 5) { ok = false; break; }
      const last = r === RMAX - 1, next = [];
      for (const R of [...occ.values()]) {
        if (R.battle || (R.lat !== null && occ.get(R.lat) && occ.get(R.lat).battle)) continue;
        if (R.lat === null) { // single room with only entry
          if (last || (r >= 3 && chance(0.28))) {
            const sd = [R.c - 1, R.c + 1].filter((c2) => c2 >= 0 && c2 < C && !occ.has(c2));
            if (sd.length && chance(0.5)) { const c2 = sd[ri(sd.length)], B = { r, c: c2, n: false, lat: R.c, battle: true, entry: false }; R.lat = c2; occ.set(c2, B); E.push([[r, R.c], [r, c2], 'w']); battles++; continue; }
            R.battle = true; battles++; continue; }
          R.n = true; // entry + north
        } else if (!R.entry) R.n = true; // lateral-only room must go north
        else R.n = last ? false : chance(0.75); // entry room in pair: entry + lat (+north optional)
        if (last && R.n) { ok = false; }
      }
      // group must have a north exit
      for (const R of occ.values()) if (R.lat !== null && !R.n && !occ.get(R.lat).n && !R.battle && !occ.get(R.lat).battle) ok = false;
      if (!ok) break;
      for (const R of occ.values()) { rooms.push(R); if (R.n) { next.push(R.c); E.push([[r, R.c], [r + 1, R.c], 'n']); } }
      entries = next;
    }
    if (!ok || entries.length) continue;
    if (battles < 2 || battles > 4 || lastR < 5) continue; { const cnt = {}; for (const R of rooms) cnt[R.r] = (cnt[R.r] || 0) + 1; if (Math.max(...Object.values(cnt)) < 4) continue; }
    // start north edge
    E.push([[0, 2], [1, 2], 'n']);
    return { rooms, E, lastR };
  }
}

const SH = { sq: [[0,0]], h: [[0,0],[1,0]], v: [[0,0],[0,1]], L1: [[0,0],[1,0],[0,1]], L2: [[0,0],[1,0],[1,1]], L3: [[0,0],[0,1],[1,1]], L4: [[1,0],[0,1],[1,1]] };
const KEYS = Object.keys(SH);
const D4 = { n: [0, 1], s: [0, -1], e: [1, 0], w: [-1, 0] };
const PX = 5, PY = 5;
// cells adjacent inside room
const nb = (R, x, y) => Object.values(D4).filter(([dx, dy]) => R.set.has((x + dx) + ',' + (y + dy))).length;
const terms = (R) => R.cells.length === 1 || R.battle ? [R.cells[0]] : R.cells.filter(([x, y]) => nb(R, x, y) <= 1);
function realize(m, N = 60) {
  let BEST = null;
  for (let att = 0; att < N; att++) {
    const occ = new Map(), U = {}, rowOy = Array.from({ length: RMAX + 1 }, () => ri(2));
    for (const R of m.rooms) {
      const k = R.battle ? 'big' : R.r === 0 ? 'sq' : KEYS[ri(KEYS.length)];
      const sh = k === 'big' ? [[0,0],[1,0],[0,1],[1,1]] : SH[k];
      const w = Math.max(...sh.map((c) => c[0])) + 1, h = Math.max(...sh.map((c) => c[1])) + 1;
      const ox = R.c * PX + ri(PX - 1 - w + 1), oy = R.r * PY + Math.min(rowOy[R.r], PY - 1 - h);
      R.k = k; R.cells = sh.map(([a, b]) => [ox + a, oy + b]); R.set = new Set(R.cells.map((c) => c + ''));
      for (const c of R.cells) occ.set(c + '', R);
      U[R.r + ',' + R.c] = R; R.doors = []; R.used = new Set();
    }
    // roles: entry terminal / exit terminal
    const ins = new Map(); for (const [a, b, t] of m.E) { const A = U[a + ''], B = U[b + '']; if (t === 'n') ins.set(B, A); }
    for (const R of m.rooms) { const T = terms(R); R.T = T; R.ent = null; R.ex = null; }
    const cor = new Set(), lines = []; let fail = false, tot = 0, worst = 0, south = false;
    let OK = new Set(), ENDS = new Set(); const TOPY = Math.max(...m.rooms.flatMap((R) => R.cells.map((c) => c[1])));   // rooms a corridor may touch (its own two)
    const cost = (x, y) => { if (x < -1 || y < -1 || x > C * PX + 1 || y > TOPY) return Infinity; const k = x + ',' + y; if (occ.has(k) || cor.has(k)) return Infinity;
      for (const [dx, dy] of Object.values(D4)) { const q = (x + dx) + ',' + (y + dy); if (cor.has(q)) return Infinity; const o = occ.get(q); if (o && !(OK.has(o) && ENDS.has(k))) return Infinity; }
      return 1; };
    // Dijkstra with direction, from start cell s (outside door, dir d0) to goal cell g (outside door, must arrive moving dg)
    const route = (s, d0, g, dg, northLink) => {
      if (!isFinite(cost(...s)) || !isFinite(cost(...g))) return null;
      const x0 = Math.min(s[0], g[0]) - 3, x1 = Math.max(s[0], g[0]) + 3, y0 = Math.min(s[1], g[1]) - 3, y1 = Math.max(s[1], g[1]) + 3;
      const DN = ['n', 's', 'e', 'w'], key = (x, y, d) => ((x + 5) * 200 + (y + 5)) * 4 + d, dist = new Map(), prev = new Map();
      const H = []; const push = (v) => { H.push(v); let i = H.length - 1; while (i) { const p = (i - 1) >> 1; if (H[p][0] <= H[i][0]) break; [H[p], H[i]] = [H[i], H[p]]; i = p; } };
      const pop = () => { const t = H[0], l = H.pop(); if (H.length) { H[0] = l; let i = 0; for (;;) { const a = 2 * i + 1, b = a + 1; let m = i; if (a < H.length && H[a][0] < H[m][0]) m = a; if (b < H.length && H[b][0] < H[m][0]) m = b; if (m === i) break; [H[m], H[i]] = [H[i], H[m]]; i = m; } } return t; };
      const di = DN.indexOf(d0), gi = DN.indexOf(dg), k0 = key(s[0], s[1], di); dist.set(k0, 0); push([0, s[0], s[1], di]);
      while (H.length) { const [cd, x, y, d] = pop(); const k = key(x, y, d); if (cd > dist.get(k)) continue;
        if (x === g[0] && y === g[1] && d === gi) { const p = []; let q = k; while (q !== undefined) { const dd = q % 4, r = (q - dd) / 4; p.push([Math.floor(r / 200) - 5, (r % 200) - 5]); q = prev.get(q); } return p.reverse(); }
        for (let nd = 0; nd < 4; nd++) { const [dx, dy] = D4[DN[nd]]; const [px, py] = D4[DN[d]]; if (px === -dx && py === -dy) continue; const nx = x + dx, ny = y + dy; if (nx < x0 || nx > x1 || ny < y0 || ny > y1) continue; let c = cost(nx, ny); if (!isFinite(c)) continue;
          if (nd !== d) c += 8; if (DN[nd] === 's') c += 12;
          const nk = key(nx, ny, nd), v = cd + c; if (v < (dist.get(nk) ?? Infinity)) { dist.set(nk, v); prev.set(nk, k); push([v, nx, ny, nd]); } } }
      return null;
    };
    const free = (R, c, sides) => sides.filter((sd) => { const [dx, dy] = D4[sd]; return !R.set.has((c[0] + dx) + ',' + (c[1] + dy)) && !R.used.has(c + sd); });
    const opp = { n: 's', s: 'n', e: 'w', w: 'e' };
    // connect: A from its cell set ca with exit sides, B from its cell set cb with entry sides
    const connect = (A, cas, B, cbs, northLink) => {
      let best = null;
      for (const ca of cas) for (const sa of free(A, ca, ['n', 'e', 'w'])) for (const cb of cbs) for (const sb of free(B, cb, ['s', 'e', 'w'])) {
        const s = [ca[0] + D4[sa][0], ca[1] + D4[sa][1]], g = [cb[0] + D4[sb][0], cb[1] + D4[sb][1]]; ENDS = new Set([s + '', g + '']);
        OK = new Set([A, B]); if (s + '' === g + '') { if (!isFinite(cost(...s))) continue; const v = 0; if (!best || v < best.v) best = { v, p: [s], ca, sa, cb, sb }; continue; }
        OK = new Set([A, B]); const p = route(s, sa, g, opp[sb], northLink); if (!p) continue;
        { let st = false; for (let i = 0; i < p.length && !st; i++) for (let j = i + 2; j < p.length; j++) if (Math.abs(p[i][0] - p[j][0]) + Math.abs(p[i][1] - p[j][1]) === 1) { st = true; break; } if (st) continue; }
        let v = 0; for (let i = 1; i < p.length; i++) v += 1; for (let i = 2; i < p.length; i++) { const d1 = [p[i-1][0]-p[i-2][0], p[i-1][1]-p[i-2][1]], d2 = [p[i][0]-p[i-1][0], p[i][1]-p[i-1][1]]; if (d1 + '' !== d2 + '') v += 4; }
        if (D4[sa][0] !== 0 && northLink) v += 0.5;
        if (!best || v < best.v) best = { v, p, ca, sa, cb, sb };
      }
      if (!best) return false;
      let sth = 0; for (let i = 1; i < best.p.length; i++) if (best.p[i][1] < best.p[i - 1][1]) sth++; if (sth > 0) south = true;
      tot += best.v; worst = Math.max(worst, best.p.length / Math.max(1, Math.abs(best.p[0][0] - best.p[best.p.length - 1][0]) + Math.abs(best.p[0][1] - best.p[best.p.length - 1][1]) + 1));
      for (const c of best.p) cor.add(c + '');
      A.used.add(best.ca + best.sa); B.used.add(best.cb + best.sb);
      A.doors.push([best.ca, best.sa]); B.doors.push([best.cb, best.sb]);
      lines.push([[best.ca[0] + 0.5 + D4[best.sa][0] * 0.5, best.ca[1] + 0.5 + D4[best.sa][1] * 0.5], ...best.p.map(([x, y]) => [x + 0.5, y + 0.5]), [best.cb[0] + 0.5 + D4[best.sb][0] * 0.5, best.cb[1] + 0.5 + D4[best.sb][1] * 0.5]]);
      return best;
    };
    const pickEnt = (R, sx) => { if (R.ent) return; if (R.T.length === 1) { R.ent = R.ex = R.T[0]; return; } return null; };
    // order: by row, north-in first, then lateral, then north-out of that row
    const edges = m.E.map(([a, b, t]) => ({ A: U[a + ''], B: U[b + ''], t, r: a[0] })).sort((e, f) => e.r - f.r || (e.t === 'n') - (f.t === 'n'));
    // process row by row: north edges INTO row r happen at row r-1 sort slot; do explicit per-row
    for (let r = 0; r <= m.lastR && !fail; r++) {
      const rowRooms = m.rooms.filter((R) => R.r === r);
      // 1. north edges into this row (from row r-1): already done at end of previous row
      // 2. lateral edges in this row
      for (const e of edges.filter((e) => e.t !== 'n' && e.r === r)) {
        const X = ins.has(e.A) ? e.A : e.B, Y = X === e.A ? e.B : e.A; // X entered from south
        if (!X.ent) { X.ent = X.T[0]; }
        const xex = X.T.length > 1 ? X.T.filter((c) => c !== X.ent) : X.T;
        X.ex = xex[0];
        const res = connect(X, [X.ex], Y, Y.T, false); if (!res) { fail = true; break; }
        Y.ent = res.cb; Y.ex = Y.T.length > 1 ? Y.T.find((c) => c !== res.cb) : res.cb;
      }
      if (fail) break;
      // 3. north edges out of this row
      for (const e of edges.filter((e) => e.t === 'n' && e.r === r)) {
        const A = e.A, B = e.B;
        if (!A.ent) A.ent = A.T[0];
        if (!A.ex) A.ex = A.T.length > 1 ? A.T.find((c) => c !== A.ent) : A.ent;
        const res = connect(A, [A.ex], B, B.T, true); if (!res) { fail = true; break; }
        B.ent = res.cb; B.ex = B.T.length > 1 ? B.T.find((c) => c !== res.cb) : res.cb;
      }
    }
    if (fail) continue;
    // fix: rooms whose entry was decided by north link above — ensured. Validate each multi-cell non-battle room: doors on all terminals
    let bad = 0; for (const R of m.rooms) { if (R.battle || R.r === 0) continue; const ds = new Set(R.doors.map((d) => d[0] + '')); if (R.T.length > 1 && !R.T.every((t) => ds.has(t + ''))) bad++; }
    // first-room entry choice for start row: start room single
    if (bad) continue;
    if (worst > 2 || south) continue;
    if (!BEST || tot < BEST.tot) BEST = { lines, tot, worst, snap: m.rooms.map((R) => R.cells), dsnap: m.rooms.map((R) => R.doors.slice()) };
  }
  if (BEST) m.rooms.forEach((R, i) => { R.cells = BEST.snap[i]; R.doors = BEST.dsnap[i]; R.set = new Set(R.cells.map((c) => c + '')); });
  return BEST;
}
// partitions (breakable inner walls, like the tutorial maze rooms)
const SS = 26;
function parts(R, X, Y) {
  const OR = '#e8a33a', hasC = (x, y) => R.set.has(x + ',' + y); let s = '';
  const line = (x1, y1, x2, y2) => `<line x1="${X(x1)}" y1="${Y(y1)}" x2="${X(x2)}" y2="${Y(y2)}" stroke="${OR}" stroke-width="4" stroke-linecap="butt"/>`;
  // a wall from (x1,y1) to (x2,y2), axis aligned, optionally with a door gap
  const wall = (x1, y1, x2, y2, door) => { if (!door) return line(x1, y1, x2, y2); const L = Math.abs(x2 - x1) + Math.abs(y2 - y1), gw = 0.32, c = L * (0.3 + Math.random() * 0.4), a = c - gw / 2, b = c + gw / 2;
    const P = (t) => [x1 + (x2 - x1) * t / L, y1 + (y2 - y1) * t / L]; return line(...P(0), ...P(a)) + line(...P(b), ...P(L)); };
  const cand = [];   // [x1,y1,x2,y2]
  const n = R.cells.length;
  if (n === 1) { const [x, y] = R.cells[0]; cand.push(Math.random() < 0.5 ? [x + 0.5, y, x + 0.5, y + 1] : [x, y + 0.5, x + 1, y + 0.5]); }
  else if (n === 2) { const [[x, y]] = R.cells.slice().sort((p, q) => p[0] - q[0] || p[1] - q[1]); const hz = hasC(x + 1, y);
    for (const t of [0.5, 1, 1.5]) cand.push(hz ? [x + t, y, x + t, y + 1] : [x, y + t, x + 1, y + t]); }
  else { const cn = R.cells.find(([x, y]) => nb(R, x, y) === 2);
    for (const a of R.cells.filter((c) => c !== cn)) { const dx = a[0] - cn[0], dy = a[1] - cn[1];
      if (dx) { const bx = Math.max(a[0], cn[0]); cand.push([bx, a[1], bx, a[1] + 1], [a[0] + 0.5, a[1], a[0] + 0.5, a[1] + 1]); }
      else { const by = Math.max(a[1], cn[1]); cand.push([a[0], by, a[0] + 1, by], [a[0], a[1] + 0.5, a[0] + 1, a[1] + 0.5]); } } }
  const k = n === 1 ? (Math.random() < 0.5 ? 1 : 0) : n === 2 ? 1 + ri(3) : 1 + ri(3);
  const pick = cand.sort(() => Math.random() - 0.5).slice(0, Math.min(k, cand.length));
  for (const p of pick) s += wall(...p, Math.random() < 0.6);
  // closet: a small partition room in a cell corner whose two outer walls have no door
  if (n > 1 && Math.random() < 0.45) {
    const dset = new Set((R.doors || []).map(([c, sd]) => c + sd)), opts = [];
    for (const c of R.cells) for (const [sx, sy] of [['w', 's'], ['e', 's'], ['w', 'n'], ['e', 'n']]) {
      const outer = (sd) => { const [dx, dy] = D4[sd]; return !hasC(c[0] + dx, c[1] + dy) && !dset.has(c + sd); };
      if (outer(sx) && outer(sy)) opts.push([c, sx, sy]); }
    if (opts.length) { const [c, sx, sy] = opts[ri(opts.length)], q = 0.45;
      const x0 = sx === 'w' ? c[0] : c[0] + 1 - q, y0 = sy === 's' ? c[1] : c[1] + 1 - q, ix = sx === 'w' ? x0 + q : x0, iy = sy === 's' ? y0 + q : y0;
      s += `<rect x="${X(x0)}" y="${Y(y0 + q)}" width="${q * SS}" height="${q * SS}" fill="#5b6a82"/>`;
      const dv = Math.random() < 0.5;   // which inner side has the door
      s += wall(ix, y0, ix, y0 + q, dv) + wall(x0, iy, x0 + q, iy, !dv); } }
  return s;
}
function svg(m, Rz, ox, label) {
  const S = SS, maxY = Math.max(...m.rooms.flatMap((R) => R.cells.map((c) => c[1]))) + 2;
  const X = (x) => ox + 60 + x * S, Y = (y) => 40 + (maxY - y) * S;
  let s = `<text x="${ox + 24 + 10 * S}" y="26" fill="#cfd6e0" font-size="15" font-weight="800" text-anchor="middle">${label}</text>`;
  for (const pts of Rz.lines) for (const [x, y] of pts.slice(1, -1)) s += `<rect x="${X(x - 0.5)}" y="${Y(y + 0.5)}" width="${S + 0.5}" height="${S + 0.5}" fill="#6a5a45"/>`;
  for (const R of m.rooms) {
    const col = R.r === 0 ? '#3fbf6a' : R.battle ? '#e0313f' : '#3d4b63';
    for (const [x, y] of R.cells) s += `<rect x="${X(x)}" y="${Y(y + 1)}" width="${S + 0.5}" height="${S + 0.5}" fill="${col}"/>`;
    if (!R.battle && R.r !== 0) s += parts(R, X, Y);
    const cx = R.cells.reduce((a, c) => a + c[0], 0) / R.cells.length + 0.5, cy = R.cells.reduce((a, c) => a + c[1], 0) / R.cells.length + 0.5;
    if (R.r === 0 || R.battle) s += `<text x="${X(cx)}" y="${Y(cy) + 4}" fill="#fff" font-size="15" font-weight="800" text-anchor="middle">${R.r === 0 ? '시작' : '결전'}</text>`;
  }
  return [s, 40 + maxY * S + 20];
}
function one() { for (;;) { const m = gen(); const z = realize(m); if (z) return [m, z]; } }
if (process.argv[2] === 'chk') { let fails = 0, tot = 0, w = []; for (let i = 0; i < 40; i++) { const m = gen(); tot++; const z = realize(m); if (!z) fails++; else w.push(z.worst); } w.sort((a, b) => a - b); console.log('fail', fails, '/', tot, 'detour median', w[w.length >> 1].toFixed(1), 'max', w[w.length - 1].toFixed(1)); process.exit(0); }
const W = 2, PW = 740; let out = '', HH = 0;
for (let i = 0; i < W; i++) { const [m, z] = one(); const [s, h] = svg(m, z, i * PW, '예시 ' + (i + 1)); out += s; HH = Math.max(HH, h); }
HH += 30;
out = `<svg xmlns="http://www.w3.org/2000/svg" width="${W * PW}" height="${HH}"><rect width="100%" height="100%" fill="#151a21"/>${out}<text x="20" y="${HH - 12}" fill="#9aa6b8" font-size="15">↑ 북쪽 진행 · 칸 한 개 = 보스 크기 · 결전 = 2×2 · 갈색 바닥 = 복도 (폭 = 방 폭) · 남색 바닥 = 방 · 주황 = 칸막이 (부술 수 있는 벽 · 끊긴 곳 = 문 · 밝은 작은 칸 = 칸막이 방)</text></svg>`;
(async () => { const { chromium } = require('playwright'); const b = await chromium.launch(); const p = await b.newPage({ deviceScaleFactor: 2, viewport: { width: W * PW, height: HH } }); await p.setContent('<body style="margin:0">' + out + '</body>'); await p.screenshot({ path: '/home/user/s/running-dead/chapter/tools/typeD_map.png' }); await b.close(); })();
