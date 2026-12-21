import pathlib
s = pathlib.Path('c1631.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("* 0.9 /* c1626: 10% 낮춤 */;", "* 0.9 /* c1626: 10% 낮춤 */ * 0.9 /* c1632: 10% 더 낮춤 */;")
rep(": 0.7) * 2 /* c1612: 보스 저격 터렛 데미지 2배 */;", ": 0.7) * 2 /* c1612: 보스 저격 터렛 데미지 2배 */ * 0.75 /* c1632: 보스 저격 터렛 데미지 25% 낮춤 */;")
pathlib.Path('c1632_patch.py').write_text('C1632_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
