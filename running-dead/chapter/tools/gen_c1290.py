import pathlib
s = pathlib.Path('c1289.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("    updateSmell();\n    renderer.render(scene, camera);", "    updateSmell();\n    if (CHAPTER) chEdgeDraw();   /* c1290 */\n    renderer.render(scene, camera);")
rep("  function chObjPts() {", """  let chEdgeCv = null; const chEdgeV = new THREE.Vector3();
  function chEdgeDraw() {   /* c1290: 보스를 깬 뒤 잔당 — 화면 밖이면 화면 가장자리에 미니맵과 같은 빨간 해골 (다른 단락 적은 빼고) */
    const on = CH_RUN && !CH_TYPEB && chSf.bossOut && !chSf.won && !chRunOver && !chBossAlive();
    if (!chEdgeCv) { if (!on) return; chEdgeCv = document.createElement('canvas'); chEdgeCv.style.cssText = 'position:absolute;left:0;top:0;width:100%;height:100%;pointer-events:none'; renderer.domElement.after(chEdgeCv); /* 게임 화면 바로 위 · 다른 UI 밑 */ }
    const dpr = Math.min(2, window.devicePixelRatio || 1), W = Math.round(stage.clientWidth * dpr), H = Math.round(stage.clientHeight * dpr);
    if (chEdgeCv.width !== W || chEdgeCv.height !== H) { chEdgeCv.width = W; chEdgeCv.height = H; }
    const g = chEdgeCv.getContext('2d'); g.clearRect(0, 0, W, H); if (!on) return;
    const s = 11 * dpr, m = s * 1.6, cx = W / 2, cy = H / 2, pul = 1 + 0.12 * Math.sin(performance.now() / 160);
    for (const [x, z] of chObjPts()) {
      if (chMopFar({ x, z })) continue;
      chEdgeV.set(x, 0.8, z).project(camera); let dx = chEdgeV.x * cx, dy = -chEdgeV.y * cy; if (chEdgeV.z > 1) { dx = -dx; dy = -dy; }
      if (chEdgeV.z <= 1 && Math.abs(dx) < cx - m * 0.5 && Math.abs(dy) < cy - m * 0.5) continue;   // 화면 안이면 안 띄운다
      const t = Math.min((cx - m) / Math.max(1e-6, Math.abs(dx)), (cy - m) / Math.max(1e-6, Math.abs(dy)));
      const px = cx + dx * t, py = cy + dy * t, a = Math.atan2(dy, dx);
      g.fillStyle = '#ff3030'; g.beginPath(); g.moveTo(px + Math.cos(a) * s * 1.9, py + Math.sin(a) * s * 1.9); g.lineTo(px + Math.cos(a + 0.5) * s * 1.3, py + Math.sin(a + 0.5) * s * 1.3); g.lineTo(px + Math.cos(a - 0.5) * s * 1.3, py + Math.sin(a - 0.5) * s * 1.3); g.closePath(); g.fill();   // 그쪽을 가리키는 작은 삼각형
      chSkull(g, px, py, s * pul);
    }
  }
  function chObjPts() {""")
pathlib.Path('c1290_patch.py').write_text('C1290_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
