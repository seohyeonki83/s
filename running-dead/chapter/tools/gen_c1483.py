import pathlib
s = pathlib.Path('c1482.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# 한 줄(같은 번호) 안에서 캐릭터가 안 겹치게
rep("{ k: 'cat', n: q(3) }];", "{ k: 'cat', n: q(3) }], G = CH_CG_K.slice();   /* c1483: 캐릭터 줄도 안 겹친다 */")
rep("c % 3 === 0 ? { k: 'chr', g: R(CH_CG_K) } :", "c % 3 === 0 ? { k: 'chr', g: G.splice(Math.floor(Math.random() * G.length), 1)[0] } :")
rep("return { ch, col, E, sp, spv: 4,", "return { ch, col, E, sp, spv: 5,")
rep("if (CH_SV.br.spv !== 4) {", "if (!(CH_SV.br.spv >= 4)) {")
rep("B.spv = 4; chSave(); }", "B.spv = 4; chSave(); }\n    if (CH_SV.br.spv === 4) { const B = CH_SV.br; for (let c = 3; c <= 8; c += 3) { const ks = B.col[c].L.map((l) => c + '_' + l).filter((k) => B.sp[k] && B.sp[k].k === 'chr'), used = new Set(ks.filter((k) => B.got[k]).map((k) => B.sp[k].g)); for (const k of ks) { if (!B.got[k] && used.has(B.sp[k].g)) { const G = CH_CG_K.filter((g) => !used.has(g)); B.sp[k] = { k: 'chr', g: G[Math.floor(Math.random() * G.length)] }; } used.add(B.sp[k].g); } } B.spv = 5; chSave(); }   /* c1483: 이미 있는 지도 — 겹친 캐릭터만 다른 캐릭터로 (받은 칸 · 먼저 나온 칸은 그대로) */")
pathlib.Path('c1483_patch.py').write_text('C1483_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
