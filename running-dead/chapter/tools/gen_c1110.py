import pathlib
s = pathlib.Path('c1109.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, a
    R.append((a, b))
rep("(CHAPTER ? 2 : 1.7) + (CHAPTER ? 0.3 /* c1061: 2칸 · 10단계 5칸 */ * Math.min(10, lvW('bomb'))",
    "(CHAPTER ? 2.5 /* c1110: 처음 2.5칸 */ : 1.7) + (CHAPTER ? 0.25 /* c1110: 2.5칸 · 끝 5칸 그대로 (c1061: 2칸 · 0.3씩) */ * Math.min(10, lvW('bomb'))")
rep("bomb: (n) => `터지는 범위 ${chEuF(2 + 0.3 * n + 0.085 * chTrait('bomb'))}칸", "bomb: (n) => `터지는 범위 ${chEuF(2.5 + 0.25 * n + 0.085 * chTrait('bomb'))}칸")
rep("bomb: ['범위', (n) => `${chEuF(2 + 0.3 * n + 0.085 * chTrait('bomb'))}칸`]", "bomb: ['범위', (n) => `${chEuF(2.5 + 0.25 * n + 0.085 * chTrait('bomb'))}칸`]")
rep("`폭발 범위 ${chEuF(2 + 0.3 * Math.min(10, n) + 0.085 * chTrait('bomb'))}", "`폭발 범위 ${chEuF(2.5 + 0.25 * Math.min(10, n) + 0.085 * chTrait('bomb'))}")
pathlib.Path('c1110_patch.py').write_text('C1110_R = ' + repr(R) + '\n'); print('GEN_OK')
