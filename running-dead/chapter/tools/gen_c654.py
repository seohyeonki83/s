import pathlib
s = pathlib.Path('c653.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c654: 스테이지 2 = 거점 맵(Type B · 북부 군사기지) · 스테이지 3 = 공단 지구(A형) · 적 강화는 2스테이지부터 +20% (1.0 · 1.2 · 1.3 · 1.4)
I2 = "    2: { nm: '공단 지구', ds: '공장과 창고가 늘어선 지구.', boss: ['불도저 2대', '벽을 부수며 돌진하는 불도저', 'dozer'] },\n"
I3 = "    3: { nm: '북부 군사기지', ds: '검문소 너머 군대가 지키는 기지.', boss: ['기지 수호 로봇', '기지 안을 지키는 거대한 사각 로봇', 'bbot'] },\n"
rep(I2 + I3, I3.replace('    3:', '    2:') + I2.replace('    2:', '    3:'))
S2 = "2: '공장과 창고 너머로 감염이 퍼지자 군은 중장비를 앞세웠다. 벽을 밀고 들어오는 강철을 무너뜨리고 이 지구를 삼켜라.',\n"
S3 = "3: '모든 병력은 북쪽 군사기지에서 나온다. 검문소를 넘어 기지 한가운데까지 밀고 들어가라. 그곳이 무너지면 군은 머리를 잃는다.',\n"
rep("    " + S2 + "    " + S3, "    " + S3.replace('3:', '2:', 1) + "    " + S2.replace('2:', '3:', 1))
rep("      " + S2 + "      " + S3, "      " + S3.replace('3:', '2:', 1) + "      " + S2.replace('2:', '3:', 1))
rep("const chBossI = (n, d) => n === 3 ? CH_STG_INFO[3].boss : CH_BOSS_D[d];", "const chBossI = (n, d) => n === 2 ? CH_STG_INFO[2].boss : CH_BOSS_D[d];   /* c654 */")
rep("const chClrText = (d, n = CH_STG) => n === 3 ?", "const chClrText = (d, n = CH_STG) => n === 2 ?")
rep("const chMisTxt = (d, i, n = CH_STG) => { if (n === 3) {", "const chMisTxt = (d, i, n = CH_STG) => { if (n === 2) {")
rep("if (n !== 3 || d === 'h') h +=", "if (n !== 2 || d === 'h') h +=")
rep("const CH_TYPEB = CH_RUN && CH_STG === 3;", "const CH_TYPEB = CH_RUN && CH_STG === 2;   /* c654: 거점 맵은 스테이지 2 */")
rep("const CH_SK = CH_RUN ? 1 + 0.1 * (CH_STG - 1) : 1;", "const CH_SK = CH_RUN ? 1 + 0.1 * (CH_STG - 1) + (CH_STG >= 2 ? 0.1 : 0) : 1;   /* c654: 2스테이지 +20% · 그 뒤 +10%씩 (1.0 · 1.2 · 1.3 · 1.4) */")
pathlib.Path('c654_patch.py').write_text('C654_R = ' + repr(R) + '\n')
print(len(R))
