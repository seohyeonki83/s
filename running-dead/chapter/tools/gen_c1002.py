import pathlib, re
s = pathlib.Path('c1001.mjs').read_text()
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


# 나: 어두운 테두리 바깥에 하얀 테두리 · 모든 유닛 위에 그린다 (UI 밑)
L = line("    if (CHAPTER) { const rim = new THREE.Mesh(new THREE.RingGeometry(RADIUS * 0.84, RADIUS, 48)")
rep(L, L + "\n    if (CHAPTER) { const wr = new THREE.Mesh(new THREE.RingGeometry(RADIUS * 0.995, RADIUS * 1.16, 48), new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, depthTest: false, depthWrite: false })); wr.position.z = 0.001; me.mesh.add(wr); me.wRim = wr; }   /* c1002: 내 하얀 바깥 테두리 — 잘 보이게 */")
rep("  function place() {\n", "  const CH_ME_RO = 5;   /* c1002: 내 몸 = 모든 유닛(0 ~ 1.x) 위 · UI(10) 밑 */\n  const chMeTop = (o) => { if (o.__ro0 === undefined) o.__ro0 = o.renderOrder || 0; if (o.__ro0 < UI - 1) o.renderOrder = o.__ro0 + CH_ME_RO; };\n  function place() {\n    if (CHAPTER && me && me.mesh) me.mesh.traverse(chMeTop);   /* c1002: 나중에 붙은 것(변이 테두리 · 후광)까지 */\n")
pathlib.Path('c1002_patch.py').write_text('C1002_R = ' + repr(R) + '\n')
print(len(R))
