import pathlib
s = pathlib.Path('c626.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c627: 적 소개 연출 — 카메라 이동은 그대로(0.4초), 나머지(화면이 어두워지는 것 · 이름이 튀어나오는 것)는 지금보다 3배 빠르게
#   어두워지는 시간 0.125 → 0.042초 · 이름이 튀어나오는 시간 0.175 → 0.058초
rep("  const CH_TUT_K = 0.5;   /* c624: 적 소개 연출에 걸리는 시간 배율 (0.5 = 2배 빠르게) */",
    "  const CH_TUT_K = 0.5, CH_TUT_FX = CH_TUT_K / 3;   /* c627: 카메라 이동은 그대로 · 나머지(어두워지기 · 이름 튀어나오기)는 3배 더 빠르게 */   /* c624: 적 소개 연출에 걸리는 시간 배율 (0.5 = 2배 빠르게) */")
rep("{ transition-duration: ' + 0.25 * CH_TUT_K + 's !important; } #stage #tut .nm { animation-duration: ' + 0.35 * CH_TUT_K + 's !important; }'",
    "{ transition-duration: ' + 0.25 * CH_TUT_FX + 's !important; } #stage #tut .nm { animation-duration: ' + 0.35 * CH_TUT_FX + 's !important; }'")
rep("hiOn(S ? S.bang : b ? b.mesh : null, HI_T * CH_TUT_K);", "hiOn(S ? S.bang : b ? b.mesh : null, HI_T * CH_TUT_FX);")
pathlib.Path('c627_patch.py').write_text('C627_R = ' + repr(R) + '\n')
print(len(R))
