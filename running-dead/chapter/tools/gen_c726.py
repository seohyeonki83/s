import pathlib, re
s = pathlib.Path('c725.mjs').read_text()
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


# ══ c726-1: 수송차를 털어도 경계 전(경보 없음 · 수상함)에는 경찰 출동 없음 ══
rep("    const zi = chZoneAt(car.x, car.z), G = { x0: car.x - 1, z0: car.z - 1, x1: car.x + 1, z1: car.z + 1, doors: [], zone: zi, robbed: true }, p = chEdgeSpot(zi);\n",
    "    if (chALv() <= 1) return;   /* c726: 경계부터 출동 (랜드마크 사수와 같은 조건) */\n    const zi = chZoneAt(car.x, car.z), G = { x0: car.x - 1, z0: car.z - 1, x1: car.x + 1, z1: car.z + 1, doors: [], zone: zi, robbed: true }, p = chEdgeSpot(zi);\n")
# ══ c726-2: 샷건 부채꼴 — 거리별 3단계 띠 (가까울수록 진하게) ══
rep("    const mk = (r, col, op) => { const g = new THREE.CircleGeometry(r, 28, -Math.PI / 6, Math.PI / 3).rotateX(-Math.PI / 2);",
    "    const mk = (r, col, op, r0) => { const g = new THREE.RingGeometry(r0 || 0, r, 28, 1, -Math.PI / 6, Math.PI / 3).rotateX(-Math.PI / 2);   /* c726: 띠 (안쪽 반지름 r0) */")
rep("    chFans.push({ t: 0, life: 0.28, out: mk(R, 0xffb020, 0.42), inn: mk(R * 0.55, 0xfff3a0, 0.6) });",
    "    chFans.push({ t: 0, life: 0.28, B: [mk(R / 3, 0xfff3a0, 0.62), mk(R * 2 / 3, 0xffd040, 0.4, R / 3), mk(R, 0xff9a20, 0.22, R * 2 / 3)] });   /* c726: 3단계 — 가까움 · 중간 · 멂 */")
rep("      if (u >= 1) { for (const m of [f.out, f.inn]) { scene.remove(m); m.geometry.dispose(); m.material.dispose(); } chFans.splice(i, 1); continue; }\n      f.out.material.opacity = 0.42 * (1 - u) * (1 - u); f.inn.material.opacity = 0.6 * Math.max(0, 1 - u * 1.8); f.out.material.color.setHex(u < 0.3 ? 0xffd040 : 0xff8a20); }",
    "      if (u >= 1) { for (const m of f.B) { scene.remove(m); m.geometry.dispose(); m.material.dispose(); } chFans.splice(i, 1); continue; }\n      const e = (1 - u) * (1 - u); f.B[0].material.opacity = 0.62 * e; f.B[1].material.opacity = 0.4 * e; f.B[2].material.opacity = 0.22 * e; }   /* c726: 셋이 같이 사라진다 */")
pathlib.Path('c726_patch.py').write_text('C726_R = ' + repr(R) + '\n')
print(len(R))
