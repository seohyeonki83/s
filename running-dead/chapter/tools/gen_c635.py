import pathlib
s = pathlib.Path('c634.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c635: 스테이지 1 쉬움 서브 미션 — ① 보물상자 10개 부수기 ② 동료 50마리 모으기 (다른 스테이지 · 난이도는 그대로)
rep("const M = CH_MIS_T[d]; return i ? `동료 ${M[1]}마리 모으기` : `${M[0][1]}분 안에 경보 '${CH_LVN[M[0][0] - 1]}' 도달`; };",
    "const M = CH_MIS_T[d], ch = chMisChest(n, d); return i ? `동료 ${chMisAlly(n, d)}마리 모으기` : ch ? `보물상자 ${ch}개 부수기` : `${M[0][1]}분 안에 경보 '${CH_LVN[M[0][0] - 1]}' 도달`; };\n  const chMisChest = (n, d) => n === 1 && d === 'e' ? 10 : 0, chMisAlly = (n, d) => n === 1 && d === 'e' ? 50 : CH_MIS_T[d][1];   /* c635: 스테이지 1 쉬움 */")
rep("const m = i ? `동료 ${CH_MIS[1]}마리 모으기 (${Math.max(0, zombies.length - 1)}/${CH_MIS[1]})` : `${CH_MIS[0][1]}분 안에 ${LEVEL_NAME[CH_MIS[0][0] - 1]} 도달`;",
    "const ch = chMisChest(CH_STG, CH_DIF), al = chMisAlly(CH_STG, CH_DIF), m = i ? `동료 ${al}마리 모으기 (${Math.max(0, zombies.length - 1)}/${al})` : ch ? `보물상자 ${ch}개 부수기 (${Math.min(ch, chChestN)}/${ch})` : `${CH_MIS[0][1]}분 안에 ${LEVEL_NAME[CH_MIS[0][0] - 1]} 도달`;   /* c635 */")
rep("    else if (!chMis[0].done && chAL >= CH_MIS[0][0] && chRunT <= CH_MIS[0][1] * 60) chMis[0].done = true;\n    if (!CH_TYPEB && !chMis[1].done && zombies.length - 1 >= CH_MIS[1]) chMis[1].done = true;",
    "    else if (!chMis[0].done && (chMisChest(CH_STG, CH_DIF) ? chChestN >= chMisChest(CH_STG, CH_DIF) : chAL >= CH_MIS[0][0] && chRunT <= CH_MIS[0][1] * 60)) chMis[0].done = true;   /* c635 */\n    if (!CH_TYPEB && !chMis[1].done && zombies.length - 1 >= chMisAlly(CH_STG, CH_DIF)) chMis[1].done = true;")
rep("    if (CHAPTER && b.B) b.B.done = true;", "    if (CHAPTER && b.B) b.B.done = true;\n    chChestN++;   // c635: 이번 판에 부순 보물상자 (꽝 포함)")
rep("  let chFirstChest = false;", "  let chFirstChest = false, chChestN = 0;")
pathlib.Path('c635_patch.py').write_text('C635_R = ' + repr(R) + '\n')
print(len(R))
