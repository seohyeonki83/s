import pathlib
s = pathlib.Path('c1234.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
# ── 재생가스 힐링: 1초마다 한 번 (도트처럼) + 몸 위에 '+N' (N = 무기 강화 고급 단계 1 → 10, 보이는 숫자만)
rep("    if (hl > 0) for (const z of bodies) if (isZombie(z) && z.hp > 0 && z.hp < z.maxHp && chInGas(z)) z.hp = Math.min(z.maxHp, z.hp + z.maxHp * hl * dt);",
    "    if (hl > 0) for (const z of bodies) { if (!isZombie(z) || !(z.hp > 0) || !chInGas(z)) { z.ghT = 0; continue; } if ((z.ghT = (z.ghT || 0) + dt) < CH_DOT_T) continue; z.ghT -= CH_DOT_T; if (z.hp >= z.maxHp) continue; z.hp = Math.min(z.maxHp, z.hp + z.maxHp * hl * CH_DOT_T); if (z.mesh && z.mesh.visible) chHealPop(z.foot.x + 0.6, z.foot.z, chEu('gas_dmg')); }   // c1235: 1초마다 · 화면은 +단계 (실제 회복 = 최대 체력의 2 → 5%)")
rep("  const chHitTexC = new Map();",
    """  const chHealTexC = new Map();
  function chHealPop(x, z, n, y = 1.3) { n = Math.round(n);   // c1235: 회복 도트 '+n' — 밝은 초록
    let t = chHealTexC.get(n); if (!t) { const cv = document.createElement('canvas'); cv.width = 128; cv.height = 64; const g = cv.getContext('2d'); g.font = '800 52px system-ui, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineWidth = 10; g.strokeStyle = 'rgba(0,0,0,0.75)'; g.strokeText('+' + n, 64, 34); g.fillStyle = '#5ff08a'; g.fillText('+' + n, 64, 34); t = new THREE.CanvasTexture(cv); chHealTexC.set(n, t); }
    const f = puff(x, y, z, 0xffffff, 0.5, 0.5, 0.75, 0, 0.9, 0, 1); f.s.material.map = t; f.s.scale.set(1.5, 0.75, 1); f.fixedScale = true; f.late = true; f.s.renderOrder = UI_ME + 90;
  }
  const chHitTexC = new Map();""")
pathlib.Path('c1235_patch.py').write_text('C1235_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
