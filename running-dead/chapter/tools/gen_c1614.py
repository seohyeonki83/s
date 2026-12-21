import pathlib
s = pathlib.Path('c1613.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("if (CHAPTER && a && (a.tcU === 'tr' || a.tcU === 'trbot')) dmg *= 0.8 * 0.85 /* c1587: 15% 더 */;", "if (CHAPTER && a && (a.tcU === 'tr' || a.tcU === 'trbot')) dmg *= 0.8 * 0.85 /* c1587: 15% 더 */ * (a.tcU === 'trbot' ? 1.15 : 1) /* c1614: 훈련 로봇 공격력 15% 올림 (체력 그대로) */;")
rep("b.tcHalf = (P.me1 ? 0.5 * 0.7 * 0.85 * 1.1 * 1.2 /* c1605: 데미지 1.2배 */", "b.tcHalf = (P.me1 ? 0.5 * 0.7 * 0.85 * 1.1 * 1.2 * 1.5 /* c1614: 마지막 저격 터렛 데미지 1.5배 */ /* c1605: 데미지 1.2배 */")
pathlib.Path('c1614_patch.py').write_text('C1614_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
