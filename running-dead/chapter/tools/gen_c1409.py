import pathlib
s = pathlib.Path('c1408.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("      cand.sort((a, b) => b.k - a.k || a.d - b.d);\n      const tzN = CHAPTER ?", "      if (CHAPTER) { const M = new Map(); for (const q of cand) { const o = q.c.shP || q.c; if (q.c.shP && (o.kind !== 'citizen' || !(o.hp > 0) || o.stunT > 0)) continue; const p = M.get(o); if (!p || q.d < p.d) M.set(o, { c: o, k: q.c.shP ? DANGER(o) : q.k, d: q.d }); } cand.length = 0; for (const q of M.values()) cand.push(q); }   /* c1409: 방패 조각에 맞으면 방패 로봇 몸이 감전된다 (방패는 몸과 한 몸 · 조각끼리 대상을 빼앗지 않는다) */\n      cand.sort((a, b) => b.k - a.k || a.d - b.d);\n      const tzN = CHAPTER ?")
rep("fireBlocked(x, z, c.foot.x, c.foot.z)) continue; c.stunT = Math.max(c.stunT || 0, T); c.vel.set(0, 0); zaps.push({ to: c, t: 0.3 }); }", "fireBlocked(x, z, c.foot.x, c.foot.z)) continue; c.stunT = Math.max(c.stunT || 0, T); c.vel.set(0, 0); zaps.push({ to: c, t: 0.3 }); if (CHAPTER && c.shP && c.shP.kind === 'citizen') { c.shP.stunT = Math.max(c.shP.stunT || 0, T); c.shP.vel.set(0, 0); } }   /* c1409: 방패 조각이 맞으면 몸도 */")
import pathlib; pathlib.Path('c1409_patch.py').write_text('C1409_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
