import pathlib
s = pathlib.Path('c1522.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# ── 타입 C 소대 — 군인 3~4 → 2~3
rep("else if (k === 1) { const n = 3 + (Math.random() < 0.5 ? 1 : 0);",
    "else if (k === 1) { const n = 2 /* c1523: 소대 군인 2~3 */ + (Math.random() < 0.5 ? 1 : 0);")
rep("   // 소대 — 군인 3~4", "   // 소대 — 군인 2~3")

pathlib.Path('c1523_patch.py').write_text('C1523_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
