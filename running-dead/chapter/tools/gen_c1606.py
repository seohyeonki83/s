import pathlib
s = pathlib.Path('c1605.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# 보통 · 어려움 (저격 터렛 2개) — 보스 4단계 저격 터렛 공격 속도 20% 느리게
rep("        P.atk = HIT_EVERY * 4; P.shT = 0; P.shAt = z; P.rc = 0; } }", "        P.atk = HIT_EVERY * 4 * (P.me1 && CH_DIF !== 'e' ? 1.25 /* c1606: 저격 터렛 2개일 때 공격 속도 20% ↓ (간격 1.25배) */ : 1); P.shT = 0; P.shAt = z; P.rc = 0; } }")
pathlib.Path('c1606_patch.py').write_text('C1606_R = ' + repr(R) + '\n')
print('GEN_OK', len(R))
