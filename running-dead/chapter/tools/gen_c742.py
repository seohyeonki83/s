import pathlib, re
s = pathlib.Path('c741.mjs').read_text()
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


# ══ c742: 건트럭이 맵 끝(산)에 걸려 미끄러지는 상태가 2초 넘으면 벽에서 튕겨 나가듯 반사 방향으로 빠져나간다 ══
rep("        if (k === l) car.x = B.x0 - m; else if (k === r) car.x = B.x1 + m; else if (k === u) car.z = B.z0 - m; else car.z = B.z1 + m;\n",
    "        if (k === l) car.x = B.x0 - m; else if (k === r) car.x = B.x1 + m; else if (k === u) car.z = B.z0 - m; else car.z = B.z1 + m;\n"
    "        if (car.gt && B.type === 'hill') { car.gtHillAt = clock; car.gtHN = k === l ? [-1, 0] : k === r ? [1, 0] : k === u ? [0, -1] : [0, 1]; }   /* c742: 건트럭이 산(맵 끝)에 밀려났다 — 바깥쪽 방향 */\n")
rep("    if (car.gtSt >= 2 && car.gtWX !== undefined) {   // c631:",
    "    if (car.gtPh !== 'back' && car.gtHillAt !== undefined && clock - car.gtHillAt < 0.15) car.gtHillS = (car.gtHillS || 0) + dt; else if (car.gtPh !== 'back') car.gtHillS = 0;   /* c742: 맵 끝에 붙어 미끄러지는 시간 */\n"
    "    if (car.gtHillS >= 2 && car.gtWX !== undefined) {   /* c742: 2초 넘게 미끄러졌다 → 들어가던 각도를 벽에 반사한 쪽으로 튕겨 나간다 */\n"
    "      const [nx, nz] = car.gtHN, dot = car.gtWX * nx + car.gtWZ * nz; let bx = car.gtWX - 2 * Math.min(0, dot) * nx + nx * 0.6, bz = car.gtWZ - 2 * Math.min(0, dot) * nz + nz * 0.6; const bl = Math.hypot(bx, bz) || 1;\n"
    "      car.gtPh = 'back'; car.gtT = 1.5; car.gtBX = bx / bl; car.gtBZ = bz / bl; car.gtB0X = car.x; car.gtB0Z = car.z; car.gtSt = 0; car.gtHillS = 0; car.tkPh = null; car.vx = car.gtBX * spd * 0.7; car.vz = car.gtBZ * spd * 0.7;   // 튕기듯 바로 그쪽으로\n"
    "    }\n"
    "    if (car.gtSt >= 2 && car.gtWX !== undefined) {   // c631:")
pathlib.Path('c742_patch.py').write_text('C742_R = ' + repr(R) + '\n')
print(len(R))
