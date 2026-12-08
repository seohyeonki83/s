import pathlib
s = pathlib.Path('c1181.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, a; R.append((a, b))
rep("chCull15(); chOrange10(); chStreetMix(); chStreetWhite(); chMixOut(); }", "chCull15(); chOrange10(); chStreetMix(); chStreetWhite(); chMixOut(); chWhiteY30(); }")
rep("  let chStreetWhiteN = [0, 0, 0, 0];", """  let chStreetWhiteN = [0, 0, 0, 0];
  function chWhiteY30() {                      // c1182: 맵 전체 하양의 30%를 노랑으로
    const L = bodies.filter((b) => b.kind === 'citizen' && b !== me && !b.guard && !b.attacker && !b.vig && !b.police && !b.robot && !b.boss && !b.fixed && !b.sniper && !b.soldier).sort(() => Math.random() - 0.5);
    for (const b of L.slice(0, Math.round(L.length * 0.3))) { chDemote(b, 'guard'); b.demoted = false; }
  }""")
pathlib.Path('c1182_patch.py').write_text('C1182_R = ' + repr(R) + '\n'); print('GEN_OK')
