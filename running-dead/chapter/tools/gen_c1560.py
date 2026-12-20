import pathlib
s = pathlib.Path('c1559.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("if (tcUp) chTcUpStart(tcUp, !!el.dataset.wp); }, CHAPTER && !boss ? Math.round(3050 * 2 / 3)", "if (tcUp) chTcUpStart(tcUp, !!el.dataset.wp); }, CHAPTER && tcUp ? Math.round(2200 * 2 / 3 * 0.85) /* c1560: 보스 변신 알람 — 글씨가 서서히 사라지지 않고 유지되다 바로 사라지며 카메라 출발 */ : CHAPTER && !boss ? Math.round(3050 * 2 / 3)")
rep("    if (U.ph === 0) { const t = Math.min(1, (now - U.t0) / 1000 / U.T0), e = ez(t);", "    if (U.ph === 0) { const t = Math.min(1, (now - U.t0) / 1000 / U.T0), e = 1 - Math.pow(1 - t, 3) /* c1560: 느린 출발 없이 바로 움직인다 */;")
pathlib.Path('c1560_patch.py').write_text('C1560_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
