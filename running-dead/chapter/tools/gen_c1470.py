import pathlib
s = pathlib.Path('c1469.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("m = 1 + 0.01 * ((ch || 1) - 1)", "m = 1 + 0.05 * ((ch || 1) - 1) /* c1470: 챕터마다 5% (복리 아님) */")
rep("""    for (let c = 1; c <= 8; c++) for (const l of col[c].L) sp[c + '_' + l] = c % 3 === 0 ? { k: 'chr', g: R(CH_CG_K) } : R([{ k: 'gem', n: q(30) }, { k: 'tp', n: q(5) }, { k: 'enh', n: q(50) }, { k: 'cat', n: q(3) }]);""",
"""    for (let c = 1; c <= 8; c++) { const P = [{ k: 'gem', n: q(30) }, { k: 'tp', n: q(5) }, { k: 'enh', n: q(50) }, { k: 'cat', n: q(3) }];   /* c1470: 한 줄(칸) 안에서는 같은 보상이 안 겹친다 (캐릭터 줄은 빼고) */
      for (const l of col[c].L) sp[c + '_' + l] = c % 3 === 0 ? { k: 'chr', g: R(CH_CG_K) } : P.splice(Math.floor(Math.random() * P.length), 1)[0]; }""")
rep("""    if (CH_SV.br.spv !== 3) { const B = CH_SV.br, o = B.sp || {}; B.sp = chBrSpGen(B.col, B.ch); for (const k in o) if (B.got[k]) B.sp[k] = o[k]; B.spv = 3; chSave(); }""",
"""    if (CH_SV.br.spv !== 4) { const B = CH_SV.br, o = B.sp || {}; B.sp = chBrSpGen(B.col, B.ch); for (const k in o) if (B.got[k]) B.sp[k] = o[k]; B.spv = 4; chSave(); }""")
rep("return { ch, col, E, sp, spv: 3,", "return { ch, col, E, sp, spv: 4,")
pathlib.Path('c1470_patch.py').write_text('C1470_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
