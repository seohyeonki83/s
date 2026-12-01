import pathlib, re
s = pathlib.Path('c804.mjs').read_text()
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

# ══ c805: 사각 로봇 — 몸통 자체가 노리는 쪽으로 돈다 · 기관포 쪽으로 살짝 긴 직사각형 · 가운데 둥근 회전축에 기관포 · 어두운 테두리 투톤 ══
rep("  function chMakeRobot(c) { if (c.robot) return;",
"""  const chRRect = (hx, hy, r) => { const S = new THREE.Shape(); S.moveTo(-hx + r, -hy); S.lineTo(hx - r, -hy); S.quadraticCurveTo(hx, -hy, hx, -hy + r); S.lineTo(hx, hy - r); S.quadraticCurveTo(hx, hy, hx - r, hy); S.lineTo(-hx + r, hy); S.quadraticCurveTo(-hx, hy, -hx, hy - r); S.lineTo(-hx, -hy + r); S.quadraticCurveTo(-hx, -hy, -hx + r, -hy); return new THREE.ShapeGeometry(S, 6); };
  const CH_RB_H = RADIUS * 0.9, chRBodyOut = chRRect(CH_RB_H * 1.12, CH_RB_H, 0.13), chRBodyIn = chRRect(CH_RB_H * 1.12 - 0.07, CH_RB_H - 0.07, 0.09);   /* c805: 총 쪽(앞뒤)으로 12% 긴 몸 · 안쪽 판 */
  const chRRimMat = new THREE.MeshBasicMaterial({ color: 0x1b3310, transparent: true, depthTest: false, depthWrite: false });   /* c805: 어두운 테두리 */
  const chRPivO = new THREE.CircleGeometry(0.17, 24), chRPivI = new THREE.CircleGeometry(0.11, 24), chRPivMatO = new THREE.MeshBasicMaterial({ color: 0x1f2328, transparent: true, depthTest: false, depthWrite: false }), chRPivMatI = new THREE.MeshBasicMaterial({ color: 0x4f5862, transparent: true, depthTest: false, depthWrite: false });
  const chREmpty = new THREE.BufferGeometry();
  function chRoboBody(c) {                     // c805: 몸을 총 무리 안으로 옮겨 같이 돈다 — 테두리 · 몸(원래 재질 그대로라 맞으면 깜빡임도 그대로) · 회전축
    const g = c.aimGun, add = (geo, mat, ro) => { const m = new THREE.Mesh(geo, mat); m.renderOrder = ro; g.add(m); return m; };
    add(chRBodyOut, chRRimMat, 0.997); add(chRBodyIn, c.mesh.material, 0.998); add(chRPivO, chRPivMatO, 1.01); add(chRPivI, chRPivMatI, 1.011);
    c.mesh.geometry = chREmpty;   // 원래 몸(돌지 않음)은 그리지 않는다
  }
  function chMakeRobot(c) { if (c.robot) return;""")
rep("chGunShape(c, 'gatling');   /* c584: 기관포 */", "chGunShape(c, 'gatling');   /* c584: 기관포 */ chRoboBody(c);   /* c805 */")
pathlib.Path('c805_patch.py').write_text('C805_R = ' + repr(R) + '\n')
print(len(R))
