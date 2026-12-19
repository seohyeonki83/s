import pathlib
s = pathlib.Path('c1498.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# ── 1. 히드라 · 덩치도 넣을 때마다 +1 (3 · 4 · 5 …) · 전: 2칸마다 +1 (3 · 3 · 4 · 4 …)
rep("k === 'hyd' || k === 'arm' ? 3 + Math.floor(n / 2) :",
    "k === 'hyd' || k === 'arm' ? 3 + n /* c1499: 넣을 때마다 +1 (3 · 4 · 5 …) · 전: 2칸마다 +1 */ :")

# ── 2. 저장된 세팅이 포인트를 넘으면 — 비용이 바뀐 히드라 · 덩치부터 (많은 쪽부터) → 무기 · 장비 (높은 단계부터) → 일반 동료
rep("if (!k) k = U.find((q) => (S[q] || 0) > 0); if (!k) break;",
    "if (!k) k = U.find((q) => (S[q] || 0) > 0); { const h = (S.hyd || 0) >= (S.arm || 0) ? 'hyd' : 'arm'; if ((S[h] || 0) > 0) k = h; }   /* c1499: 히드라 · 덩치 먼저 */ if (!k) break;")

pathlib.Path('c1499_patch.py').write_text('C1499_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
