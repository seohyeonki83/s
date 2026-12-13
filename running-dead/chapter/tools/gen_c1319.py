import pathlib
s = pathlib.Path('c1318.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("const CH_ALL = 0.98;", "const CH_ALL = 0.98 * 1.02;   /* c1319: 전체 +2 (c1318 상태 = 100 → 102) */")
rep("(1 + 0.10 * Math.max(0, CH_STG - 1) + (CH_DIF === 'h' ? 0.06 : CH_DIF === 'n' ? 0.03 : 0))",
    "(1 + (0.11 * Math.max(0, CH_STG - 1) + (CH_DIF === 'h' ? 0.07 : CH_DIF === 'n' ? 0.03 : 0)) / 1.02) /* c1319: 간격 3 · 4 · 4 = 챕터마다 +11 (c1318 상태 = 100 기준 점수로 정확히 더해지게 전체 1.02로 나눔: 102 · 105 · 109 · 113 · 116 · 120 …) */")
import pathlib
pathlib.Path('c1319_patch.py').write_text('C1319_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
