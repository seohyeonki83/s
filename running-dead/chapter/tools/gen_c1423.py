import pathlib
s = pathlib.Path('c1422.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("    if (CH_RUN) chRoboDisp(dt);", "    if (CH_RUN && !CH_TYPEB) chRoboDisp(dt);   /* c1423: 타입 B — 좀비 20 · 30 · 40마리 로봇 출동 없음 (경찰 출동은 그대로) */")
rep("const CH_TB_TZ_N = 6, CH_TB_TZ_T = 2;", "const CH_TB_TZ_N = 10 /* c1423: 나 포함 최대 10마리 */, CH_TB_TZ_T = 5 /* c1423: 5초 고정 */;")
rep("chSparks(me.foot.x, me.foot.z, 8, 0.7, 0.7); }   /* c1422", "chSparks(me.foot.x, me.foot.z, 8, 0.7, 0.7); c.tzMe = 1; } else c.tzMe = 0;   /* c1423: 나도 10마리 안에 센다 */   /* c1422")
rep("for (const [, z] of L.slice(0, CH_TB_TZ_N))", "for (const [, z] of L.slice(0, CH_TB_TZ_N - c.tzMe))")
rep("chB.tzN = Math.min(L.length, CH_TB_TZ_N);", "chB.tzN = Math.min(L.length, CH_TB_TZ_N - c.tzMe) + c.tzMe;")
import pathlib; pathlib.Path('c1423_patch.py').write_text('C1423_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
