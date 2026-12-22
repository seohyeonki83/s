# c1691: 타입 B 서브 미션 = 제한 시간의 95% · 타입 A 이름과 이야기를 실제 맵 · 보스에 맞게 · 스테이지 번호가 챕터를 넘어 이어진다
import re
s = open('c1690.mjs').read(); R = []
def rep(o, n):
    global s
    assert s.count(o) == 1, (s.count(o), o[:110]); s = s.replace(o, n); R.append((o, n))
# 타입 B 서브 미션 — 제한 시간에서 바로 계산 (전: 300 · 450초라 제한 시간 250 · 410초보다 길어서 실패가 없었다)
rep("CH_TB_SUBT = { e: 300, n: 350, h: 450 } /* c1637 */", "CH_TB_SUBT = Object.fromEntries(Object.entries(CH_TB_LIM).map(([q, v]) => [q, Math.round(v * 0.95 / 10) * 10])) /* c1691: 제한 시간의 95% (10초 단위 반올림 — 보통 240 · 어려움 390) */")
# 타입 A 이름 — 맵은 모두 강과 다리로 이어진 도시 하나 (전: 군사기지 · 공단 지구 · 국경 요새)
rep("1: { nm: '외곽 도시', ds: '감염이 처음 번진 조용한 도시.', boss:", "1: { nm: '외곽 도시', boss:")
rep("2: { nm: '북부 군사기지', ds: '검문소 너머 군대가 지키는 기지.', boss:", "2: { nm: '강변 도시' /* c1691: 이름은 실제 타입 A 맵(강 · 다리 · 산으로 이어진 도시)에 맞게 */, boss:")
rep("3: { nm: '공단 지구', ds: '공장과 창고가 늘어선 지구.', boss:", "3: { nm: '다리 건너 도시', boss:")
rep("4: { nm: '국경 요새', ds: '군대가 지키는 마지막 도시.', boss: ['장갑차', '기관총을 쏘며 밀고 오는 장갑차', 'tank'] },", "4: { nm: '산자락 도시', boss: ['장갑차', '기관총을 쏘며 밀고 오는 장갑차', 'tank'] },\n    b: { nm: '국경 요새' },   /* c1691: 대보스 칸 (임시) */")
# 이야기 — 앞 두 문장은 맵, 마지막 문장은 그 난이도에 실제로 오는 보스 (보스 표에서 가져온다)
rep("    1: '실험실을 빠져나온 감염은 조용한 도시로 번지기 시작했다. 도시를 지키려 특공대가 몰려온다. 그들마저 우리 무리로 만들어라.',\n    2: '모든 병력은 북쪽 군사기지에서 나온다. 기지로 가는 길목의 도시를 삼키고, 막아서는 군대를 무너뜨려라.',\n    3: '공장과 창고 너머로 감염이 퍼지자 군은 중장비를 앞세웠다. 벽을 밀고 들어오는 강철을 무너뜨리고 이 지구를 삼켜라.',\n    4: '마지막 방어선, 국경 요새. 장갑차가 길을 막고 서 있다. 이곳만 넘으면 더는 우리를 막을 것이 없다.' };",
    "    f: '실험실을 빠져나온 감염이 조용한 외곽 도시로 번지기 시작했다. 거리의 사람부터 물어 무리를 불려라.',   /* c1691: 맨 처음 스테이지에서만 */\n    1: '아직 아무것도 모르는 조용한 외곽 도시. 거리의 사람부터 물어 무리를 불려라.',\n    2: '강이 여러 갈래로 도시를 갈라놓았다. 다리를 건널 때마다 새로운 먹잇감이 기다린다.',\n    3: '다리를 건너온 감염이 다음 도시를 덮친다. 건물마다 숨어 있는 사람을 끌어내 무리를 불려라.',\n    4: '산과 숲에 둘러싸인 도시. 달아날 길이 없는 사람들을 남김없이 물어뜯어라.',\n    b: '마지막 방어선, 국경 요새. 장갑차가 길을 막고 서 있다. 이곳만 넘으면 더는 우리를 막을 것이 없다.' /* 대보스 (임시) */ };\n  const chStoryOf = (k) => { if (!CH_STORY[k] || k === 't') return CH_STORY[k] || ''; const c = CH_BR ? +CH_BR.k.split('_')[0] : 0; if (c > CH_MAP_UP.col) return CH_STORY.b;\n    return CH_STORY[c && chStgNo(c) === 1 ? 'f' : k] + ' 특공대가 먼저 몰려오고, 끝에는 ' + chJosa(chBossI(k, CH_DIF)[0], '이', '가') + ' 온다.'; };   /* c1691: 타입 A 이야기 */")
