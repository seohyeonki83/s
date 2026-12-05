import pathlib, re
s = pathlib.Path('c1062.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor))
    i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def subs(anchor, pairs):
    L = line(anchor); N = L
    for x, y in pairs:
        assert N.count(x) == 1, (anchor[:60], x[:80], N.count(x)); N = N.replace(x, y)
    rep(L, N)
def sub(anchor, x, y): subs(anchor, [(x, y)])

# c1063: 단락 열기 — 내가 있는 단락의 랜드마크 보물상자를 70% 넘게 깨면 경찰 출동 · 진압 로봇 섞임이 빨라진다 (100%에 1.7배)
rep("  function chDispatchTick(dt) {", """  let chHeatC = 1, chHeatAt = -9;
  function chZoneHeat() {   /* c1063: 내 단락 랜드마크 보물상자 획득률 70% → 1배 · 100% → 1.7배 (0.5초마다 다시 센다) */
    if (!CH_RUN || !me) return 1; if (clock - chHeatAt < 0.5 && clock >= chHeatAt) return chHeatC; chHeatAt = clock;
    const zi = chZoneAt(me.foot.x, me.foot.z); let n = 0, d = 0;
    for (const B of buildings) { if (B.parent || !CH_LM.has(B.type) || !(B.safe || B.done)) continue; const bz = B.zone >= 0 ? B.zone : chZoneAt((B.x0 + B.x1) / 2, (B.z0 + B.z1) / 2); if (bz !== zi) continue; n++; if (B.done) d++; }
    const f = n ? d / n : 0; return (chHeatC = f < 0.7 ? 1 : 1 + 0.7 * Math.min(1, (f - 0.7) / 0.3)); }
  function chDispatchTick(dt) {""")
rep("    if (chDispT > 0) { chDispT -= dt; return; }", "    if (chDispT > 0) { chDispT -= dt * chZoneHeat() /* c1063 */; return; }")
rep("(chPolN += 0.2 /* c989:", "(chPolN += 0.2 * chZoneHeat() /* c1063: 단락 열기 */ /* c989:")

pathlib.Path('c1063_patch.py').write_text('C1063_R = ' + repr(R) + '\n')
print(len(R))
