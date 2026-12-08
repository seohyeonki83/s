import pathlib
s = pathlib.Path('c1188.mjs').read_text()
R = [
 ("const chFuryDur = () => 5 + 0.5 * chEu('fury_dur');", "const chFuryDur = (n = lvW('fury')) => 3 + 0.3 * Math.max(0, Math.min(10, n)) /* c1189: 판 안 3초 → 6초 */ + 0.5 * chEu('fury_dur');"),
 ("fury: '판 안: 공격 · 이동 · 덮치기 속도 1.5배 → 3배'", "fury: '판 안: 공격 · 이동 · 덮치기 속도 1.5배 → 3배 · 지속 3초 → 6초'"),
 ("fury: ['속도', (n) => `×${chEuF(chFuryK(n))}`]", "fury: ['속도', (n) => `×${chEuF(chFuryK(n))} · ${chEuF(chFuryDur(n))}초`]"),
 ("(n) => `공격·이동 속도 ×${chEuF(chFuryK(n))}`", "(n) => `공격·이동 속도 ×${chEuF(chFuryK(n))} · ${chEuF(chFuryDur(n))}초`"),
]
for a,_ in R: assert s.count(a)==1, a
pathlib.Path('c1189_patch.py').write_text('C1189_R = ' + repr(R) + '\n'); print('GEN_OK')