rep("CH_STORY[k] && !CH_LIM ? '<div class=\"st\">' + CH_STORY[k] + '</div>' : '')", "chStoryOf(k) && !CH_LIM ? '<div class=\"st\">' + chStoryOf(k) + '</div>' : '')")
# 안 쓰는 이야기 복사본 지우기
i = s.index("  function chStory() {                          // c540: 맵마다 이야기 한 단락"); j = s.index("  function showGoal() {", i); o = s[i:j]
assert o.count('function') == 1 and s.count('chStory(') == 1, s.count('chStory('); rep(o, '')
# 스테이지 번호 — 챕터가 넘어가도 이어진다 (글자는 chStgLb 하나로)
rep("const chStgNm = () => { const c = CH_BR ? +CH_BR.k.split('_')[0] : CH_STG; return c > 8 ? '대보스' : '스테이지 ' + c; };   /* c1689 */",
    "const chStgNo = (c) => (chBrM().ch - 1) * CH_MAP_UP.col + c, chStgLb = (c) => c > CH_MAP_UP.col ? '대보스' : '스테이지 ' + chStgNo(c);   /* c1691: 챕터가 넘어가도 번호가 이어진다 (챕터 2 첫 칸 = 스테이지 9) */\n  const chStgNm = () => CH_BR ? chStgLb(+CH_BR.k.split('_')[0]) : '스테이지 ' + CH_STG;   /* c1689 */")
rep("return (c === 9 ? '대보스' : '스테이지 ' + c) + ' · ' + (col.t === 'B' ? '타입 B' : col.t === 'C' ? '타입 C' : col.t === 'E' ? '타입 E' : CH_STG_INFO[col.n].nm)", "return chStgLb(c) + ' · ' + (col.t === 'B' ? '타입 B' : col.t === 'C' ? '타입 C' : col.t === 'E' ? '타입 E' : CH_STG_INFO[c > CH_MAP_UP.col ? 'b' : col.n].nm)")
rep("<div class=\"t\">소탕할까요?</div><div class=\"s\">스테이지 ${brS ? brS.split('_')[0] : selN} · ", "<div class=\"t\">소탕할까요?</div><div class=\"s\">${brS ? chStgLb(+brS.split('_')[0]) : '스테이지 ' + selN} · ")
rep("<div class=\"t\">소탕 완료!</div><div class=\"s\">스테이지 ${brS ? brS.split('_')[0] : selN} · ", "<div class=\"t\">소탕 완료!</div><div class=\"s\">${brS ? chStgLb(+brS.split('_')[0]) : '스테이지 ' + selN} · ")
rep("<div class=\"hd one br\"><div class=\"l\">${boss ? '대보스' : '스테이지 ' + c} · ", "<div class=\"hd one br\"><div class=\"l\">${chStgLb(c)} · ")
rep("<div class=\"r\">${tb ? '타입 B' : tc ? '타입 C' : te ? '타입 E' : CH_STG_INFO[n].nm}</div></div>`;", "<div class=\"r\">${tb ? '타입 B' : tc ? '타입 C' : te ? '타입 E' : CH_STG_INFO[boss ? 'b' : n].nm}</div></div>`;")
open('c1691_patch.py', 'w').write('C1691_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
