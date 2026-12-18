import pathlib
s = pathlib.Path('c1468.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("""    const sp = chBrSpGen(col);   // c1468: 칸마다 스페셜 (캐릭터는 3칸마다)
    return { ch, col, E, sp, spv: 2,""", """    const sp = chBrSpGen(col, ch);   // c1468: 칸마다 스페셜 (캐릭터는 3칸마다)
    return { ch, col, E, sp, spv: 3,""")
rep("""  const chBrSpGen = (col) => { const R = (a) => a[Math.floor(Math.random() * a.length)], sp = {};""",
"""  const chBrSpGen = (col, ch) => { const R = (a) => a[Math.floor(Math.random() * a.length)], sp = {}, m = 1 + 0.01 * ((ch || 1) - 1), q = (n) => Math.round(n * m);   /* c1469: 보석 30 · 특성 포인트 5 · 강화제 50 · 촉매제 3 — 챕터마다 1%씩 (복리 아님, 반올림) */""")
rep("""R([{ k: 'gem', n: 60 }, { k: 'tp', n: 10 }, { k: 'enh', n: 200 }, { k: 'cat', n: 2 }]);""", """R([{ k: 'gem', n: q(30) }, { k: 'tp', n: q(5) }, { k: 'enh', n: q(50) }, { k: 'cat', n: q(3) }]);""")
rep("""    if (CH_SV.br.spv !== 2) { const B = CH_SV.br, o = B.sp || {}; B.sp = chBrSpGen(B.col); for (const k in o) if (B.got[k]) B.sp[k] = o[k]; B.spv = 2; chSave(); }""",
"""    if (CH_SV.br.spv !== 3) { const B = CH_SV.br, o = B.sp || {}; B.sp = chBrSpGen(B.col, B.ch); for (const k in o) if (B.got[k]) B.sp[k] = o[k]; B.spv = 3; chSave(); }""")
pathlib.Path('c1469_patch.py').write_text('C1469_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
