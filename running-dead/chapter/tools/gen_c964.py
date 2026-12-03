import pathlib, re
s = pathlib.Path('c963.mjs').read_text()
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


sub("if (CHAPTER) { c.r *= 1.3; c.snR = true; }", "if (CHAPTER) { c.r *= 1.3; c.snR = true; }", "if (CHAPTER) { c.r *= 1.3; c.snR = true; const rim = new THREE.Mesh(chSnRimGeo, chSnRimMat); rim.position.z = 0.002; c.mesh.add(rim); c.snRim = rim; }   /* c964: 빨간 테두리 */")
rep("    if (b.snR) { b.r /= 1.3; b.snR = false; }", "    if (b.snR) { b.r /= 1.3; b.snR = false; }\n    if (b.snRim) { b.mesh.remove(b.snRim); b.snRim = null; }   /* c964 */")
rep("  const chRRimMat = new THREE.MeshBasicMaterial(", "  const chSnRimGeo = new THREE.RingGeometry(RADIUS * 0.84, RADIUS, 48), chSnRimMat = new THREE.MeshBasicMaterial({ color: 0xe0242a, transparent: true, depthTest: false, depthWrite: false });   /* c964: 저격수 빨간 테두리 */\n  const chRRimMat = new THREE.MeshBasicMaterial(")
pathlib.Path('c964_patch.py').write_text('C964_R = ' + repr(R) + '\n')
print(len(R))
