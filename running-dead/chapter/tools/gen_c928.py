import pathlib, re
s = pathlib.Path('c927.mjs').read_text()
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


# ══ c928: 총에 맞는 피 튀김 통일 — 기관총(연사)류 = 진압 로봇 것(절반) · 한 발짜리 = 경찰 것 · 저격 = 경찰의 2배 ══
blk = open('blk_shoot.txt').read()
L = blk.split('\n')
loop = '\n'.join(L[2:7]) + '\n'
rep(loop, "      chBloodHit(hx, hz, Math.atan2(uz, ux), c.sniper ? 2 : (c.soldier || c.robot || c.turret || c.gtCar) ? 0.5 : 1);   /* c928: 저격 2배 · 기관총류 절반 · 한 발 경찰 */\n")
rep("  function bloodBurst(x, z, n, sp0, sp1) {", r'''  function chBloodHit(hx, hz, ang, m) {   /* c928: 총 맞은 자리 피 튀김 — m 1 = 경찰(7방울) · 0.5 = 기관총·진압(4방울 · 크기 · 퍼짐 절반) · 2 = 저격(14방울 · 크기 1.5배) */
    const n = m >= 2 ? 14 : m < 1 ? 4 : 7, sk = m >= 2 ? 1.5 : m < 1 ? 0.5 : 1, pk = m < 1 ? 1.5 : 3;
    for (let i = 0; i < n; i++) { const a = ang + rand(-1.1, 1.1), sp = rand(1.5, 3.5) * pk; const f = puff(hx, 0.6, hz, i % 3 ? 0xd91e1e : 0xff4a3a, rand(0.28, 0.48) * sk, rand(0.12, 0.24) * sk, rand(0.25, 0.4), Math.cos(a) * sp, rand(0.3, 1), Math.sin(a) * sp, 0.95); f.s.material.map = flashTex; f.s.renderOrder = UI - 0.5; f.peak = true; }
  }
  function bloodBurst(x, z, n, sp0, sp1) {''')
# 진압 로봇 (c927 안쪽 코드를 같은 함수로)
A = s.index("      if (CHAPTER) { const hx = t.foot.x - (ex / e) * RADIUS * 0.5"); Z = s.index("/* c927: 피 튀김 — 경찰 총의 절반 */", A) + len("/* c927: 피 튀김 — 경찰 총의 절반 */")
rep(s[A:Z], "      if (CHAPTER) chBloodHit(t.foot.x - (ex / e) * RADIUS * 0.5, t.foot.z - (ez / e) * RADIUS * 0.5, Math.atan2(ez, ex), 0.5);   /* c928 · c927: 진압 = 절반 */")
# 드론 (기관총) → 절반
A = s.index("      for (let i = 0; i < 7; i++) { const a = Math.atan2(nz, nx) + rand(-1.1, 1.1), sp = rand(1.5, 3.5) * 3; const g = puff(hx, 0.6, hz,"); Z = s.index("\n", A)
rep(s[A:Z], "      chBloodHit(hx, hz, Math.atan2(nz, nx), 0.5); }   /* c928: 드론 기관총 = 절반 */")
# 장갑차 · 건트럭 기관총 난사 → 절반 / 주포 → 경찰
rep("      landHit(car.gun, hit, (hit === me && hasVest ? CH_SP_DMG * vestK(lvE('vest')) : CH_SP_DMG) * 0.8 /* c740: 장갑차 난사 20% 낮춤 */);", "      landHit(car.gun, hit, (hit === me && hasVest ? CH_SP_DMG * vestK(lvE('vest')) : CH_SP_DMG) * 0.8 /* c740: 장갑차 난사 20% 낮춤 */); if (CHAPTER && isZombie(hit)) chBloodHit(hit.foot.x - ux * RADIUS * 0.5, hit.foot.z - uz * RADIUS * 0.5, Math.atan2(uz, ux), 0.5);   /* c928: 보스 기관총 = 절반 */")
rep("    for (const v of hit) { landHit(car.gun, v, v === me && hasVest ? base * vestK(lvE('vest')) : base); if (first && isZombie(v)) chTankKnock(car, v); }", "    for (const v of hit) { landHit(car.gun, v, v === me && hasVest ? base * vestK(lvE('vest')) : base); if (first && isZombie(v)) chTankKnock(car, v); if (CHAPTER && isZombie(v)) chBloodHit(v.foot.x, v.foot.z, Math.random() * 6.283, 1); }   /* c928: 보스 주포 = 한 발 (경찰) */")
pathlib.Path('c928_patch.py').write_text('C928_R = ' + repr(R) + '\n')
print(len(R))
