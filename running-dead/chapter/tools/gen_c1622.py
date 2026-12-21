import pathlib
s = pathlib.Path('c1621.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# 챕터 1의 1스테이지 = A 무조건 (들어갔던 칸 · 깬 칸도) — 들어갔던 칸은 예전 타입이 남아 있던 문제
rep('for (let c = 1; c <= 8; c++) { const g = g0 + c - 1; if (fx(c)) continue; if (g === 0) { S[0] = col[c].t = T[0]; continue; }', 'for (let c = 1; c <= 8; c++) { const g = g0 + c - 1; if (g === 0) { S[0] = col[c].t = T[0]; continue; } /* c1622: 들어갔던 칸이어도 A */ if (fx(c)) continue;')
rep('for (let c = 1; c <= 8; c++) S[g0 + c - 1] = fx(c) ? col[c].t : null;', 'for (let c = 1; c <= 8; c++) S[g0 + c - 1] = g0 + c - 1 === 0 ? T[0] /* c1622 */ : fx(c) ? col[c].t : null;')
rep('spv: 5, tv: 2 /* c1619 */,', 'spv: 5, tv: 3 /* c1622 */ /* c1619 */,')
rep('chMtFill(B.col, B.ch, fx); B.tv = 2; chSave(); }', "chMtFill(B.col, B.ch, fx); B.tv = 2; chSave(); }\n    if (!(CH_SV.br.tv >= 3)) { const B = CH_SV.br, fx = (c) => B.pk[c] !== undefined || B.col[c].L.some((l) => ['e', 'n', 'h'].some((q) => CH_SV.clr['b' + B.ch + '_' + c + '_' + l + q])); chMtFill(B.col, B.ch, fx); B.tv = 3; chSave(); }   /* c1622: 챕터 1의 1스테이지는 들어갔던 칸이어도 A로 (나머지 안 고른 칸도 다시 섞는다) */")
pathlib.Path('c1622_patch.py').write_text('C1622_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
