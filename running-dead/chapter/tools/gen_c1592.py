import pathlib
s = pathlib.Path('c1591.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("    if (CHAPTER && a && (a.tcU === 'tr' || a.tcU === 'trbot')) dmg *=", "    if (CHAPTER && a && (a.tcTur || a.tcRoof)) dmg *= 0.85;   /* c1592: 보스에 달린 터렛 공격력 15% 낮춤 */\n    if (CHAPTER && a && (a.tcU === 'tr' || a.tcU === 'trbot')) dmg *=")
rep("b.tcHalf = P.me1 ? 0.5 * 0.7 : 0.7;", "b.tcHalf = P.me1 ? 0.5 * 0.7 * 0.85 /* c1592: 보스 저격 터렛 15% 낮춤 */ : 0.7;")
pathlib.Path('c1592_patch.py').write_text('C1592_R = ' + repr(R) + '\n')
print('GEN_OK', len(R))
