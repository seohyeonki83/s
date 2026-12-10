import pathlib
s = pathlib.Path('c1249.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
# 전체 난이도: c1249 의 2% ↑ → 1% ↑
rep("c.maxHp *= 1.02 /* c1249: 전체 2% ↑ */", "c.maxHp *= 1.01 /* c1250: 전체 2% ↑ → 1% ↑ */")
rep("dmg *= 1.02 /* c1249: 전체 2% ↑ */", "dmg *= 1.01 /* c1250: 전체 2% ↑ → 1% ↑ */")
rep("0.99 * 0.99 * 0.99 * 1.02 /* c1171", "0.99 * 0.99 * 0.99 * 1.01 /* c1171")
rep("c1248 · c1249 */", "c1248 · c1249 → c1250 */")
rep("* 1.02 /* c1249: 전체 2% ↑ */;", "* 1.01 /* c1250: 전체 2% ↑ → 1% ↑ */;")
# 출동 규칙 다시
a = s.index("  function chRoboDisp(dt) {"); b = s.index("  function chRoboOut(")
rep(s[a:b], """  function chRoboDisp(dt) {                   /* c1250: 10단위를 처음 넘는 순간 바로 — 20: 군사 1 · 진압 1 / 30: 군사 1 · 진압 1 / 40: 군사 1 · 진압 2 / 50: 군사 2 · 진압 2. 루프 = 군사·진압 중 랜덤 1대 — 30~39 20초 · 40 이상 12초 (넘는 순간 시계 처음부터 · 30 아래면 멈춤) */   // c1169
    const an = chMisAllyN(); if (!isZombie(me)) return;
    const d = Math.min(5, Math.floor(an / 10));
    if (d > chRbDec) { const p = chRbDec; chRbDec = d;
      for (let k = Math.max(p + 1, 2); k <= d; k++) { const N = k === 4 ? [1, 2] : k === 5 ? [2, 2] : [1, 1]; chRoboOut(N[0]); chRoboOut(N[1], true); }
      if (d >= 3) { chRbOn = true; chRbT = d >= 4 ? 12 : 20; } }
    if (an < 30 || !chRbOn) return;
    const cd = an >= 40 ? 12 : 20;
    if (chRbT > cd) chRbT = cd;
    if ((chRbT -= dt) > 0) return;
    chRbT = cd; chRoboOut(1, Math.random() < 0.5);
  }
""")
# 진압 로봇 사거리 4분의 1 더 ↓ (맞는 거리 · 다가가는 거리)
rep("* 2 / 3 /* c1249: 맞는 거리 3분의 1 ↓ */", "* 2 / 3 /* c1249: 맞는 거리 3분의 1 ↓ */ * 0.75 /* c1250: 4분의 1 더 ↓ */")
rep("* 2 / 3 /* c1249: 다가가는 거리도 3분의 1 ↓ */", "* 2 / 3 /* c1249: 다가가는 거리도 3분의 1 ↓ */ * 0.75 /* c1250 */")
rep("0.5 * 0.85 * 0.85 * 2 / 3 /* c1249 */ : 1)", "0.5 * 0.85 * 0.85 * 2 / 3 /* c1249 */ * 0.75 /* c1250 */ : 1)")
pathlib.Path('c1250_patch.py').write_text('C1250_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
