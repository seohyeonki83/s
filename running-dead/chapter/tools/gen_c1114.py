import pathlib
s = pathlib.Path('c1113.mjs').read_text()
A = "    const pCar = chCarK / (1 + chCarK), zi = chZoneAt(me.foot.x, me.foot.z);"
assert s.count(A) == 1
R = [(A, "    { const sfN = Math.min(chSf.n, chBossN() - 1); n += sfN >= 3 ? 2 : sfN >= 2 ? 1 : 0; }   /* c1114: 2번째 특공대가 나온 뒤 출동마다 경찰 +1 · 3번째 뒤 +2 (보스 차례는 안 센다) */\n" + A)]
# n은 const — let으로
B = [l for l in s.split('\n') if l.startswith("    const [lo, hi] = CH_DISP_N[Math.min(CH_DISP_N.length, stars) - 1], n0 =")]
assert len(B) == 1 and ", n = Math.floor(n0)" in B[0]
R.append((B[0], B[0].replace("    const [lo, hi] = CH_DISP_N", "    let [lo, hi] = CH_DISP_N", 1)))
pathlib.Path('c1114_patch.py').write_text('C1114_R = ' + repr(R) + '\n'); print('GEN_OK')
