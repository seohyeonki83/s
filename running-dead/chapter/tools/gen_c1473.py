import pathlib
s = pathlib.Path('c1472.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("  function chOrange10() {", """  let chFirstMixN = null;
  function chFirstMix() {                      /* c1473: 튜토리얼 뒤 첫 판 (1챕터 1번 칸 쉬움) — 처음 놓인 사람: 노랑 절반 → 하양 · 주황 절반 → 노랑 · 빨강 절반 → 하양 */
    const ok = (b) => b.kind === 'citizen' && b !== me && !b.police && !b.robot && !b.boss && !b.fixed && !b.sniper && !b.soldier;
    const sh = (L) => L.sort(() => Math.random() - 0.5);
    const Y = sh(bodies.filter((b) => ok(b) && b.guard && !b.attacker)), O = sh(bodies.filter((b) => ok(b) && b.attacker && !b.vig)), Rd = sh(bodies.filter((b) => ok(b) && b.vig));
    const job = [...Y.slice(0, Math.round(Y.length / 2)).map((b) => [b, '']), ...O.slice(0, Math.round(O.length / 2)).map((b) => [b, 'guard']), ...Rd.slice(0, Math.round(Rd.length / 2)).map((b) => [b, ''])];
    for (const [b, t] of job) { chDemote(b, t); b.demoted = false; }
    chFirstMixN = { Y: Y.length, O: O.length, R: Rd.length };
  }
  const chIsFirst = () => !!CH_BR && CH_BR.d === 'e' && CH_BR.k.split('_')[0] === '1' && chBrM().ch === 1;
  function chOrange10() {""")
rep("chWhiteY30(); chColorUp(); if (CH_TYPEB) chTbStreetUp(); }", "chWhiteY30(); chColorUp(); if (CH_TYPEB) chTbStreetUp(); if (chIsFirst()) chFirstMix(); }")
pathlib.Path('c1473_patch.py').write_text('C1473_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
