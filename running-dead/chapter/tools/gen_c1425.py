import pathlib
s = pathlib.Path('c1424.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("    if (!chSf.won && chB.cores.every((c) => !chTbAlive(c))) chSf.won = true;   // 핵을 다 부수면 클리어", """    if (!chSf.won && !chRunOver && chB.cores.every((c) => !chTbAlive(c))) {   /* c1425: 핵을 다 부수면 잔당 처리 (타입 A와 같은 40초) — 잔당 = 공장 · 공장에서 나온 애들. 없으면 바로 클리어 */
      const rem = bodies.filter((b) => (b.tbFac || b.tbMade) && chTbAlive(b));
      if (!rem.length) chSf.won = true;
      else {
        if (!chB.mop) { chB.mop = true; chB.mopT = CH_MOP_T; chB.mopHk = 0; }
        if ((chB.mopHk -= dt) <= 0) { chB.mopHk = 0.5; for (const b of rem) if (!b.tbFac && !b.mad) { b.mopHunt = true; b.recall = false; b.sleep = false; b.met = true; b.master = null; b.noMaster = true; b.post = null; b.guardOf = null; b.station = false; if (b.calls) b.calls.length = 0; b.heading = null; } }   /* 타입 A 잔당처럼 나에게로 */
        if ((chB.mopT -= dt) <= 0) { chB.mopT = 0; chMisHud(); chRunResult(false); }   // 잔당 처리 시간 안에 못 하면 실패
      }
    }""")
rep("    if (!chSf.won && !chRunOver) { chB.T += dt; /* c1392: 시작부터 */", "    if (!chSf.won && !chRunOver && !chB.mop /* c1425: 잔당 처리 중엔 제한 시간 대신 잔당 시계 */) { chB.T += dt; /* c1392: 시작부터 */")
rep("if (!chSf.won && !chRunOver && !chB.hold && isZombie(me) && (chB.sqT += dt) >= CH_TB_SQ_T)", "if (!chSf.won && !chRunOver && !chB.hold && !chB.mop /* c1425: 잔당 처리 중엔 진압대 없음 */ && isZombie(me) && (chB.sqT += dt) >= CH_TB_SQ_T)")
rep("const chTbLeft = () => chB ? Math.max(0, chB.lim - chB.T) : CH_TB_LIM[CH_DIF];", "const chTbLeft = () => chB ? (chB.mop ? Math.max(0, chB.mopT) /* c1425: 잔당 처리 시계 */ : Math.max(0, chB.lim - chB.T)) : CH_TB_LIM[CH_DIF];")
rep("if (CH_TYPEB && chB && !chSf.won && !chRunOver) s = (chB.sqN", "if (CH_TYPEB && chB && chB.mop && !chSf.won && !chRunOver) s = '<span class=\"bosscd\"><i>!</i>잔당 처리 ' + Math.ceil(chB.mopT) + '초<i>!</i></span>';   /* c1425 */\n    else if (CH_TYPEB && chB && !chSf.won && !chRunOver) s = (chB.sqN")
rep("if (CHAPTER && (ex * ux + ez * uz) / e >= SG_KB_CS && e <= R * 0.6) chKnock(t, c.foot.x, c.foot.z, 3);", "if (CHAPTER && (ex * ux + ez * uz) / e >= SG_KB_CS && e <= R * 0.6 * (c.tbFac ? 1.5 : 1) /* c1425: 공장 진압 무기 — 넉백 거리 1.5배 */) chKnock(t, c.foot.x, c.foot.z, c.tbFac ? 3 * 3 /* c1425: 넉백 강도 3배 */ : 3);")
rep("const CH_TB_SK_T = 15 /* c1412: 20 → 15초 */", "const CH_TB_SK_T = 10 /* c1425: 15 → 10초 */ /* c1412: 20 → 15초 */")
import pathlib; pathlib.Path('c1425_patch.py').write_text('C1425_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
