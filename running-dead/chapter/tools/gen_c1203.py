import pathlib
s = pathlib.Path('c1202.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# ── 성장 1포인트 = 실제 능력치 +2% (전에는 +1%). 화면의 포인트 숫자 · 레벨 · 비용 (한 번 50 + 레벨 · 4번에 +1)은 그대로.
#    c1198 에서 +1 에 드는 유전자가 100 → 200 으로 늘었던 것을 효과 쪽에서 맞춘다 (1% 에 100 + 2 × 레벨).
#    내 체력 · 동료 체력 · 공격력 모두 CH_UPK (= 1 + CH_UP_K × 포인트) 하나로 들어간다.
rep("  const CH_UP_K = 0.01;   /* c615: +1 = +1% */",
    "  const CH_UP_K = 0.02;   /* c1203: 성장 +1 = 실제 +2% (화면의 포인트 숫자 · 비용은 그대로) */   /* c615: +1 = +1% */")
assert s.count('CH_UP_K') == 7, s.count('CH_UP_K')   # 정의 1 · 불러올 때 계산 3 (hp · ahp · atk) · 판 시작할 때 다시 계산 3 — 능력치로 가는 길은 이것뿐

pathlib.Path('c1203_patch.py').write_text('C1203_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
