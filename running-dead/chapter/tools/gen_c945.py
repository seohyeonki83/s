import pathlib, re
s = pathlib.Path('c944.mjs').read_text()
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

# 몸에 붙는 산성 거품: 몸 크기 배율과 상관없이 인간 크기 (0.34) · 그리고 15% 작게
rep("if (!e.acidS && e.mesh) { const s = new THREE.Sprite(chAcidMat); s.position.set(-0.15, 0.18, 0.025); s.scale.setScalar(0.34);",
    "if (!e.acidS && e.mesh) { const s = new THREE.Sprite(chAcidMat); s.position.set(-0.15, 0.18, 0.025); s.scale.setScalar(0.34 * CH_ACID_SZ / (e.mesh.scale.x || 1));   /* c945: 몸 크기와 상관없이 인간 기준 크기 · 15% 작게 */")
rep("s.scale.setScalar(sc * (want === 'goo' ? chGooSz() : 1)); s.renderOrder = UI - 0.95; g.add(s); } d.s.add(g); d.slime = g; }",
    "s.scale.setScalar(sc * (want === 'goo' ? chGooSz() : CH_ACID_SZ / (d.s.scale.x || 1))); s.renderOrder = UI - 0.95; g.add(s); } d.s.add(g); d.slime = g; }   /* c945: 드론 산성도 인간 기준 · 15% 작게 */")
# 부글부글 거품 15% 작게
rep("k *= 1.5 * 1.3 * 1.3;   /* c927", "k *= 1.5 * 1.3 * 1.3 * CH_ACID_SZ;   /* c945: 15% 작게 · c927")
rep("  const chAcidObjL = [];", "  const CH_ACID_SZ = 0.85;   /* c945: 산성 거품 크기 (15% 작게) */\n  const chAcidObjL = [];")
pathlib.Path('c945_patch.py').write_text('C945_R = ' + repr(R) + '\n')
print(len(R))
