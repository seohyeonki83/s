import pathlib
s = pathlib.Path('c1242.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
# ── 자폭 스위치: 판 안 끝(10단계) 범위 5칸 → 6칸 (1.2배) · 처음 2.5칸 그대로 → 단계마다 0.25 → 0.35칸
rep("(CHAPTER ? 0.25 /* c1110", "(CHAPTER ? 0.35 /* c1243: 끝 5 → 6칸 (1.2배) */ /* c1110")
rep("`터지는 범위 ${chEuF(2.5 + 0.25 * n +", "`터지는 범위 ${chEuF(2.5 + 0.35 * n /* c1243 */ +")
rep("`폭발 범위 ${chEuF(2.5 + 0.25 * Math.min(10, n) +", "`폭발 범위 ${chEuF(2.5 + 0.35 * Math.min(10, n) /* c1243 */ +")
pathlib.Path('c1243_patch.py').write_text('C1243_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
