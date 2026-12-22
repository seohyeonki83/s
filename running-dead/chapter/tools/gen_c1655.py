import pathlib
s = pathlib.Path('c1654.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:110])
    R.append((old, new) if n == 1 else (old, new, n))
i = s.index("  function chTcDispatch(M) {"); j = s.index("    M.pop = 0.35; const [px, pz] = chTcW(M, M.hx + 0.5, 0);", i)
rep(s[i:j], """  const CH_TC_OUT = {   /* c1655: 모습 단계 → [확률, 나오는 묶음] · shield = 방패 군인 (나머지는 따까리) */
    0: [[0.5, ['tr', 'tr', 'tr']], [0.5, ['tr', 'tr', 'trbot']]],
    2: [[0.7, ['tr', 'tr', 'trbot']], [0.3, ['soldier']]],
    3: [[0.5, ['soldier', 'tr', 'tr', 'tr', 'trbot']], [0.5, ['tr', 'tr', 'tr', 'trbot']]],
    4: [[0.3, ['shield', 'tr', 'tr', 'tr']], [0.3, ['robot', 'tr', 'tr', 'tr']], [0.4, ['tr', 'tr', 'tr', 'trbot']]] };
  const CH_TC_REP = 2;   /* c1655: 한 공장에서 같은 묶음이 이만큼 이어지면 다음엔 다른 묶음 */
  function chTcOutPick(M, k) {
    const all = CH_TC_OUT[k], id = (e) => e[1].join(), q = M.outN >= CH_TC_REP ? all.filter((e) => id(e) !== M.outK) : all, L = q.length ? q : all;
    let r = Math.random() * L.reduce((a, e) => a + e[0], 0), e = L[L.length - 1]; for (const x of L) if ((r -= x[0]) < 0) { e = x; break; }
    M.outN = id(e) === M.outK ? M.outN + 1 : 1; M.outK = id(e); return e[1];
  }
  function chTcDispatch(M) {
    const hunt = (c) => { c.mopHunt = true; return c; }, F0 = chTcOutPick(M, CH_TC_LV[chTcStg()]);
    if (F0[0] !== 'shield') F0.forEach((t, i) => { const [x, z] = chTcPut(M, i, F0.length); hunt(t === 'tr' ? chTcTrainee(x, z) : t === 'trbot' ? chTcTrBot(x, z) : chTcGun(x, z, t)); });
    else { const [x, z] = chTcPut(M, 0, 1), Ld = chTcShield(x, z), F = F0.slice(1);
      Ld.tbPv.x = x - M.ux * 1.2; Ld.tbPv.z = z - M.uz * 1.2;
      F.forEach((t, i) => { const [bx, bz] = chTcW(M, M.hx + 1.3, (i - (F.length - 1) / 2) * 0.9), c = t === 'tr' ? chTcTrainee(bx, bz) : t === 'trbot' ? chTcTrBot(bx, bz) : chTcGun(bx, bz, t); c.slotA = Math.random() * Math.PI * 2; c.slotK = rand(0.2, 0.75); c.tbLd = Ld; Ld.tbF.push(c); });
    }
""")
pathlib.Path('c1655_patch.py').write_text('C1655_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
