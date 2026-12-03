import pathlib, re
s = pathlib.Path('c931.mjs').read_text()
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

subs("const COLOR = { me:", [("me: 0x3f5226 ", "me: 0x3f5028 /* c932: 채도 10% 낮춤 */ "), ("ally: 0x7d9450 ", "ally: 0x6d7f49 /* c932: 12% 어둡게 · 채도 10% 낮춤 */ ")])
rep("puff(x, 0.6, z, i % 2 ? 0x7ed3a0 : 0x7d9450", "puff(x, 0.6, z, i % 2 ? 0x7ed3a0 : 0x6d7f49")
rep("type === 'zombie' ? '#7d9450'", "type === 'zombie' ? '#6d7f49'")
sub("c.mesh.geometry = chRSqGeo; c.mesh.material.color.setHex(0x2f5a1a); c.baseCol = 0x2f5a1a;", "setHex(0x2f5a1a); c.baseCol = 0x2f5a1a;", "setHex(0x5b4f2c); c.baseCol = 0x5b4f2c;   /* c932: 군사 로봇 진한 갈색 (군인 갈색 계열) */")
rep("t.mesh.material.color.setHex(0x4d5560);", "t.mesh.material.color.setHex(0x5a5246 /* c932: 터렛 갈색 섞인 회색 */);", 5)
rep("b.turret ? 0x4d5560 : b.boss", "b.turret ? 0x5a5246 : b.boss")   # 깜빡인 뒤 돌아갈 색
rep("[0x2f5a1a, 0x2a2f35, 0x151515]", "[0x5b4f2c, 0x2a2f35, 0x151515]", 2)   # 터질 때 파편
rep("[0x4d5560, 0x2a2f35, 0x151515]", "[0x5a5246, 0x2a2f35, 0x151515]")
pathlib.Path('c932_patch.py').write_text('C932_R = ' + repr(R) + '\n')
print(len(R))
