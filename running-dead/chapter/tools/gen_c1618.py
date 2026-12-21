import pathlib
s = pathlib.Path('c1617.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("if (CH_TUT) mmEl.style.display = 'none';", "if (CH_TUT || CH_TL /* c1618: 타입 D도 */) mmEl.style.display = 'none';")
rep("if (CH_TUT) { chFogTick(eyes);", "if (CH_TL) chFogTick(eyes);   /* c1618: 타입 D — 튜토리얼처럼 안 본 곳은 검정 */\n    if (CH_TUT) { chFogTick(eyes);")
rep("|| null; }   /* c1616 */", "|| null; chFogInit(); /* c1618: 타입 D — 튜토리얼처럼 안 본 곳은 검정 */ }   /* c1616 */")
rep("        for (const B of T) for (const D of B.locks) { const off", "        if (!CH_TL) for (const B of T) for (const D of B.locks) { const off")
rep("      for (const B of T) { const t = chTexOf(64, 64,", "      if (!CH_TL) for (const B of T) { const t = chTexOf(64, 64,")
rep("if (!CH_TL) chOutPlace();", "fog.material.opacity = CH_TL ? 1 : FOG; fog.material.color.setHex(CH_TL ? 0 : 0x0b0b0d);   /* c1618: 타입 D — 시야 밖도 회색 대신 완전 검정 */ if (!CH_TL) chOutPlace();")
pathlib.Path('c1618_patch.py').write_text('C1618_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
