import pathlib
s = pathlib.Path('c1586.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("const S = { x0: x - 2, x1: x + 2, z0: z - 2, z1: z + 2, out: true }; addSafe(S);",
    "const S = { x0: x - 2, x1: x + 2, z0: z - 2, z1: z + 2, out: true }; addSafe(S); if (CH_TD) (chTcBoxTr = chTcBoxTr || []).push([x - sx * 1.6, z]);   /* c1587: 타입 D — 상자 옆에 훈련병 하나 */")
rep("  function chTcOutSafes() {", "  let chTcBoxTr = null;\n  function chTcOutSafes() {")
rep("if (C.mid && C.T >= 60)", "if (chTcBoxTr) { for (const [x, z] of chTcBoxTr) { const c = chTcTrainee(x, z); c.met = false; c.sleep = true; }   /* 상자를 지킨다 — 가까이 가면 깬다 */ chTcBoxTr = null; }   /* c1587 */\n    if (C.mid && C.T >= 60)")
rep("if (CHAPTER && a && (a.tcU === 'tr' || a.tcU === 'trbot')) dmg *= 0.8;", "if (CHAPTER && a && (a.tcU === 'tr' || a.tcU === 'trbot')) dmg *= 0.8 * 0.85 /* c1587: 15% 더 */;")
rep("Math.random() < 0.5 ? ['tr', 'tr', 'trbot'] : ['soldier'] /* c1584", "Math.random() < 0.7 ? ['tr', 'tr', 'trbot'] : ['soldier'] /* c1587: 70 / 30% */ /* c1584")
pathlib.Path('c1587_patch.py').write_text('C1587_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
