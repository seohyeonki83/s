import pathlib
s = pathlib.Path('c1609.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("if (c.kind !== 'citizen' || c.space !== sp || Math.hypot(c.foot.x - x, c.foot.z - z) > R) continue; sc += c.boss ? 40 : CH_BOMB_PT[chTier(c)]; }",
    "if (c.kind !== 'citizen' || c.space !== sp || (CH_TYPEC && c.tcFac) || Math.hypot(c.foot.x - x, c.foot.z - z) > R) continue; sc += c.boss ? 40 : CH_BOMB_PT[chTier(c)]; }\n      if (CH_TYPEC && chC && !sp) for (const M of chC.fac) { const c = M.body; if (!M.dead && c && c.kind === 'citizen' && c.hp > 0 && chTcFacD(c, x, z) - (c.r || BODY) <= R) sc += 40; }   /* c1610: 군수공장 = 저격수와 같은 40점 · 직사각형 겉면까지 */")
rep("for (const tk of tks) if (Math.hypot(tk.x - x, tk.z - z) <= R + 1.4) sc += 80; }",
    "for (const tk of tks) if (Math.hypot(tk.x - x, tk.z - z) <= R + 1.4) sc += CH_TYPEC ? 40 : 80; }   /* c1610: 타입 C 보스 = 저격수 점수 */")
rep("      if (has(3)) for (const t of M.tur) {",
    "      if (M.lv >= 2) for (const sd of [-1, 1]) if (!M.tur.some((t) => t.kind === 'citizen' && t.hp > 0 && (bodies.includes(t) || t.tcGdBy) && Math.sign(t.tcLz) === sd)) { const t = M.mkGun(sd); inn.push({ g: t.tcG.G2, s: 1, at: [t.tcLx, t.tcLz], slide: 1.1, px: t.tcG.G2.position.x }); }   /* c1610: 변신하면 부서진 앞 기관포가 새로 생긴다 */\n      if (has(3)) for (const t of M.tur) {")
rep("for (const c of bodies) { if (c.kind !== 'citizen' || c.state === 'held') continue; const q = Math.hypot(c.foot.x - me.foot.x, c.foot.z - me.foot.z);",
    "for (const c of bodies) { if (c.kind !== 'citizen' || c.state === 'held') continue; const q = CH_TYPEC && c.tcFac ? Math.max(0, chTcFacD(c, me.foot.x, me.foot.z) - (c.r || BODY)) /* c1610: 군수공장은 겉면까지 */ : Math.hypot(c.foot.x - me.foot.x, c.foot.z - me.foot.z);")
pathlib.Path('c1610_patch.py').write_text('C1610_R = ' + repr(R) + '\n')
print('GEN_OK', len(R))
