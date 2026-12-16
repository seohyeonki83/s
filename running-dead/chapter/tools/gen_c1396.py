import pathlib
s = pathlib.Path('c1395.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
# 1: 타입 B — 경보 단계 경찰 출동 없음
rep("    if (!stars || !isZombie(me)) return;      // ② 경보 출동", "    if (CH_TYPEB) return;   /* c1396: 타입 B — 경보 단계 경찰 출동 없음 (진압대가 나온다) */\n    if (!stars || !isZombie(me)) return;      // ② 경보 출동")
# 2 · 3 · 5: 진압대 90점 · 주황 · 빨강 없음 · 25초
rep("const T = CH_LIM_HUM.concat(CH_LIM_MAC.filter((k) => k !== 'drone')), G = chLimMakeG(T, null, CH_TB_SQ_P)", "const T = CH_LIM_HUM.filter((k) => k !== 'orange' && k !== 'red' /* c1396 */).concat(CH_LIM_MAC.filter((k) => k !== 'drone')), G = chLimMakeG(T, null, CH_TB_SQ_P)")
# 4: 길거리 빨강 · 주황 3분의 1 줄임
rep("    chTbStreetN = { W, Y };\n", """    chTbStreetN = { W, Y };
    { const okO = (b) => b.kind === 'citizen' && b !== me && !b.space && !b.home && !b.police && !b.robot && !b.boss && !b.fixed && !b.sniper && !b.soldier && b.attacker;   /* c1396: 길거리 빨강 · 주황 3분의 1 빼기 */
      const sh = (L) => L.sort(() => Math.random() - 0.5), R = sh(bodies.filter((b) => okO(b) && b.vig)), O = sh(bodies.filter((b) => okO(b) && !b.vig));
      const gone = new Set([...R.slice(0, Math.round(R.length / 3)), ...O.slice(0, Math.round(O.length / 3))]);
      for (const s of gone) { for (const o of [s.mesh, s.hpBar, s.icon, s.gauge, s.mark, s.tracer, s.tracer2]) if (o && o.parent) o.parent.remove(o); s.kind = 'gone';
        if (chPop) for (const G of [...chPop.gangs, ...chPop.wg]) { const j = G.members ? G.members.indexOf(s) : -1; if (j >= 0) { G.members.splice(j, 1); if (G.types && G.types.length > G.members.length) G.types.splice(Math.min(j, G.types.length - 1), 1); } } }
      if (chPop) { chPop.gangs = chPop.gangs.filter((G) => !G.members || G.members.length); chPop.wg = chPop.wg.filter((G) => !G.members || G.members.length); }
      let w = 0; for (const b of bodies) if (!gone.has(b)) bodies[w++] = b; bodies.length = w; chTbStreetN.R = R.length; chTbStreetN.O = O.length; chTbStreetN.cut = gone.size; }
""")
# 6: 진압대 출동 경고 · 첫 팀 5초 · 다음 출동까지 초
rep("hold: false, sqT: 0, sqN: 0, def, mk,", "hold: false, sqT: CH_TB_SQ_T - CH_TB_SQ_0 /* c1396: 첫 진압대 5초 뒤 */, sqN: 0, def, mk,")
rep("const CH_TB_SQ_T = 20, CH_TB_SQ_P = 60;", "const CH_TB_SQ_T = 25, CH_TB_SQ_P = 90, CH_TB_SQ_0 = 5;   /* c1396: 25초 루프 · 90점 · 첫 팀은 시작 5초 뒤 */")
rep("chB.sqN++; chB.sqLast = {", "chB.sqN++; teamsSpawned++; chBanner.push('tb');   /* c1396: '진압대 출동' 경고 (특공대와 같은 연출) */ chB.sqLast = {")
rep("const boss = CHAPTER && chBanner.shift() === 'boss';", "const bk = CHAPTER ? chBanner.shift() : null, boss = bk === 'boss', tbq = bk === 'tb';   /* c1396 */")
rep("<b>${boss ? '보스 출동' : '특공대 출동'}</b><i>${boss ?", "<b>${boss ? '보스 출동' : tbq ? '진압대 출동' : '특공대 출동'}</b><i>${tbq ? '진압대가 이쪽으로 온다' : boss ?")
rep("    if (CH_RUN) { chSf.cdS = s; if (chSf.shown !== '') {", "    if (CH_TYPEB && chB && !chSf.won && !chRunOver) s = (chB.sqN ? '다음 진압대 출동까지 ' : '진압대 출동까지 ') + Math.max(0, Math.ceil(CH_TB_SQ_T - chB.sqT)) + '초';   /* c1396 */\n    if (CH_RUN) { chSf.cdS = s; if (chSf.shown !== '') {")
import pathlib; pathlib.Path('c1396_patch.py').write_text('C1396_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
