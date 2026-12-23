# c1705: 마을 어려움 보스 = 불도저 1대 (대수는 보스 표에 · 보상은 2대일 때와 같게 한 대가 다 준다)
import io
S = io.open('c1704.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
rep("h: ['불도저 2대', '벽을 부수며 돌진하는 불도저', 'dozer'] /* c1700: 장갑차 → 불도저 2대 */", "h: ['불도저', '벽을 부수며 돌진하는 불도저', 'dozer', 1 /* c1705: 대수 (없으면 2) */]")
rep("teamWait.push({ boss: true, kind: chBossKind(), t: 0,", "teamWait.push({ boss: true, kind: chBossKind(), n: CH_RUN && chBossI(CH_STG, CH_DIF)[3] || 2, t: 0,")
rep("else { chBossSpawn(w.seg); chBossSpawn(w.seg); }", "else for (let k = 0; k < (w.n || 2); k++) chBossSpawn(w.seg);   /* c1705 */")
rep("const hf = !!c.dozer || !!c.gt", "const hf = c.dozer ? chBossI(CH_STG, CH_DIF)[3] !== 1 /* c1705: 한 대면 다 준다 */ : !!c.gt")
io.open('c1705_patch.py', 'w', encoding='utf-8').write('C1705_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
