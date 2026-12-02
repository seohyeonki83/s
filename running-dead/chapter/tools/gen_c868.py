import pathlib, re
s = pathlib.Path('c867.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):                              # 그 글이 든 줄 전체 (한 줄뿐이어야 한다)
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor))
    i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def subs(anchor, pairs):
    L = line(anchor); N = L
    for x, y in pairs:
        assert N.count(x) == 1, (anchor[:60], x[:80], N.count(x)); N = N.replace(x, y)
    rep(L, N)
def sub(anchor, x, y): subs(anchor, [(x, y)])
def cut(a, z):
    assert s.count(a) == 1 and s.count(z) == 1, (a[:60], s.count(a), z[:60], s.count(z))
    i = s.index(a); j = s.index(z); assert i < j; return s[i:j]


# ══ c868: 바깥에 하양 · 노랑만 넓게 몰린 곳 — 주황 · 빨강이 많은 다른 길거리에서 데려와 맞바꾼다 (색별 총 수는 그대로) ══
rep("chCull15(); chOrange10(); }", "chCull15(); chOrange10(); chMixOut(); }")
rep("  function chOrange10() {", r'''  function chMixOut() {                        /* c868: 바깥(건물 밖) 하양 · 노랑이 반경 12칸에 10명 넘게 모였는데 주황 · 빨강이 8명당 1명이 안 되면 —
                                                 주황 · 빨강이 가장 많이 모인 다른 길거리 사람과 '색'을 맞바꾼다 (자리 · 무리는 그대로, 색 · 체력 · 시야 · 몽둥이만). 연장 든 일꾼은 주황까지만 */
    const R = 12, NEED = 8, MIN = 10;
    const out = bodies.filter((b) => b.kind === 'citizen' && !b.police && !b.boss && !b.robot && !b.fixed && b !== me && !b.space && !spaceOf(b.foot.x, b.foot.z));
    const G = new Map(), key = (x, z) => Math.floor(x / R) * 8192 + Math.floor(z / R);
    for (const b of out) { const k = key(b.foot.x, b.foot.z); let L = G.get(k); if (!L) G.set(k, L = []); L.push(b); }
    const near = (x, z) => { const r = []; const cx = Math.floor(x / R), cz = Math.floor(z / R); for (let i = -1; i <= 1; i++) for (let j = -1; j <= 1; j++) { const L = G.get((cx + i) * 8192 + cz + j); if (L) for (const q of L) if ((q.foot.x - x) ** 2 + (q.foot.z - z) ** 2 <= R * R) r.push(q); } return r; };
    const isOR = (b) => b.attacker, isWY = (b) => !b.attacker;
    const dens = new Map(); for (const b of out) if (isOR(b)) dens.set(b, near(b.foot.x, b.foot.z).filter(isOR).length);
    const swap = (s, p) => {   // s = 하양 · 노랑, p = 주황 · 빨강 — 색만 맞바꾼다
      for (const k of ['guard', 'attacker', 'vig', 'hp', 'maxHp', 'hpDisp', 'hp85', 'hp105y', 'hpO', 'soft', 'sight', 'demoted', 'baseCol']) { const t = s[k]; s[k] = p[k]; p[k] = t; }
      { const a = s.mesh.material.color.getHex(); s.mesh.material.color.setHex(p.mesh.material.color.getHex()); p.mesh.material.color.setHex(a); }
      if (p.stick) { p.mesh.remove(p.stick); s.mesh.add(p.stick); s.stick = p.stick; p.stick = null; }
      for (const b of [s, p]) { if (b.maxHp > 0 && !b.hpBar) addHpBar(b, hpFoeMat); if (!(b.maxHp > 0) && b.hpBar) { scene.remove(b.hpBar); b.hpBar = null; } }
    };
    const L = out.filter(isWY).sort(() => Math.random() - 0.5); let n = 0;
    for (const b of L) {
      const N = near(b.foot.x, b.foot.z), wy = N.filter(isWY), or = N.filter(isOR).length; if (wy.length < MIN || or >= Math.floor(wy.length / NEED)) continue;
      for (let need = Math.floor(wy.length / NEED) - or; need > 0; need--) {
        const cand = wy.filter((q) => !q.attacker); if (!cand.length) break; const s = cand[Math.floor(Math.random() * cand.length)];
        let best = null, bd = -1; for (const [p, d] of dens) { if (!p.attacker || (s.tool && p.vig) || (p.foot.x - b.foot.x) ** 2 + (p.foot.z - b.foot.z) ** 2 < (3 * R) ** 2) continue; const v = d + Math.random(); if (v > bd) { bd = v; best = p; } }
        if (!best) break; swap(s, best); dens.delete(best); dens.set(s, -1e9); for (const q of near(best.foot.x, best.foot.z)) if (dens.has(q)) dens.set(q, dens.get(q) - 1); n++;
      }
    }
    chMixOutN = n;
  }
  let chMixOutN = 0;
  function chOrange10() {''')
pathlib.Path('c868_patch.py').write_text('C868_R = ' + repr(R) + '\n')
print(len(R))
