import pathlib, re
s = pathlib.Path('c1067.mjs').read_text()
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

# c1068: 팀 Z 인원 = 터렛 3대 (무기에 밀리거나 오작동하지 않는다)
rep("const CH_TZ_MEN = [['sg', 0.2, -0.85], ['sg', 0.2, 0.85], ['soldier', -1.3, -1.5], ['soldier', -1.3, 0], ['soldier', -1.3, 1.5]];   // 진압 로봇이 앞 · 군인이 그 뒤",
    "const CH_TZ_MEN = [['tur', -0.4, -1.5], ['tur', -0.4, 0], ['tur', -0.4, 1.5]];   // c1068: 터렛 3대 — 바리케이트 부채꼴 뒤")
rep("""    for (const [t, u, v] of CH_TZ_MEN) { const c = addCitizen(T.x, T.z, square(T.x, T.z), t === 'sg' ? 'police' : 'soldier'); if (t === 'sg') chMakeSg(c);
      c.tz = T; c.tzU = u; c.tzV = v; c.fixed = true; c.noLure = true; c.met = true; c.sleep = false; T.men.push(c); }""",
"""    for (const [, u, v] of CH_TZ_MEN) { const c = addCitizen(T.x, T.z, square(T.x, T.z), 'soldier'); chMakeTurret(c);
      c.tz = T; c.tzU = u; c.tzV = v; c.fixed = true; c.noLure = true; c.met = true; c.sleep = false; T.men.push(c); }""")
rep("c.foot.x = x; c.foot.z = z; c.px = x; c.pz = z; if (c.vel) c.vel.set(0, 0); }", "c.foot.x = x; c.foot.z = z; c.px = x; c.pz = z; c.pin = [x, z]; if (c.vel) c.vel.set(0, 0); }")
rep("// ── c1067: 팀 Z — 내 단락 보물상자 70% 파괴 → 그 수의 70%만큼 팀 (바리케이트 3 부채꼴 + 군인 3 + 진압 로봇 2)", "// ── c1067 · c1068: 팀 Z — 내 단락 보물상자 70% 파괴 → 그 수의 70%만큼 팀 (바리케이트 3 부채꼴 + 터렛 3)")

pathlib.Path('c1068_patch.py').write_text('C1068_R = ' + repr(R) + '\n')
print(len(R))
