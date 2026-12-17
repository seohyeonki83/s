import pathlib
s = pathlib.Path('c1419.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("      if (bd > z.r + (t.r || BODY) + (MELEE - 2 * BODY) / 3 || !chSameSp(t.space, z.space))", "      if ((CHAPTER && t.shR ? chTbShD(t, z.foot.x, z.foot.z) /* c1420: 방패 로봇은 방패 판까지 */ : bd) > z.r + (t.r || BODY) + (MELEE - 2 * BODY) / 3 || !chSameSp(t.space, z.space))")
import pathlib; pathlib.Path('c1420_patch.py').write_text('C1420_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
