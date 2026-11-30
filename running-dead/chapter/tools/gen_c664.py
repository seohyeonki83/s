import pathlib
s = pathlib.Path('c663.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c664: 챕터 2(거점 맵) 시작 자리 = 맵 맨 아래 순환도로 위 — 가로로만 랜덤 (세로는 그 도로 한가운데 고정)
rep("    const order = (CH_MAP.startZ || CH_MAP.zones.map((Z, i) => i)).slice();",
    "    if (CH_TYPEB) { let bi = 0; CH_MAP.zones.forEach((Z, i) => { if (Z[3] > CH_MAP.zones[bi][3]) bi = i; }); const [x0, , x1, z1] = CH_MAP.zones[bi], z = z1 - CH_MAP.ring / 2;   /* c664 */\n      for (let t = 0; t < 400; t++) { const x = rand(x0 + CH_MAP.ring + 1, x1 - CH_MAP.ring - 1); if (!freeSpot(x, z, null) || buildings.some((B) => x > B.x0 - 1 && x < B.x1 + 1 && z > B.z0 - 1 && z < B.z1 + 1) || cars.some((c) => Math.abs(c.x - x) < 2.2 && Math.abs(c.z - z) < 2.2)) continue; return [x, z]; }\n      return [(x0 + x1) / 2, z]; }\n    const order = (CH_MAP.startZ || CH_MAP.zones.map((Z, i) => i)).slice();")
pathlib.Path('c664_patch.py').write_text('C664_R = ' + repr(R) + '\n')
print(len(R))
