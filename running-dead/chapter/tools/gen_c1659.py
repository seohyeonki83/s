import pathlib
s = pathlib.Path('c1658.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:110])
    R.append((old, new) if n == 1 else (old, new, n))
# ── c1659: 타입 E 출동 — 늘 2배 → 1배 · 2배 · 1배 · 2배 번갈아 (경보 경찰 · 진압 로봇 · 사수 경찰차 저마다 센다) ──
rep("disp: 2, dozN: 2,", "disp: [1, 2] /* c1659: 출동마다 이 순서로 되풀이 */, dozN: 2,")
rep("  function chRoboOut(n, sg = false) { if (CH_TYPEE && sg && !chTeRe) { chTeRe = true; for (let k = 1; k < CH_TEC.disp; k++)", "  const chTeDn = {};\n  function chTeDispN(kind) { const i = chTeDn[kind] || 0; chTeDn[kind] = i + 1; return CH_TEC.disp[i % CH_TEC.disp.length]; }   /* c1659: 이번 출동은 몇 팀 — 종류(cop · sg · car)마다 따로 센다 */\n  function chRoboOut(n, sg = false) { if (CH_TYPEE && sg && n > 0 && !chTeRe) { chTeRe = true; for (let k = chTeDispN('sg'); k > 1; k--)")
rep("if (CH_TYPEE && !more) for (let k = 1; k < CH_TEC.disp; k++) chGuardCar(B, true);", "if (CH_TYPEE && !more) for (let k = chTeDispN('car'); k > 1; k--) chGuardCar(B, true);")
rep("for (let te = CH_TYPEE ? CH_TEC.disp : 1 ", "for (let te = CH_TYPEE ? chTeDispN('cop') : 1 ")
rep("function chDispReset() { chRbHM", "function chDispReset() { for (const k in chTeDn) delete chTeDn[k]; /* c1659 */ chRbHM")
pathlib.Path('c1659_patch.py').write_text('C1659_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
