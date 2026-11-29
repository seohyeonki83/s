import pathlib
s = pathlib.Path('c639.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c640: 샷건 경찰 — 공격 거리 15% 줄임 (맞는 범위 · 다가가 쏘는 거리 둘 다) · 피해 40% 올림
rep("const R = c.sight * 0.8 * 0.7, dx = z.foot.x - c.foot.x,", "const R = c.sight * 0.8 * 0.7 * 0.85   /* c640: 15% 줄임 */, dx = z.foot.x - c.foot.x,")
rep("* (c.sg ? 0.5 : 1);   /* c573: 0.5배까지 다가가 쏜다 */", "* (c.sg ? 0.5 * 0.85 : 1);   /* c640: 15% 줄임 */   /* c573: 0.5배까지 다가가 쏜다 */")
rep("    const dmg = CH_DMG_PO / 5;\n    for (const t of nearIn(zCells, c.foot.x, c.foot.z, R + 1, chSgBuf)) {", "    const dmg = CH_DMG_PO / 5 * 1.4;   /* c640: 40% 올림 */\n    for (const t of nearIn(zCells, c.foot.x, c.foot.z, R + 1, chSgBuf)) {")
pathlib.Path('c640_patch.py').write_text('C640_R = ' + repr(R) + '\n')
print(len(R))
