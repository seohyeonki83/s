import pathlib, re
s = pathlib.Path('c1063.mjs').read_text()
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

# c1064: 큰 미니맵 — 두 손가락으로 확대 · 축소, 한 손가락으로 끌어 옮기기, 톡 치면 닫기
rep("  let mmWin = null;", "  let mmWin = null, mmBV = null, mmVK = '', mmZ = 1, mmCX = 0, mmCZ = 0;   /* c1064: 큰 지도 확대 배율 · 가운데 */")
rep("    const u = sx / MM_REF_S;", "    const u = mmBV ? sx / Math.sqrt(mmBV.z) / MM_REF_S /* c1064: 확대하면 아이콘은 √배만 */ : sx / MM_REF_S;")
rep("    if (!L || L.w !== lw || L.h !== lh) {", "    if (!L || L.w !== lw || L.h !== lh || L.key !== mmVK) {")
rep("      L = { w: lw, h: lh, dim: chLayer(", "      L = { key: mmVK, w: lw, h: lh, dim: chLayer(")
rep("else m.drawImage(mmFog, 0, 0, W, H);   // 가 본 칸만 남긴다", "else if (mmBV) m.drawImage(mmFog, (mmBV.x0 - MM.x0) / MM_CELL, (mmBV.z0 - MM.z0) / MM_CELL, mmBV.Vx / MM_CELL, mmBV.Vz / MM_CELL, 0, 0, W, H); else m.drawImage(mmFog, 0, 0, W, H);   // 가 본 칸만 남긴다")
rep("      if (win) { const ix = X((B.x0 + B.x1) / 2) - szB / 2", "      if (win || mmBV) { const ix = X((B.x0 + B.x1) / 2) - szB / 2")
rep("    mmWin = null;\n", """    mmWin = null;
    if (CHAPTER) {   /* c1064: 큰 지도 = 배율 mmZ로 가운데 (mmCX, mmCZ) 둘레만 */
      mmClamp(); const Vx = (MM.x1 - MM.x0) / mmZ, Vz = (MM.z1 - MM.z0) / mmZ, x0 = mmCX - Vx / 2, z0 = mmCZ - Vz / 2, kx = W / Vx, kz = H / Vz;
      mmBV = { x0, z0, Vx, Vz, z: mmZ }; mmVK = [x0, z0, kx].map((v) => v.toFixed(3)).join(',');
      chMinimap(eyes, W, H, (x) => (x - x0) * kx, (z) => (z - z0) * kz, kx, kz); mmBV = null; mmVK = ''; return; }
""")
rep("""    mmEl.addEventListener('pointerdown', (e) => { e.stopPropagation(); e.preventDefault(); mmBig = !mmBig;
      if (mmBig && !paused) { paused = true; mmPaused = true; stopInput(); } else if (!mmBig && mmPaused) { mmPaused = false; paused = false; last = 0; }   // c499: 큰 지도를 연 동안 일시정지
      mmLayout(); });   // 누른 손가락은 조이스틱으로 안 넘어간다""",
"""    const mmPt = new Map(); let mmTap = null, mmRaf = 0;   /* c1064: 큰 지도 — 손가락 자리 · 톡 치기 판정 */
    const mmRedraw = () => { if (mmRaf) return; mmRaf = requestAnimationFrame(() => { mmRaf = 0; if (mmBig) { mmT = 0; updateMinimap(0); } }); };
    const mmPer = () => (MM.x1 - MM.x0) / mmZ / mmEl.getBoundingClientRect().width;   // 화면 1px = 몇 칸
    const mmZoomAt = (f, px, py) => { const R = mmEl.getBoundingClientRect(), p0 = mmPer(), wx = mmCX + (px - R.left - R.width / 2) * p0, wz = mmCZ + (py - R.top - R.height / 2) * p0;
      mmZ = Math.max(1, Math.min(16, mmZ * f)); const p1 = mmPer(); mmCX = wx - (px - R.left - R.width / 2) * p1; mmCZ = wz - (py - R.top - R.height / 2) * p1; mmClamp(); };
    const mmClose = () => { mmBig = false; mmPt.clear(); mmTap = null; if (mmPaused) { mmPaused = false; paused = false; last = 0; } mmLayout(); };
    mmEl.addEventListener('pointerdown', (e) => { e.stopPropagation(); e.preventDefault();
      if (!mmBig) { mmBig = true; if (!paused) { paused = true; mmPaused = true; stopInput(); }   // c499: 큰 지도를 연 동안 일시정지
        mmCX = me.foot.x; mmCZ = me.foot.z; mmLayout(); return; }   // c1064: 열 때는 내 자리가 가운데 (배율은 지난번 그대로)
      try { mmEl.setPointerCapture(e.pointerId); } catch (er) {}
      mmPt.set(e.pointerId, { x: e.clientX, y: e.clientY }); mmTap = mmPt.size === 1 ? { x: e.clientX, y: e.clientY, t: performance.now() } : null; });   // 누른 손가락은 조이스틱으로 안 넘어간다
    mmEl.addEventListener('pointermove', (e) => { const q = mmPt.get(e.pointerId); if (!mmBig || !q) return; e.stopPropagation(); e.preventDefault();
      if (mmTap && Math.hypot(e.clientX - mmTap.x, e.clientY - mmTap.y) > 8) mmTap = null;
      if (mmPt.size === 1) { const p = mmPer(); mmCX -= (e.clientX - q.x) * p; mmCZ -= (e.clientY - q.y) * p; mmClamp(); }   // 한 손가락 = 끌어 옮기기
      else { let o = null; for (const [id, v] of mmPt) if (id !== e.pointerId) { o = v; break; }   // 두 손가락 = 벌리면 확대 · 오므리면 축소 (두 손가락 가운데를 기준으로)
        const d0 = Math.hypot(q.x - o.x, q.y - o.y), d1 = Math.hypot(e.clientX - o.x, e.clientY - o.y), m0x = (q.x + o.x) / 2, m0y = (q.y + o.y) / 2, m1x = (e.clientX + o.x) / 2, m1y = (e.clientY + o.y) / 2;
        if (d0 > 4) mmZoomAt(d1 / d0, m0x, m0y); const p = mmPer(); mmCX -= (m1x - m0x) * p; mmCZ -= (m1y - m0y) * p; mmClamp(); }
      q.x = e.clientX; q.y = e.clientY; mmRedraw(); });
    const mmUp = (e) => { if (!mmPt.has(e.pointerId)) return; e.stopPropagation(); mmPt.delete(e.pointerId);
      if (mmTap && !mmPt.size && e.type === 'pointerup' && performance.now() - mmTap.t < 350) mmClose(); else if (!mmPt.size) mmTap = null; };   // 톡 치면 닫는다
    mmEl.addEventListener('pointerup', mmUp); mmEl.addEventListener('pointercancel', mmUp);
    mmEl.addEventListener('wheel', (e) => { if (!mmBig) return; e.preventDefault(); e.stopPropagation(); mmZoomAt(Math.exp(-e.deltaY * 0.002), e.clientX, e.clientY); mmRedraw(); }, { passive: false });""")
rep("  function mmLayout() {", """  function mmClamp() { const Vx = (MM.x1 - MM.x0) / mmZ, Vz = (MM.z1 - MM.z0) / mmZ;   /* c1064: 지도 밖으로 안 나가게 */
    mmCX = Math.max(MM.x0 + Vx / 2, Math.min(MM.x1 - Vx / 2, mmCX)); mmCZ = Math.max(MM.z0 + Vz / 2, Math.min(MM.z1 - Vz / 2, mmCZ)); }
  function mmLayout() {""")

pathlib.Path('c1064_patch.py').write_text('C1064_R = ' + repr(R) + '\n')
print(len(R))
