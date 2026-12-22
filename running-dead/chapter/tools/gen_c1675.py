# c1675: 타입 E — 최종 보스 = 탱크 1 · 박격포 1 · 건잭 1 · 이름 '불도저 군단' / '탱크 군단' · 보스전 50초 뒤부터 15초마다 저격수 2
s = open('c1674.mjs').read(); R = []
def rep(o, n, c=1):
    global s
    assert s.count(o) == c, (s.count(o), o[:110]); s = s.replace(o, n); R.append((o, n))
rep("boss: { b: 1 /* c1672: 탱크 */, h: 2, j: 2 }", "boss: { b: 1 /* c1672: 탱크 */, h: 1, j: 1 } /* c1675 */, midNm: '불도저 군단', bossNm: '탱크 군단', sn: [50, 15, 2] /* 보스 출동 뒤 몇 초부터 · 몇 초마다 · 저격수 몇 명 (걸어서) */")
rep("const CH_TE_BOSS = [chTeTxt(CH_TEC.boss), chTeTxt(CH_TEC.boss), 'tank'];", "const CH_TE_BOSS = [CH_TEC.bossNm, chTeTxt(CH_TEC.boss), 'btank'];")
rep("(chSf.n === 0 ? '불도저 도착까지 ' : '다음 불도저 출동까지 ')", "(chSf.n === 0 ? CH_TEC.midNm + ' 도착까지 ' : '다음 ' + CH_TEC.midNm + ' 출동까지 ')")
rep("<div class=\"tx\"><b>${tcq ? tcq[0] : boss ? '보스 출동' : tez ? '불도저 출동'", "<div class=\"tx\"><b${tez ? ' style=\"font-size:46px;letter-spacing:0;white-space:nowrap\"' : ''}>${tcq ? tcq[0] : boss ? '보스 출동' : tez ? CH_TEC.midNm + ' 출동'")
rep("불도저가 길을 밀고 들어오고, 끝에는 거대한 탱크가 온다.", "불도저 군단이 길을 밀고 들어오고, 끝에는 탱크 군단이 온다.")
rep("      const alive = chBossAlive();\n      if (chSf.bossOut && alive && (chSf.waveT", "      const alive = chBossAlive();\n      if (CH_TYPEE && chSf.bossOut && alive && chSf.T - chSfAt(chBossN()) >= CH_TEC.sn[0] + chSf.snN * CH_TEC.sn[1]) { chSf.snN++; teamWait.push({ comp: Array(CH_TEC.sn[2]).fill(S_), t: 0, first: false, seg: teamSeg() }); }   /* c1675: 타입 E 보스전 — 저격수 (특공대와 같은 방식) */\n      if (chSf.bossOut && alive && (chSf.waveT")
rep("waveT: 0, won: false, chk: 0, hide: false", "waveT: 0, snN: 0 /* c1675 */, won: false, chk: 0, hide: false")
IMG = open('/tmp/claude-0/s/491086509637/scratchpad/tank/bt64.txt').read()
rep("CH_BOSS_IMG.gtruck = ", "CH_BOSS_IMG.btank = \"data:image/jpeg;base64," + IMG + "\";   /* c1675: 타입 E 탱크 */\n  CH_BOSS_IMG.gtruck = ")
open('c1675_patch.py', 'w').write('C1675_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
