import pathlib
s = pathlib.Path('c1500.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# ── 1. 잔류제 — 타입 B · 한계 도전: 20 · 30 · 40 · 50% (전 17.5 · 35 · 52.5 · 70%) · 타입 A는 그대로
rep("  const gV = (key, st) => CH_GMAX[key] * Math.max(0, Math.min(4, st)) / 4;",
    "  const gV = (key, st) => key === 'linger' && (CH_TYPEB || CH_LIM) /* c1501: 잔류제 20 · 30 · 40 · 50% (타입 B · 한계 도전) */ ? (st >= 1 ? 10 + 10 * Math.min(4, st) : 0) : CH_GMAX[key] * Math.max(0, Math.min(4, st)) / 4;")

pathlib.Path('c1501_patch.py').write_text('C1501_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
