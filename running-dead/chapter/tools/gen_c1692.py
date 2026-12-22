# c1692: 맵 이름 (사용자 확정) — 마을 · 군사기지 · 군수공장 · 연구시설 · 대도시. 이름은 표 하나에서, 이야기 글도 이름에 맞춘다
s = open('c1691.mjs').read(); R = []
def rep(o, n, k=1):
    global s
    assert s.count(o) == k, (s.count(o), o[:110]); s = s.replace(o, n); R.append((o, n))
rep("  const CH_STG_INFO = {   // c539", "  const CH_TY_NM = { A: '마을', B: '군사기지', C: '군수공장', D: '연구시설', E: '대도시' };   /* c1692: 맵 이름 — 화면에 나오는 이름은 전부 이 표에서 */\n  const CH_STG_INFO = {   // c539")
rep("1: { nm: '외곽 도시', boss:", "1: { nm: CH_TY_NM.A, boss:")
rep("2: { nm: '강변 도시' /* c1691: 이름은 실제 타입 A 맵(강 · 다리 · 산으로 이어진 도시)에 맞게 */, boss:", "2: { nm: CH_TY_NM.A, boss:")
rep("3: { nm: '다리 건너 도시', boss:", "3: { nm: CH_TY_NM.A, boss:")
rep("4: { nm: '산자락 도시', boss:", "4: { nm: CH_TY_NM.A, boss:")
rep("f: '실험실을 빠져나온 감염이 조용한 외곽 도시로 번지기 시작했다.", "f: '실험실을 빠져나온 감염이 조용한 마을로 번지기 시작했다.")
rep("1: '아직 아무것도 모르는 조용한 외곽 도시.", "1: '아직 아무것도 모르는 조용한 마을.")
rep("2: '강이 여러 갈래로 도시를 갈라놓았다.", "2: '강이 여러 갈래로 마을을 갈라놓았다.")
rep("3: '다리를 건너온 감염이 다음 도시를 덮친다.", "3: '다리를 건너온 감염이 다음 마을을 덮친다.")
rep("4: '산과 숲에 둘러싸인 도시.", "4: '산과 숲에 둘러싸인 마을.")
rep("모든 병력은 북쪽의 핵에서 나온다.", "모든 병력은 북쪽 군사기지의 핵에서 나온다.")
rep("<div class=\"st\">연구소 지하에서 괴물 로봇이 깨어났다.", "<div class=\"st\">연구시설 지하에서 괴물 로봇이 깨어났다.")
rep("(col.t === 'B' ? '타입 B' : col.t === 'C' ? '타입 C' : col.t === 'E' ? '타입 E' : CH_STG_INFO[c > CH_MAP_UP.col ? 'b' : col.n].nm)", "(c > CH_MAP_UP.col ? CH_STG_INFO.b.nm : CH_TY_NM[col.t])")
rep("${tb ? '타입 B' : tc ? '타입 C' : te ? '타입 E' : CH_STG_INFO[boss ? 'b' : n].nm}", "${boss ? CH_STG_INFO.b.nm : CH_TY_NM[tb ? 'B' : tc ? 'C' : te ? 'E' : 'A']}")
# 미리 보기(테스트) 결과 창 글자도 같은 표에서
rep("'타입 E · ' + chTeDifNm()", "CH_TY_NM.E + ' · ' + chTeDifNm()")
rep("'타입 E (미리 보기) · ' + chTeDifNm()", "CH_TY_NM.E + ' (미리 보기) · ' + chTeDifNm()")
rep("(CH_TL ? '타입 D' : '타입 C') + ' · ' + CH_DIF_NM[CH_DIF] + ' 클리어", "CH_TY_NM[CH_TL ? 'D' : 'C'] + ' · ' + CH_DIF_NM[CH_DIF] + ' 클리어")
rep("(CH_TL ? '타입 D' : '타입 C') + ' (미리 보기) · '", "CH_TY_NM[CH_TL ? 'D' : 'C'] + ' (미리 보기) · '")
rep("'타입 B · ' + CH_DIF_NM[CH_DIF] + ' 첫 클리어", "CH_TY_NM.B + ' · ' + CH_DIF_NM[CH_DIF] + ' 첫 클리어")
rep("'타입 B · ' + CH_DIF_NM[CH_DIF] + ' 클리어 (이미 받음)'", "CH_TY_NM.B + ' · ' + CH_DIF_NM[CH_DIF] + ' 클리어 (이미 받음)'")
rep("'타입 B (테스트) · ' + CH_DIF_NM[CH_DIF]", "CH_TY_NM.B + ' (테스트) · ' + CH_DIF_NM[CH_DIF]")
import re
left = [m.group(0) for l in s.split('\n') for m in re.finditer(r"['>`][^'<`]{0,12}타입 [A-E][^'<`]{0,20}['<`]", re.sub(r'/\*.*?\*/', '', l.split('//')[0] if "'//" not in l else l))]
print('화면에 남은 타입 글자', left)
open('c1692_patch.py', 'w').write('C1692_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
