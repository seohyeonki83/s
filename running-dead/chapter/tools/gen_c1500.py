import pathlib
s = pathlib.Path('c1499.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# ── 1. 무기 · 장비는 2부터 (2 · 3 · 4 …) · 일반 동료는 1부터 그대로 · 히드라 · 덩치는 3부터 그대로
rep(": 1 + n /* c1498: 무기 · 장비도 한 칸마다 +1 (1 · 2 · 3 …) · 전: 칸마다 2 */",
    ": k === 'ally' ? 1 + n : 2 + n /* c1500: 무기 · 장비는 2부터 (2 · 3 · 4 …) */ /* c1498: 무기 · 장비도 한 칸마다 +1 (1 · 2 · 3 …) · 전: 칸마다 2 */")

# ── 2. 포인트를 넘는 저장된 세팅 — 이번엔 무기 · 장비 값이 올라서 무기 · 장비(높은 단계부터) 먼저 → 일반 동료 → 히드라 → 덩치 (c1499의 히드라 · 덩치 먼저는 되돌림)
rep(" { const h = (S.hyd || 0) >= (S.arm || 0) ? 'hyd' : 'arm'; if ((S[h] || 0) > 0) k = h; }   /* c1499: 히드라 · 덩치 먼저 */", "")

pathlib.Path('c1500_patch.py').write_text('C1500_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
