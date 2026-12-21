import pathlib
s = pathlib.Path('c1611.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("b.tcHalf = P.me1 ? 0.5 * 0.7 * 0.85 * 1.1 * 1.2 /* c1605: 데미지 1.2배 */ /* c1601: 10% 올림 */ /* c1592: 보스 저격 터렛 15% 낮춤 */ : 0.7;",
    "b.tcHalf = (P.me1 ? 0.5 * 0.7 * 0.85 * 1.1 * 1.2 /* c1605: 데미지 1.2배 */ /* c1601: 10% 올림 */ /* c1592: 보스 저격 터렛 15% 낮춤 */ : 0.7) * 2 /* c1612: 보스 저격 터렛 데미지 2배 */;")
rep("dmg *= 0.85 * 1.1 /* c1601: 10% 올림 */;", "dmg *= 0.85 * 1.1 /* c1601: 10% 올림 */ * 1.2 /* c1612: 20% 더 */;")
pathlib.Path('c1612_patch.py').write_text('C1612_R = ' + repr(R) + '\n')
print('GEN_OK', len(R))
