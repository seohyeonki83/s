import pathlib
s = pathlib.Path('c1449.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("    else if (CH_TYPEB && win) { R.push(['★', (CH_TBG ? '무적 테스트 ' : '') + CH_DIF_NM[CH_DIF] + ' 클리어 (테스트 맵 · 클리어 보상 없음)', 0, false]);", """    else if (CH_TYPEB && win && !CH_TBG) {   /* c1450: 타입 B도 타입 A와 같은 보상 (첫 클리어 · 서브 미션) — 기록은 타입 A 스테이지와 따로 ('tb' + 난이도) */
      const key = 'tb' + CH_DIF;
      if (!CH_SV.clr[key]) { chFirstClr = true; const g = CH_CLR_G[CH_DIF]; add += g; R.push(['★', '타입 B · ' + CH_DIF_NM[CH_DIF] + ' 첫 클리어 · ✦+' + CH_TP_CLR + ' · 💎+' + CH_GEM_CLR[CH_DIF], g, true]); CH_SV.gem = (CH_SV.gem || 0) + CH_GEM_CLR[CH_DIF]; CH_SV.clr[key] = 1; } else R.push(['★', '타입 B · ' + CH_DIF_NM[CH_DIF] + ' 클리어 (이미 받음)', 0, false]);
      if (chMisLeft(0) > 0) chMis[0].done = true;
      { const nd = chMisNeed(key); if (chMis[0].done && nd) { add += CH_SUB_G * nd; R.push([`<span style="display:inline-flex">${CH_DIA(true, 18)}</span>`, '서브 미션 · ✦+' + chTpSub(CH_STG) * nd + ' · 💎+' + CH_GEM_SUB * nd, CH_SUB_G * nd, true]); CH_SV.gem = (CH_SV.gem || 0) + CH_GEM_SUB * nd; CH_SV.sub[key + '0'] = 1; CH_SV.sub[key + '1'] = 1; } else R.push([`<span style="display:inline-flex">${CH_DIA(chMis[0].done, 18)}</span>`, '서브 미션 ' + (chMis[0].done ? '달성 (이미 받음)' : '실패'), 0, false]); }
      (CH_SV.tbc = CH_SV.tbc || {})[CH_DIF] = 1; }
    else if (CH_TYPEB && win) { R.push(['★', (CH_TBG ? '무적 테스트 ' : '') + CH_DIF_NM[CH_DIF] + ' 클리어 (테스트 맵 · 클리어 보상 없음)', 0, false]);""")
import pathlib; pathlib.Path('c1450_patch.py').write_text('C1450_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
