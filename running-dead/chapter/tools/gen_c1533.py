import pathlib
s = pathlib.Path('c1532.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# ── 1. 타입 C 집 안 인원 절반 (주황 3~5 + 빨강 2~5 → 그 절반 · 소수는 확률로 올림)
rep("let k = R2(lo, hi); if (type === 'vig') k = chRedN(k); for (let i = 0; i < k; i++) inPut(B, type); } continue; }",
    "let k = R2(lo, hi); if (type === 'vig') k = chRedN(k); if (B.type === 'house') { const h = k / 2; k = Math.floor(h) + (Math.random() < h % 1 ? 1 : 0); } /* c1533: 집 안 인원 절반 */ for (let i = 0; i < k; i++) inPut(B, type); } continue; }")

pathlib.Path('c1533_patch.py').write_text('C1533_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
