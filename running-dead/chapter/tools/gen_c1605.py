import pathlib
s = pathlib.Path('c1604.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# 보스 4단계 저격 터렛 — 넉백 절반 · 데미지 1.2배
rep("b.tcHalf = P.me1 ? 0.5 * 0.7 * 0.85 * 1.1 /* c1601: 10% 올림 */", "b.tcSn4 = !!P.me1; b.tcHalf = P.me1 ? 0.5 * 0.7 * 0.85 * 1.1 * 1.2 /* c1605: 데미지 1.2배 */ /* c1601: 10% 올림 */")
rep("b.shotAt = null; b.tcHalf = false; }", "b.shotAt = null; b.tcHalf = false; b.tcSn4 = false; }")
rep("if (CHAPTER) { chKnock(z, c.foot.x, c.foot.z, 10); return; }", "if (CHAPTER) { chKnock(z, c.foot.x, c.foot.z, c.tcSn4 ? 5 /* c1605: 보스 4단계 저격 터렛 넉백 절반 */ : 10); return; }")
pathlib.Path('c1605_patch.py').write_text('C1605_R = ' + repr(R) + '\n')
print('GEN_OK', len(R))
