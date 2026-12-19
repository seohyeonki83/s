import pathlib
s = pathlib.Path('c1519.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# ── 곡사포도 건바이크 · 건잭과 한 묶음 — 죽으면 무기 100%
rep("chC.dr.push({ c, w: false }) /* c1519: 죽으면 장비나 무기 */", "chC.dr.push({ c, w: true }) /* c1520: 죽으면 무기 (건바이크 · 건잭과 한 묶음) */")
rep("/* c1519: 건트럭 · 건바이크 — 무기 */", "/* c1519: 건바이크 — 무기 */")

pathlib.Path('c1520_patch.py').write_text('C1520_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
