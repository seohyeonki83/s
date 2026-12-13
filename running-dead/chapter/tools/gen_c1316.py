import pathlib
s = pathlib.Path('c1315.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
# c1316: 장비 별 — 먹었을 때는 별 없음, 업그레이드마다 ★1개, 3번째가 MAX (값은 그대로)
rep("`<span style=\"color:#ffd34d\">${'★'.repeat(Math.min(4, n + 1))}</span>` /* c1313: 장비는 먹은 순간이 1단계 = ★1 (가방도) */",
    "(n ? `<span style=\"color:#ffd34d\">${'★'.repeat(Math.min(3, n))}</span>` : '') /* c1316: 먹었을 때는 별 없음 · 업그레이드마다 ★1 · 3번째 = MAX */")
rep("if (!n && !(CHAPTER && el.classList.contains('pbadge')) /* c1313: 장비는 1단계부터 ★ */) {", "if (!n /* c1316: 먹기만 한 장비는 별 없음 */) {")

import pathlib
pathlib.Path('c1316_patch.py').write_text('C1316_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
