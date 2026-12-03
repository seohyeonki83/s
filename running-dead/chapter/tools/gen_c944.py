import pathlib, re
s = pathlib.Path('c943.mjs').read_text()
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

subs("const COLOR = { me:", [("me: 0x2b4d36 ", "me: 0x2f553b /* c944: 밝기 10% ↑ */ "), ("ally: 0x355941 ", "ally: 0x3a6248 /* c944: 밝기 10% ↑ */ ")])
rep("puff(x, 0.6, z, i % 2 ? 0x7ed3a0 : 0x355941", "puff(x, 0.6, z, i % 2 ? 0x7ed3a0 : 0x3a6248")
rep("type === 'zombie' ? '#355941'", "type === 'zombie' ? '#3a6248'")
rep("    me = addBody('me', 0, 0);\n", "    me = addBody('me', 0, 0);\n    if (CHAPTER) { const rim = new THREE.Mesh(new THREE.RingGeometry(RADIUS * 0.84, RADIUS, 48), new THREE.MeshBasicMaterial({ color: 0x1f3726, transparent: true, depthTest: false, depthWrite: false })); rim.position.z = 0.002; me.mesh.add(rim); me.rim = rim; }   /* c944: 내 테두리 — 내 색보다 어두운 녹색 (변이 검은 테두리가 그 위에) */\n")
pathlib.Path('c944_patch.py').write_text('C944_R = ' + repr(R) + '\n')
print(len(R))
