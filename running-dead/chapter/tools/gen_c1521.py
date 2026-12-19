import pathlib
s = pathlib.Path('c1520.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# ── 타입 C 맵 20% 크게 · 공장(과 지붕 터렛)도 20% 뒤로
rep("CH_TC_A = 25.06 /* c1515:", "CH_TC_A = 25.06 * 1.2 /* c1521: 맵 20% 크게 */ /* c1515:")
rep('{"seed":1,"mm":{"x0":-27.12,"z0":-27.12,"x1":27.12,"z1":27.12}', '{"seed":1,"mm":{"x0":-32.54,"z0":-32.54,"x1":32.54,"z1":32.54}')
rep("const a = i * Math.PI / 4, D0 = CH_TC_R - 2.75,", "const a = i * Math.PI / 4, D0 = (25.06 / Math.cos(Math.PI / 8) - 2.75) * 1.2 /* c1521: 공장 20% 뒤로 */,")
# ── 문 옆 터렛 → 지붕 뒤쪽 양 모서리 (굴뚝은 안쪽으로 옮긴다)
rep("const lx = H + 0.45, lz = sd * 1.6,", "const lx = -(H - 0.5), lz = sd * (H - 0.5) /* c1521: 지붕 뒤쪽 양 모서리 */,")
rep("const stk = [[-1.15, 0.55], [-1.15, 1.0]];", "const stk = [[-1.25, 0.1], [-0.75, 0.45]] /* c1521: 터렛 자리를 비켜 안쪽으로 */;")
# ── 방패 군인 — 방패를 든 동안 몽둥이 없음 · 방패는 정면에 세운 판 · 때릴 때는 방패가 사라지고 몽둥이
rep("const A = 0.95, sm = new THREE.Group(); sm.add(chTbFlat(new THREE.RingGeometry(0.5, 0.76, 18, 1, -A, 2 * A).rotateX(-Math.PI / 2), 0x0e151c, 0.97)); sm.add(chTbFlat(new THREE.RingGeometry(0.55, 0.71, 18, 1, -A + 0.04, 2 * A - 0.08).rotateX(-Math.PI / 2), 0x86a9c6, 0.971));",
    "const sm = new THREE.Group(), pl = (w, h, col, ro, px) => { const m = chTbFlat(new THREE.PlaneGeometry(w, h).rotateX(-Math.PI / 2), col, ro); m.position.x = px; sm.add(m); };   /* c1521: 정면에 세운 방패 판 */\n"
    "    pl(0.3, 1.16, 0x0e151c, 0.97, 0.62); pl(0.2, 1.04, 0x86a9c6, 0.971, 0.62); pl(0.06, 0.94, 0xc9dceb, 0.972, 0.66); pl(0.08, 0.3, 0x2a3946, 0.973, 0.6);")
rep("m.position.set(c.foot.x, 0.06, c.foot.z); m.rotation.y = -c.shA; m.visible = !!c.tcUp; }",
    "m.position.copy(c.mesh.position); m.rotation.y = -c.shA; m.visible = !!c.tcUp; if (c.stick) c.stick.visible = !c.tcUp; }   /* c1521: 방패를 들면 몽둥이 없음 · 방패는 몸 그림과 같은 자리 · 높이 (바라보는 쪽 정가운데) */")

# ── 지붕 위 무기(진압 무기 · 터렛)는 공장 그림처럼 늘 보인다 (시야 밖이라고 숨기지 않는다)
rep("      const hide = b.out ? chOutHidden(b, eyes) : !(b === me || isZombie(b) || seen(b, eyes));",
    "      const hide = b.out ? chOutHidden(b, eyes) : !(b === me || isZombie(b) || (CHAPTER && (b.tcTur || b.tcFac)) /* c1521 */ || seen(b, eyes));")
rep(" t.tcLx = lx; t.tcLz = lz;", " t.tcTur = true; t.tcLx = lx; t.tcLz = lz;")

pathlib.Path('c1521_patch.py').write_text('C1521_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
