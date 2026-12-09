import pathlib
s = pathlib.Path('c1222.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# ── 동료가 감염시키는 속도 15% 빠르게 (감염 게이지 차는 시간 ÷ 1.15) — 나는 그대로
rep("/ 1.05 /* c1148: 동료 5% 더 (c1147 15% 취소) */)", "/ 1.05 /* c1148: 동료 5% 더 (c1147 15% 취소) */ / 1.15 /* c1223: 동료 감염 15% 빠르게 */)")
pathlib.Path('c1223_patch.py').write_text('C1223_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
