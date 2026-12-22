# c1700: 장갑차 체력 10% 더 ↓ · 대도시 두 번째 중간 보스 = 난이도 상관없이 장갑차 1 · 마을 어려움 보스 = 불도저 2대 (대보스는 임시 장갑차 그대로) · 나오는 보스와 글자 · 그림을 한 표(CH_BOSS_D)에서
import io
S = io.open('c1699.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
rep("* 0.9 /* c1699: 10% 더 ↓ */)", "* 0.9 /* c1699: 10% 더 ↓ */ * 0.9 /* c1700: 10% 더 ↓ */)")
rep("{ t: 1, g: 1 }] /* c1698: 두 번째 = 장갑차 (어려움은 건트럭도) */", "{ t: 1 }] /* c1698: 두 번째 = 장갑차 · c1700: 어려움도 건트럭 없이 */")
rep("'dozer'], h: ['장갑차', '기관총을 쏘며 밀고 오는 장갑차', 'tank'] };", "'dozer'], h: ['불도저 2대', '벽을 부수며 돌진하는 불도저', 'dozer'] /* c1700: 장갑차 → 불도저 2대 */, b: ['장갑차', '기관총을 쏘며 밀고 오는 장갑차', 'tank'] /* 대보스 (임시) */ };")
rep("CH_STG_INFO[2].boss : CH_BOSS_D[d];", "CH_STG_INFO[2].boss : CH_BOSS_D[CH_BR && +CH_BR.k.split('_')[0] > CH_MAP_UP.col ? 'b' /* c1700: 대보스 판 */ : d];")
rep("chTeBossI(CH_TE_DIF[d]) : chBossI(n, d);", "chTeBossI(CH_TE_DIF[d]) : chBossI(n, boss ? 'b' : d);")
rep("const chBossKind = () => !CH_RUN ? 'dozer' : CH_DIF === 'e' ? 'gtruck' : CH_DIF === 'n' ? 'dozer' : 'tank';", "const chBossKind = () => !CH_RUN ? 'dozer' : chBossI(CH_STG, CH_DIF)[2];   /* c1700: 화면 글자와 같은 표에서 */")
io.open('c1700_patch.py', 'w', encoding='utf-8').write('C1700_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
