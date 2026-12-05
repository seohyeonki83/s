import pathlib, re
s = pathlib.Path('c1068.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor))
    i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def subs(anchor, pairs):
    L = line(anchor); N = L
    for x, y in pairs:
        assert N.count(x) == 1, (anchor[:60], x[:80], N.count(x)); N = N.replace(x, y)
    rep(L, N)
def sub(anchor, x, y): subs(anchor, [(x, y)])

# c1069: 팀 Z = 바리케이트 3 + 터렛 2 + 군사 로봇 1 + 군인 2. 로봇 · 군인은 유혹된다 — 바리케이트 뒤 자기 자리가 사수지역
rep("const CH_TZ_MEN = [['tur', -0.4, -1.5], ['tur', -0.4, 0], ['tur', -0.4, 1.5]];   // c1068: 터렛 3대 — 바리케이트 부채꼴 뒤",
    "const CH_TZ_MEN = [['tur', -0.4, -1.5], ['robot', -0.4, 0], ['tur', -0.4, 1.5], ['soldier', -1.7, -0.8], ['soldier', -1.7, 0.8]];   // c1069: 터렛 2 (양옆) · 군사 로봇 (가운데) · 군인 2 (뒤)")
rep("""    for (const [, u, v] of CH_TZ_MEN) { const c = addCitizen(T.x, T.z, square(T.x, T.z), 'soldier'); chMakeTurret(c);
      c.tz = T; c.tzU = u; c.tzV = v; c.fixed = true; c.noLure = true; c.met = true; c.sleep = false; T.men.push(c); }""",
"""    for (const [t, u, v] of CH_TZ_MEN) { const c = addCitizen(T.x, T.z, square(T.x, T.z), t === 'robot' ? 'robot' : 'soldier'); c.tz = T; c.tzU = u; c.tzV = v; c.met = true; c.sleep = false;
      if (t === 'tur') { chMakeTurret(c); c.fixed = true; c.noLure = true; }
      else { c.noLure = false; c.gar = true; c.noMaster = true; c.master = null; c.hold = { x: T.x, z: T.z }; c.post = c.area = { x0: 0, z0: 0, x1: 0, z1: 0 }; c.tzM = true; }   // 사수지역 = 바리케이트 뒤 자기 자리 (유혹되면 갔다가 돌아온다)
      T.men.push(c); }""")
rep("""    for (const c of T.men) { if (!chTzLive(c)) continue; const x = T.x + ux * c.tzU + vx * c.tzV, z = T.z + uz * c.tzU + vz * c.tzV;
      c.foot.x = x; c.foot.z = z; c.px = x; c.pz = z; c.pin = [x, z]; if (c.vel) c.vel.set(0, 0); }""",
"""    for (const c of T.men) { if (!chTzLive(c)) continue; const x = T.x + ux * c.tzU + vx * c.tzV, z = T.z + uz * c.tzU + vz * c.tzV;
      if (c.tzM) { const hx = c.hold.x, hz = c.hold.z; c.hold.x = x; c.hold.z = z; const A = c.post; A.x0 = x - 0.7; A.z0 = z - 0.7; A.x1 = x + 0.7; A.z1 = z + 0.7; c.area = A;
        if (c.state === 'normal' && !c.recall && Math.hypot(c.foot.x - hx, c.foot.z - hz) <= CH_HOLD_NEAR + 0.3) { c.foot.x = x; c.foot.z = z; c.px = x; c.pz = z; if (c.vel) c.vel.set(0, 0); c.goal = null; }   // 자리에 있던 사람은 팀과 같이 옮긴다
        continue; }
      c.foot.x = x; c.foot.z = z; c.px = x; c.pz = z; c.pin = [x, z]; if (c.vel) c.vel.set(0, 0); }""")
rep("for (const c of T.men) if (c.state !== 'held') c.fixed = true;", "for (const c of T.men) if (c.turret && c.state !== 'held') c.fixed = true;")
rep("(바리케이트 3 부채꼴 + 터렛 3)", "(바리케이트 3 부채꼴 + 터렛 2 + 군사 로봇 1 + 군인 2)")
rep("(c.lureT = (c.lureT || 0) + dt) >= (c.robot ? (c.robotLure || 0)", "(c.lureT = (c.lureT || 0) + dt) >= (c.robot && !c.tzM /* c1069: 팀 Z 군사 로봇은 사람처럼 홀린다 */ ? (c.robotLure || 0)")
# 출동 = 단락 보물상자 90% 파괴 · 팀 수 = 상자 수의 50% — 나에게 가까운 건물부터 빼고 먼 건물들에서
rep("if (!n || d / n < 0.7 - 1e-9) return;", "if (!n || d / n < 0.9 - 1e-9) return;   /* c1069: 90% */")
rep('    chTz.zones[zi] = true; const k = Math.max(1, Math.round(n * 0.7)), pick = [];\n    let far = null, fd = -1; for (const B of L) { const q = Math.hypot((B.x0 + B.x1) / 2 - me.foot.x, (B.z0 + B.z1) / 2 - me.foot.z); if (q > fd) { fd = q; far = B; } }\n    if (far) pick.push(far);\n    while (pick.length < Math.min(k, L.length)) { let bb = null, bd = -1;   // 가장 먼 점 고르기 — 고르게\n      for (const B of L) { if (pick.includes(B)) continue; const cx = (B.x0 + B.x1) / 2, cz = (B.z0 + B.z1) / 2; const q = Math.min(...pick.map((P) => Math.hypot((P.x0 + P.x1) / 2 - cx, (P.z0 + P.z1) / 2 - cz))); if (q > bd) { bd = q; bb = B; } }\n      pick.push(bb); }', "    chTz.zones[zi] = true; const k = Math.max(1, Math.round(n * 0.5)), dm = (B) => Math.hypot((B.x0 + B.x1) / 2 - me.foot.x, (B.z0 + B.z1) / 2 - me.foot.z);   /* c1069: 50% — 가까운 건물부터 뺀다 */\n    const pick = L.slice().sort((A, B) => dm(B) - dm(A)).slice(0, k);")
rep("내 단락 보물상자 70% 파괴 → 그 수의 70%만큼 팀", "내 단락 보물상자 90% 파괴 → 그 수의 50%만큼 팀 (나에게서 먼 건물들)")

pathlib.Path('c1069_patch.py').write_text('C1069_R = ' + repr(R) + '\n')
print(len(R))
