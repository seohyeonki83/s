import pathlib, re
s = pathlib.Path('c883.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):                              # 그 글이 든 줄 전체 (한 줄뿐이어야 한다)
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor))
    i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def subs(anchor, pairs):
    L = line(anchor); N = L
    for x, y in pairs:
        assert N.count(x) == 1, (anchor[:60], x[:80], N.count(x)); N = N.replace(x, y)
    rep(L, N)
def sub(anchor, x, y): subs(anchor, [(x, y)])
def cut(a, z):
    assert s.count(a) == 1 and s.count(z) == 1, (a[:60], s.count(a), z[:60], s.count(z))
    i = s.index(a); j = s.index(z); assert i < j; return s[i:j]


# ══ c884: 길거리(건물 밖) 주황 5% · 빨강 5% → 하양 (판 시작 때, 무작위로 골고루) ══
rep("chStreetMix(); chMixOut(); }", "chStreetMix(); chStreetWhite(); chMixOut(); }")
rep("  let chStreetMixN = [0, 0];", r'''  let chStreetMixN = [0, 0];
  function chStreetWhite() {                    /* c884: 바깥 주황 · 빨강 각 5%를 하양으로 */
    const out = bodies.filter((b) => b.kind === 'citizen' && b.attacker && !b.police && !b.boss && !b.robot && !b.fixed && b !== me && !b.space && !spaceOf(b.foot.x, b.foot.z));
    const n = { o: 0, r: 0 };
    for (const red of [false, true]) {
      const L = out.filter((b) => !!b.vig === red).sort(() => Math.random() - 0.5), k = Math.round(L.length * 0.05);
      for (const b of L.slice(0, k)) chDemote(b, '');
      n[red ? 'r' : 'o'] = k;
    }
    chStreetWhiteN = [out.filter((b) => !b.vig).length, n.o, out.filter((b) => b.vig).length, n.r];
  }
  let chStreetWhiteN = [0, 0, 0, 0];''')
pathlib.Path('c884_patch.py').write_text('C884_R = ' + repr(R) + '\n')
print(len(R))
