  function chWorldGenD(M) {   /* c1623: 복도 1~5칸 섞임 · 옆방 가로 문 · 복도 중간 갈래 · 칸막이 */   /* c1614: 타입 D — 연구소 갈래 맵. 칸 한 개 = 보스 크기 (방 폭 = 복도 폭). 북쪽으로 6줄 · 줄마다 방 5개까지 · 남쪽 구멍 없음 · 끝에 결전의 방. 방 · 복도는 칸마다 네모 (벽은 아무도 못 부순다) · 방과 복도 사이는 좁은 문 (부숴야 열린다) */
    const U = CH_TD_U, TDL0 = 3 /* c1624: 복도 3분의 1 줄임 (최대 5 → 3칸 · 평균 3.4 → 2.4칸) */, C = 5, RMAX = 7, PX = 5, PY = 5, R = Math.random, ri = (n) => Math.floor(R() * n), chance = (p) => R() < p;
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
    let TDL = TDL0; const GH0 = 58; const realize = (m, N) => {   // 방 모양 · 자리 + 복도 길 찾기 (복도 = 칸 폭 · 남쪽으로 안 내려감 · 남의 방 · 복도에 안 붙음)
      let BEST = null;
      for (let att = 0; att < N; att++) {
        const occ = new Map(), Ux = {};   /* c1623: 방을 먼저 깔지 않고, 복도 길이 (1~TDL칸 · 꺾임 0~1번) 를 먼저 정하고 그 끝에 방을 붙인다 — 복도가 짧은 것 · 중간 · 긴 것 섞이고 최대 TDL칸 */
        for (const Q of m.rooms) { Ux[Q.r + ',' + Q.c] = Q; Q.doors = []; Q.used = new Set(); Q.cells = null; Q.set = new Set(); Q.T = []; Q.ent = null; Q.ex = null; }
        const ins = new Map(); for (const [a, b, t] of m.E) if (t === 'n') ins.set(Ux[b + ''], Ux[a + '']);
        const cor = new Set(), links = []; let fail = false, tot = 0, worst = 0, south = false, OK = new Set(), ENDS = new Set();
        let TOPY = GH0; let OVR = null;
        const D4V = Object.values(D4), GW = C * PX + 4, GH = 64, BG = new Uint8Array(GW * GH);
        const base = () => { for (let x = -2; x < GW - 2; x++) for (let y = -2; y < GH - 2; y++) { const k = x + ',' + y; let b = 0;   // 0 = 빈칸 · 1 = 막힘 · 2 = 방 옆 (끝 칸이면 따로 따짐)
            if (occ.has(k) || cor.has(k)) b = 1; else for (const [dx, dy] of D4V) { const q = (x + dx) + ',' + (y + dy); if (cor.has(q)) { b = 1; break; } if (occ.has(q)) b = 2; }
            BG[(x + 2) * GH + y + 2] = b; } };
        const corAdd = (x, y) => { cor.add(x + ',' + y); BG[(x + 2) * GH + y + 2] = 1; for (const [dx, dy] of D4V) { const X = x + dx + 2, Y = y + dy + 2; if (X >= 0 && X < GW && Y >= 0 && Y < GH) BG[X * GH + Y] = 1; } };
        const cost = (x, y) => { if (x < -1 || y < -1 || x > C * PX + 1 || y > TOPY) return Infinity; const k = x + ',' + y; if (occ.has(k) || cor.has(k)) return Infinity;
          for (const [dx, dy] of D4V) { const q = (x + dx) + ',' + (y + dy); if (cor.has(q)) return Infinity; const o = occ.get(q); if (o && !(OK.has(o) && ENDS.has(k))) return Infinity; }
          return 1; };
        const route = (s, d0, g, dg) => {   // 길 찾기 (꺾을 때 +8 · 남쪽 +12)
          const cst = (x, y) => { if (OVR) { const o = OVR.get(x + ',' + y); if (o !== undefined) return o; } if (x < -1 || y < -1 || x > GW - 3 || y > TOPY) return Infinity; const b = BG[(x + 2) * GH + y + 2]; return b === 0 ? 1 : b === 1 || !ENDS.has(x + ',' + y) ? Infinity : cost(x, y); };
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
        const connect = (A, cas, B, cbs, SA = ['n', 'e', 'w'], SB = ['s', 'e', 'w']) => {   // A 출구 끝 칸 (북 · 동 · 서) → B 입구 끝 칸 (남 · 동 · 서) · c1623: 복도는 TDL칸까지
          let best = null;
          const CB = [];
          for (const ca of cas) for (const sa of free(A, ca, SA)) for (const cb of cbs) for (const sb of free(B, cb, SB)) {
            const s = [ca[0] + D4[sa][0], ca[1] + D4[sa][1]], g = [cb[0] + D4[sb][0], cb[1] + D4[sb][1]]; const md = Math.abs(s[0] - g[0]) + Math.abs(s[1] - g[1]); if (md + 1 <= TDL) CB.push([md, ca, sa, cb, sb, s, g]); }
          CB.sort((a, b) => a[0] - b[0]);
          for (const [lb, ca, sa, cb, sb, s, g] of CB) { if (best && best.v <= lb + 1) break; ENDS = new Set([s + '', g + '']); OK = new Set([A, B]);
            if (s + '' === g + '') { if (!isFinite(cost(...s))) continue; if (!best || best.v > 0) best = { v: 0, p: [s], ca, sa, cb, sb }; continue; }
            const p = route(s, sa, g, opp[sb]); if (!p || p.length > TDL) continue;
            let st = false; for (let i = 0; i < p.length && !st; i++) for (let j = i + 2; j < p.length; j++) if (Math.abs(p[i][0] - p[j][0]) + Math.abs(p[i][1] - p[j][1]) === 1) { st = true; break; } if (st) continue;   // 복도가 자기 몸에 붙지 않게
            let v = p.length; for (let i = 2; i < p.length; i++) if (p[i - 1][0] - p[i - 2][0] !== p[i][0] - p[i - 1][0] || p[i - 1][1] - p[i - 2][1] !== p[i][1] - p[i - 1][1]) v += 4;
            if (!best || v < best.v) best = { v, p, ca, sa, cb, sb };
          }
          if (!best) return null;
          for (let i = 1; i < best.p.length; i++) if (best.p[i][1] < best.p[i - 1][1]) south = true;
          tot += best.v; worst = Math.max(worst, best.p.length / Math.max(1, Math.abs(best.p[0][0] - best.p[best.p.length - 1][0]) + Math.abs(best.p[0][1] - best.p[best.p.length - 1][1]) + 1));
          for (const c of best.p) corAdd(c[0], c[1]); A.used.add(best.ca + best.sa); B.used.add(best.cb + best.sb); A.doors.push([best.ca, best.sa]); B.doors.push([best.cb, best.sb]);
          best.A = A; best.B = B; links.push(best); return best;
        };
        const XMAX = C * PX - 1, put = (Q, cells, T, ent) => { Q.cells = cells; Q.set = new Set(cells.map((c) => c + '')); for (const c of cells) occ.set(c + '', Q); Q.T = T; Q.ent = ent; Q.ex = T.length > 1 ? T.find((c) => c + '' !== ent + '') : ent; };
        const place = (A, B, first, second, valid) => {   // A 출구 → 복도 → B 자리 (남의 방 · 복도에 안 붙게)
          for (let tr = 0; tr < 40; tr++) {
            const sides = free(A, A.ex, first); if (!sides.length) return null;
            const sa = sides[ri(sides.length)], L = 1 + ri(TDL); let d2 = sa, a1 = L;
            if (L >= 2) { const o = second(sa); if (o) { d2 = o; a1 = 1 + ri(L - 1); } }
            if (!valid(sa, d2)) continue;
            const p = []; let x = A.ex[0], y = A.ex[1]; for (let i = 0; i < L; i++) { const d = i < a1 ? sa : d2; x += D4[d][0]; y += D4[d][1]; p.push([x, y]); }
            const cb = [x + D4[d2][0], y + D4[d2][1]], sb = opp[d2], PS = new Set(p.map((c) => c + '')), g = p[L - 1] + '';
            if (Math.abs(cb[0] - (B.c * PX + 2)) > 3) continue;   // 세로줄 순서 유지 (옆방이 뒤바뀌지 않게)
            let bad = false;
            for (let i = 0; i < L && !bad; i++) { const c = p[i], k = c + ''; if (c[0] < 0 || c[0] > XMAX || c[1] < 0 || c[1] > GH0 || occ.has(k) || cor.has(k)) { bad = true; break; }
              for (const [dx, dy] of D4V) { const q = (c[0] + dx) + ',' + (c[1] + dy); if (cor.has(q)) { bad = true; break; } const o = occ.get(q); if (o && !(i === 0 && o === A)) { bad = true; break; } } }
            if (bad) continue;
            const sh = B.battle ? [[0, 0], [1, 0], [0, 1], [1, 1]] : SH[KEYS[ri(KEYS.length)]], SS = new Set(sh.map((c) => c + ''));
            const tm = B.battle ? sh : sh.length === 1 ? sh : sh.filter(([u, v]) => Object.values(D4).filter(([dx, dy]) => SS.has((u + dx) + ',' + (v + dy))).length <= 1);
            const t0 = tm[ri(tm.length)], cells = sh.map(([u, v]) => [u - t0[0] + cb[0], v - t0[1] + cb[1]]);
            for (const c of cells) { const k = c + ''; if (c[0] < 0 || c[0] > XMAX || c[1] < 0 || c[1] > GH0 || occ.has(k) || cor.has(k) || PS.has(k)) { bad = true; break; }
              for (const [dx, dy] of D4V) { const q = (c[0] + dx) + ',' + (c[1] + dy); if (cor.has(q) || (occ.has(q) && occ.get(q) !== B)) { bad = true; break; } if (PS.has(q) && !(k === cb + '' && q === g)) { bad = true; break; } } if (bad) break; }
            if (bad) continue;
            const ent = cells.find((c) => c + '' === cb + ''), CS = new Set(cells.map((c) => c + ''));
            const T = B.battle ? [ent] : cells.length === 1 ? cells : cells.filter(([u, v]) => Object.values(D4).filter(([dx, dy]) => CS.has((u + dx) + ',' + (v + dy))).length <= 1);
            put(B, cells, T, ent); for (const c of p) cor.add(c + '');
            A.used.add(A.ex + sa); B.used.add(ent + sb); A.doors.push([A.ex, sa]); B.doors.push([ent, sb]); tot += L;
            const lk = { p, ca: A.ex, sa, cb: ent, sb, A, B }; links.push(lk); return lk;
          }
          return null;
        };
        { const S0 = m.rooms[0], c0 = [S0.c * PX + 2, 0]; put(S0, [c0], [c0], c0); }
        const edges = m.E.map(([a, b, t]) => ({ A: Ux[a + ''], B: Ux[b + ''], t, r: a[0] }));
        for (let r = 0; r <= m.lastR && !fail; r++) {
          for (const e of edges.filter((q) => q.t !== 'n' && q.r === r)) {   // 옆방
            const X = ins.has(e.A) ? e.A : e.B, Y = X === e.A ? e.B : e.A, tw = Y.c > X.c ? 'e' : 'w';
            if (!place(X, Y, [tw, 'n'], (sa) => sa === 'n' ? tw : chance(0.5) ? 'n' : null, (sa, d2) => sa === tw || d2 === tw)) { fail = true; break; }
          }
          if (fail) break;
          for (const e of edges.filter((q) => q.t === 'n' && q.r === r)) {   // 북쪽
            if (!place(e.A, e.B, ['n', 'e', 'w'], (sa) => sa === 'n' ? (chance(0.4) ? (chance(0.5) ? 'e' : 'w') : null) : 'n', (sa, d2) => sa === 'n' || d2 === 'n')) { fail = true; break; }
          }
        }
        if (fail) continue;
        TOPY = Math.max(...m.rooms.flatMap((Q) => Q.cells.map((c) => c[1]))); base();
        const joins = [];
        {   /* c1623: 갈래 — 같은 줄 옆방끼리 가로 문 (이미 이어진 짝 빼고) */
          const linked = new Set(m.E.map(([a, b]) => [a + '', b + ''].sort().join('|')));
          for (const Q of m.rooms) { const Y = Ux[Q.r + ',' + (Q.c + 1)]; if (!Y || Q.battle || Y.battle || Q.r === 0) continue;
            if (linked.has([[Q.r, Q.c] + '', [Q.r, Q.c + 1] + ''].sort().join('|')) || !chance(0.75)) continue;
            connect(Q, Q.cells, Y, Y.cells, ['e'], ['w']); }
        }
        {   /* c1623: 갈래 — 복도 중간끼리 짧은 복도로 잇는다 (문 없이 트임) */
          const DN = ['n', 's', 'e', 'w'], okS = (s, c) => { if (s[1] < -1 || s[1] > TOPY || occ.has(s + '') || cor.has(s + '')) return false;
            for (const [dx, dy] of D4V) { const q = [s[0] + dx, s[1] + dy]; if (q[0] === c[0] && q[1] === c[1]) continue; if (occ.has(q + '') || cor.has(q + '')) return false; } return true; };
          const L0 = links.slice().sort(() => R() - 0.5), want = 2 + ri(2);
          for (let i = 0; i < L0.length && joins.length < want; i++) for (let j = i + 1; j < L0.length && joins.length < want; j++) {
            if ([L0[i].A, L0[i].B].some((q) => q === L0[j].A || q === L0[j].B)) continue;   // 방 하나 끼고 같은 길로 도는 고리는 빼기
            const CJ = [];
            for (const c1 of L0[i].p) for (const s1 of DN) { const s = [c1[0] + D4[s1][0], c1[1] + D4[s1][1]]; if (!okS(s, c1)) continue;
              for (const c2 of L0[j].p) for (const s2 of DN) { const g = [c2[0] + D4[s2][0], c2[1] + D4[s2][1]], md = Math.abs(s[0] - g[0]) + Math.abs(s[1] - g[1]); if (md < 1 || md + 1 > TDL || !okS(g, c2)) continue; CJ.push([md + R(), c1, s1, s, c2, s2, g]); } }
            CJ.sort((a, b) => a[0] - b[0]);
            for (const [, c1, s1, s, c2, s2, g] of CJ.slice(0, 40)) {
              OVR = new Map([[s + '', 1], [g + '', 1]]); ENDS = new Set(); const p = route(s, s1, g, opp[s2]); OVR = null;
              if (!p || p.length > TDL) continue;
              let st = false; for (let a = 0; a < p.length && !st; a++) for (let b = a + 2; b < p.length; b++) if (Math.abs(p[a][0] - p[b][0]) + Math.abs(p[a][1] - p[b][1]) === 1) { st = true; break; } if (st) continue;
              for (const c of p) corAdd(c[0], c[1]); joins.push({ p, c1, s1, c2, s2 }); break; }
          }
        }
        if (m.rooms.some((Q) => !Q.battle && Q.r > 0 && Q.T.length > 1 && !Q.T.every((t) => Q.doors.some((d) => d[0] + '' === t + '')))) continue;   // 양 끝 칸마다 문
        if (!BEST || joins.length > BEST.joins.length) BEST = { tot, joins, links: links.map((q) => ({ p: q.p, ca: q.ca, sa: q.sa, cb: q.cb, sb: q.sb })), cells: m.rooms.map((Q) => Q.cells), doors: m.rooms.map((Q) => Q.doors.slice()) };
        if (BEST && BEST.joins.length >= 2) break;   /* c1624: 복도 중간 갈래가 2개 이상 나올 때까지 다시 깐다 */
      }
      return BEST;
    };
    let m = null, Z = null;
    const T0 = performance.now();
    for (let t = 0; t < 400 && !Z; t++) { if (t && performance.now() - T0 > 1500 * (TDL - TDL0 + 1)) TDL++;   /* c1623: 오래 안 풀리면 (드묾) 최대 길이를 한 칸씩 늘린다 — 맵이 안 만들어지는 일은 없게 */ m = gen(); if (m) Z = realize(m, 80); }
    M.tdL = TDL;
    const b = M.b, wx = (gx) => (gx + 0.5) * U, wz = (gy) => -(gy + 0.5) * U, add = (gx, gy, t, open, ow, locks, kind) => b.push({ x: wx(gx), z: wz(gy), w: U, d: U, doors: [], open, ow, locks, kinds: {}, local: b.length, block: -1, t, zone: 0, tdK: kind });
    M.tdFloor = []; M.tdArrows = [];
    m.rooms.forEach((Q, i) => {   // 방 — 칸마다 네모. 같은 방 칸끼리는 통째로 트이고, 복도 쪽은 좁은 문 자리
      const cells = Z.cells[i], set = new Set(cells.map((c) => c + '')), kind = Q.r === 0 ? 'start' : Q.battle ? 'battle' : 'room', DR = Z.doors[i];
      const PT = new Map(), MID = new Map(), CL = new Map(), busy = new Set();   /* c1623: 칸막이 — 문과 문 사이 길 위에만 · 방마다 1~2개 · 절반쯤은 꽉 (부숴야 통과) · 나머지는 한쪽 끝 35% 틈 · 체력 = 튜토리얼 방 구간 벽 (집 벽) */   /* c1625: 칸막이는 칸 경계에서 한쪽 칸 안으로 4분의 1 들어가 (벽 줄과 같은 줄에 안 놓인다) · ㄴ자 칸 (모서리 두 면 벽 + 두 면 칸막이 · 상자 자리) 방마다 0~1개 */
      const hasD = (c, sd) => DR.some((d) => d[0] + '' === c + '' && d[1] === sd), inR = (c, sd) => set.has((c[0] + D4[sd][0]) + ',' + (c[1] + D4[sd][1])), onPath = new Set(DR.map((d) => d[0] + ''));
      if (kind === 'room') { const cand = [];
        for (let a = 0; a < DR.length; a++) for (let b2 = a + 1; b2 < DR.length; b2++) { const [ca, sa] = DR[a], [cb, sb] = DR[b2];
          if (ca + '' === cb + '') { const ax = (sa === 'n' || sa === 's') ? 'h' : 'v'; if (sb !== opp[sa]) continue; const per = ax === 'h' ? ['e', 'w'] : ['n', 's'];
            if (per.some((sd) => hasD(ca, sd) || set.has((ca[0] + D4[sd][0]) + ',' + (ca[1] + D4[sd][1])))) continue; cand.push(['m', ca + '', ax]); continue; }
          const prev = new Map([[ca + '', null]]), q = [ca]; while (q.length) { const u = q.shift(); for (const [dx, dy] of Object.values(D4)) { const v = [u[0] + dx, u[1] + dy]; if (set.has(v + '') && !prev.has(v + '')) { prev.set(v + '', u); q.push(v); } } }
          let v = cb; while (prev.get(v + '')) { const u = prev.get(v + ''); cand.push(['b', u + '', v + '']); v = u; } }
        const seen = new Set(), C2 = cand.filter((k) => { const t = k.join('|'); if (seen.has(t)) return false; seen.add(t); return true; }).sort(() => R() - 0.5);
        for (const k of cand) if (k[0] === 'b') { onPath.add(k[1]); onPath.add(k[2]); }
        for (const k of C2.slice(0, 1 + ri(2))) { const full = chance(0.45), gp = chance(0.5) ? 0 : 1;
          if (k[0] === 'm') { if (busy.has(k[1])) continue; busy.add(k[1]); MID.set(k[1], { ax: k[2], full, gp }); continue; }
          const a = k[1].split(',').map(Number), b2 = k[2].split(',').map(Number), sd = Object.keys(D4).find((d) => D4[d][0] === b2[0] - a[0] && D4[d][1] === b2[1] - a[1]);
          const hs = [[k[1], sd, k[2]], [k[2], opp[sd], k[1]]].filter((q) => !busy.has(q[0])); if (!hs.length) continue;
          const [h, hsd, o] = hs[ri(hs.length)]; busy.add(h); PT.set(h + hsd, { full, gp, host: true }); PT.set(o + opp[hsd], { skip: true }); }
        if (chance(0.5)) {   // ㄴ자 칸 — 모서리 두 면이 그냥 벽인 칸 (지나가는 길 아닌 칸 먼저)
          const CC = [];
          for (const c of cells) { if (busy.has(c + '')) continue;
            for (const v of ['n', 's']) for (const hh of ['e', 'w']) { if (inR(c, v) || hasD(c, v) || inR(c, hh) || hasD(c, hh)) continue;
              const opts = [1, 2].filter((op) => op === 1 ? !hasD(c, opp[hh]) : !hasD(c, opp[v])); if (opts.length) CC.push([onPath.has(c + '') ? 1 : 0, c, v, hh, opts[ri(opts.length)]]); } }
          if (CC.length) { const mn = Math.min(...CC.map((q) => q[0])), C3 = CC.filter((q) => q[0] === mn), [, c, v, hh, op] = C3[ri(C3.length)]; busy.add(c + ''); CL.set(c + '', { v, h: hh, op }); } } }
      const gapAt = (c, sd, gp) => { const x0 = wx(c[0]) - U / 2, z0 = wz(c[1]) - U / 2, t = (gp ? 1 - 0.175 : 0.175) * U; return sd === 'n' || sd === 's' ? x0 + t : z0 + t; };
      const part = (c, x0, x1, z0, z1, IN, brk) => {   // 칸 조각 하나 — IN = 칸 안쪽 면 (열림 · 벽), 나머지 면은 칸 바깥 면 그대로 (같은 방 = 통째로 트임 · 문 = 칸 한가운데 좁은 문 · 벽)
        const open = [], ow = {}, at = {}, cx = wx(c[0]), cz = wz(c[1]);
        for (const sd of ['n', 's', 'e', 'w']) { const hz = sd === 'n' || sd === 's', len = hz ? x1 - x0 : z1 - z0, mid = hz ? (x0 + x1) / 2 : (z0 + z1) / 2;
          if (IN[sd] !== undefined) { const q = IN[sd]; if (q) { open.push(sd); ow[sd] = q.w === undefined ? len : q.w; at[sd] = q.at === undefined ? mid : q.at; } continue; }
          if (inR(c, sd)) { open.push(sd); ow[sd] = len; at[sd] = mid; continue; }
          if (hasD(c, sd)) { const cc = hz ? cx : cz, lo = hz ? x0 : z0, hi = hz ? x1 : z1; if (lo <= cc - 0.2 * U + 1e-6 && hi >= cc + 0.2 * U - 1e-6) { open.push(sd); at[sd] = cc; } } }
        b.push({ x: (x0 + x1) / 2, z: (z0 + z1) / 2, w: x1 - x0, d: z1 - z0, doors: [], open, ow, at, locks: [], brk, kinds: {}, local: b.length, block: -1, t: 'lab', zone: 0, tdK: kind }); };
      for (const c of cells) {
        if (MID.has(c + '')) { const P = MID.get(c + ''), h = P.ax === 'h', s1 = h ? 'n' : 'w', s2 = h ? 's' : 'e';   // 한 칸 방 — 가운데 칸막이로 반씩
          for (const [half, outS, inS] of [[-1, s1, s2], [1, s2, s1]]) { const o = [outS], w2 = {}, a2 = {}; if (half > 0) { o.push(inS); w2[inS] = U; } else if (!P.full) { o.push(inS); w2[inS] = 0.35 * U; a2[inS] = gapAt(c, inS, P.gp); }
            const cx = wx(c[0]) + (h ? 0 : half * U / 4), cz = wz(c[1]) + (h ? half * U / 4 : 0);
            b.push({ x: cx, z: cz, w: h ? U : U / 2, d: h ? U / 2 : U, doors: [], open: o, ow: w2, at: a2, locks: [], brk: half > 0 ? [] : [inS], kinds: {}, local: b.length, block: -1, t: 'lab', zone: 0, tdK: kind }); }
          M.tdFloor.push([wx(c[0]), wz(c[1]), kind]); continue; }
        const X0 = wx(c[0]) - U / 2, X1 = X0 + U, Z0 = wz(c[1]) - U / 2, Z1 = Z0 + U, OPN = {};
        M.tdFloor.push([wx(c[0]), wz(c[1]), kind]);
        const HS = ['n', 's', 'e', 'w'].find((sd) => { const P = PT.get(c + '' + sd); return P && P.host; });
        if (HS) {   // 칸막이 — 경계에서 이 칸 안으로 4분의 1
          const P = PT.get(c + '' + HS), t = 0.25 * U, wall = P.full ? null : { w: 0.35 * U, at: gapAt(c, HS, P.gp) };
          const R1 = { n: [X0, X1, Z0, Z0 + t], s: [X0, X1, Z1 - t, Z1], w: [X0, X0 + t, Z0, Z1], e: [X1 - t, X1, Z0, Z1] }[HS], R2 = { n: [X0, X1, Z0 + t, Z1], s: [X0, X1, Z0, Z1 - t], w: [X0 + t, X1, Z0, Z1], e: [X0, X1 - t, Z0, Z1] }[HS];
          part(c, ...R1, { [HS]: OPN, [opp[HS]]: OPN }, []); part(c, ...R2, { [HS]: wall }, [HS]); continue; }
        if (CL.has(c + '')) {   // ㄴ자 칸 — 모서리 반 칸 (두 면 = 방 벽 · 두 면 = 칸막이)
          const { v, h, op } = CL.get(c + ''), k = U / 2, xs = h === 'w' ? [X0, X0 + k] : [X1 - k, X1], xo = h === 'w' ? [X0 + k, X1] : [X0, X1 - k], zs = v === 'n' ? [Z0, Z0 + k] : [Z1 - k, Z1], zo = v === 'n' ? [Z0 + k, Z1] : [Z0, Z1 - k];
          if (op === 1) {   // 남은 자리 = v 반대쪽 가로 띠 + 옆 네모
            part(c, ...xs, ...zs, { [opp[v]]: OPN, [opp[h]]: null }, [opp[h]]);
            part(c, X0, X1, ...zo, { [v]: { w: k, at: (xo[0] + xo[1]) / 2 } }, [v]);
            part(c, ...xo, ...zs, { [h]: OPN, [opp[v]]: OPN }, []);
          } else {          // 남은 자리 = h 반대쪽 세로 띠 + 위아래 네모
            part(c, ...xs, ...zs, { [opp[h]]: OPN, [opp[v]]: null }, [opp[v]]);
            part(c, ...xo, Z0, Z1, { [h]: { w: k, at: (zo[0] + zo[1]) / 2 } }, [h]);
            part(c, ...xs, ...zo, { [v]: OPN, [opp[h]]: OPN }, []);
          }
          (M.tdBox = M.tdBox || []).push([(xs[0] + xs[1]) / 2, (zs[0] + zs[1]) / 2]); continue; }
        part(c, X0, X1, Z0, Z1, {}, []); }
      if (Q.r === 0) M.tdStart = [wx(cells[0][0]), wz(cells[0][1])];
    });
    const XO = new Map(); for (const J of Z.joins) { XO.set(J.c1 + '', (XO.get(J.c1 + '') || []).concat(J.s1)); XO.set(J.c2 + '', (XO.get(J.c2 + '') || []).concat(J.s2)); }   /* c1623: 복도 중간 갈래 자리 */
    for (const J of Z.joins) { const p = J.p;   // c1623: 복도 중간끼리 잇는 짧은 복도 — 문 없이 트임
      p.forEach((c, i) => { const open = [], ow = {};
        for (const q of [p[i - 1], p[i + 1]]) if (q) { const sd = Object.keys(D4).find((k) => D4[k][0] === q[0] - c[0] && D4[k][1] === q[1] - c[1]); open.push(sd); ow[sd] = U; }
        if (i === 0) { open.push(opp[J.s1]); ow[opp[J.s1]] = U; } if (i === p.length - 1) { open.push(opp[J.s2]); ow[opp[J.s2]] = U; }
        add(c[0], c[1], 'labc', [...new Set(open)], ow, [], 'cor'); M.tdFloor.push([wx(c[0]), wz(c[1]), 'cor']); }); }
    for (const L of Z.links) {   // 복도 — 칸 폭. 양 끝은 방 쪽으로 잠긴 문
      const p = L.p;
      p.forEach((c, i) => { const open = [], ow = {}, locks = [];
        for (const q of [p[i - 1], p[i + 1]]) if (q) { const sd = Object.keys(D4).find((k) => D4[k][0] === q[0] - c[0] && D4[k][1] === q[1] - c[1]); open.push(sd); ow[sd] = U; }
        for (const sd of XO.get(c + '') || []) { open.push(sd); ow[sd] = U; }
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
