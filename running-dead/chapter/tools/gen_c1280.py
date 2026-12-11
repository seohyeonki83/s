import pathlib
s = pathlib.Path('c1279.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("* 0.99 /* c1273: 빨강 · 노랑 · 주황 빼고 1% ↓ */", "* 0.99 /* c1273: 빨강 · 노랑 · 주황 빼고 1% ↓ */ * 0.99 /* c1280: 빨강 · 노랑 · 주황 빼고 1% ↓ */")
rep("* 0.99 /* c1273 */)", "* 0.99 /* c1273 */ * 0.99 /* c1280 */)")
rep("* 0.99 /* c1273 */,", "* 0.99 /* c1273 */ * 0.99 /* c1280 */,")
rep("* 0.99 /* c1273 */ * 1.01 /* c1250", "* 0.99 /* c1273 */ * 0.99 /* c1280 */ * 1.01 /* c1250")
pathlib.Path('c1280_patch.py').write_text('C1280_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
