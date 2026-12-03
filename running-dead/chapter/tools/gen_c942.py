import pathlib, re
s = pathlib.Path('c941.mjs').read_text()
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

# 1) 총구 섬광 · 폭발 섬광 = 가산 (그 줄의 puff → puffA)
rep("  function puff(x, y, z, color, s0, s1, life, vx, vy, vz, op, delay = 0) {", "  function puffA(...a) { const f = puff(...a); f.s.material.blending = THREE.AdditiveBlending; return f; }   /* c942: 섬광은 가산 (밝게 겹친다) */\n  function puff(x, y, z, color, s0, s1, life, vx, vy, vz, op, delay = 0) {")
L = s.split('\n')
def addl(anchor):
    hits = [i for i, l in enumerate(L) if anchor in l]; assert len(hits) == 1, (anchor, len(hits))
    l = L[hits[0]]; assert 'puff(' in l, anchor
    import re
    n = re.sub(r'(?<![A-Za-z_])puff\(', 'puffA(', l); rep(l, n)
for a in ["{ const f = puff(c.foot.x + ux * RADIUS, 0, c.foot.z + uz * RADIUS, 0xfff23a, 1.4, 1.6, 0.09",   # 진압 로봇 총구
          "const a = a0 + k * 0.21 * 4 / 3 /* c801 */, d = 0.75 + (2 - Math.abs(k)) * 0.2; const f = puff(",  # 진압 부채꼴 번쩍
          "for (let j = 0; j < 3; j++) { const f = puff(mx, 0.6, mz, j ? 0xffc864 : 0xfff6c8",              # 진압 산탄 불티
          "const f1 = puff(c.foot.x + ux * RADIUS * 0.95, 0, c.foot.z + uz * RADIUS * 0.95, 0xfff23a, 1.0, 1.0, 0.07", # 헛발 총구
          "const f1 = puff(c.foot.x + ux * RADIUS, 0, c.foot.z + uz * RADIUS, 0xfff23a, 2.2, 2.4, 0.12",     # 저격 총구
          "const f1 = puff(mx, 0, mz, 0xfff23a, 1.0, 1.0, 0.07, 0, 0, 0, 0.7);   // v255",                   # 경찰·군인 총구
          "const f1 = puff(sx, sy, sz, 0xfff23a, 1.0, 1.0, 0.07",                                             # 드론 총구
          "const f1 = puff(mx, 0, mz, Math.random() < 0.5 ? 0xffe14d : 0xfff7c0",                             # 보스 기관총 총구
          "s = puff(mx, 0.1, mz, 0xffc23a, 0.12, 0.08",                                                       # 보스 기관총 불티
          "const f1 = puff(mx, 0, mz, car.burstN % 2 ? 0xffe14d : 0xfff7c0",                                  # 장갑차 주포 총구
          "const s = puff(mx, 0.1, mz, 0xffc23a, 0.14, 0.1",                                                  # 주포 불티
          "const f2 = puff(z.foot.x, 0.4, z.foot.z, 0xffa53a, 0.9, CH_TK_SPLASH * 2",                         # 주포 터지는 섬광
          "puff(x, 0.6 + yo, z, 0xfff3b0, 1.2, 10, 0.35",                                                     # 폭발 섬광
          "const g = puff(x, 0.5, z, 0xffffff, 0.4, 2.2, 0.18",                                               # 전기폭탄 가운데 섬광
          "function chPumpBoom(b) {"]:                                                                        # 주유기 폭발 섬광
    addl(a)
# 2) 저격총 총신 3분의 1 짧게 (총신 0.61 → 0.407 · 머즐 브레이크도 그만큼 당김)
B = 0.61 * 2 / 3; E = 0.52 + B; S = 1.13 - E
rep("[0.52, 1.13, 0.068], [1.1, 1.21, 0.19]]", "[0.52, %r, 0.068], [%r, %r, 0.19]]   /* c942: 총신 3분의 1 짧게 */" % (round(E, 4), round(1.1 - S, 4), round(1.21 - S, 4)))
rep("const CH_MUZ = { sniper: 1.23 };", "const CH_MUZ = { sniper: %r };   /* c942: 짧아진 총 끝 */" % round(1.21 - S + 0.02, 4))
# 3) 레이저 맞은 자리에 둥근 레이저 포인터
rep("      if (!chLz[n]) chLz[n] = { core: chLzMesh(1, 1001), glow: chLzMesh(0.35, 1000) };\n      const L = chLz[n++];",
    "      if (!chLz[n]) { chLz[n] = { core: chLzMesh(1, 1001), glow: chLzMesh(0.35, 1000), dot: new THREE.Sprite(new THREE.SpriteMaterial({ map: diamondMat.map, transparent: true, blending: THREE.AdditiveBlending, depthTest: false, depthWrite: false })) }; chLz[n].dot.renderOrder = 1002; chLz[n].dot.scale.set(0.42, 0.42, 1); scene.add(chLz[n].dot); }   /* c942: 맞는 자리 둥근 포인터 */\n      const L = chLz[n++]; L.dot.visible = true; L.dot.position.copy(chLzB);")
rep("    for (let i = n; i < chLz.length; i++) chLz[i].core.visible = chLz[i].glow.visible = false;", "    for (let i = n; i < chLz.length; i++) chLz[i].core.visible = chLz[i].glow.visible = chLz[i].dot.visible = false;")
# 4) 저격수 콜라이더 1.3배 (좀비가 되면 원래대로)
rep("c.mark = new THREE.Sprite(diamondMat);", "if (CHAPTER) { c.r *= 1.3; c.snR = true; }   /* c942: 저격수 콜라이더 1.3배 */ c.mark = new THREE.Sprite(diamondMat);")
rep("  function makeZombie(b) {\n", "  function makeZombie(b) {\n    if (b.snR) { b.r /= 1.3; b.snR = false; }   /* c942: 저격수였던 좀비는 보통 크기 */\n")
pathlib.Path('c942_patch.py').write_text('C942_R = ' + repr(R) + '\n')
print(len(R))
