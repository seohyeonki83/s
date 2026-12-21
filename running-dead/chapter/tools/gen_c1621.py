import pathlib
s = pathlib.Path('c1620.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# D 바닥 = 튜토리얼 그대로 (방 = 밝은 타일 · 복도 = 조금 어두운 타일 · 1칸 줄눈) — D 전용 색 · 화살표는 뺀다
rep('      if (!CH_TL) for (const B of T) { const t = chTexOf(64, 64,', '      for (const B of T) { const t = chTexOf(64, 64,')
rep("      const U = CH_TD_U, FM = { room: flatMat(0x3d4b63), cor: flatMat(0x6a5a45), start: flatMat(0x3f6b52), battle: flatMat(0x6b3d3d) };\n      for (const [x, z, k] of CH_MAP.tdFloor) flat(U, U, x, z, FM[k] || FM.room, -0.925);\n      const cv = document.createElement('canvas'); cv.width = cv.height = 64; const cx = cv.getContext('2d'); cx.strokeStyle = '#ffffff'; cx.lineWidth = 9; cx.lineCap = 'round'; cx.lineJoin = 'round';\n      cx.beginPath(); cx.moveTo(18, 12); cx.lineTo(44, 32); cx.lineTo(18, 52); cx.stroke();\n      const at = new THREE.CanvasTexture(cv); at.colorSpace = THREE.SRGBColorSpace; const am = new THREE.MeshBasicMaterial({ map: at, transparent: true, opacity: 0.22, depthTest: false, depthWrite: false });\n      for (const [x, z, dx, dz] of CH_MAP.tdArrows) { const m = flat(U * 0.42, U * 0.42, x, z, am, -0.92); m.rotation.y = -Math.atan2(dz, dx); }", '      /* c1621: 바닥은 튜토리얼 그대로 — chFogInit의 타일 바닥 */')
pathlib.Path('c1621_patch.py').write_text('C1621_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
