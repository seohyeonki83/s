import pathlib
s = pathlib.Path('c1115.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, a
    R.append((a, b))
rep("(chPolN += 0.2 /* c989:", "(chPolN += 0.2 + chRiotAdd() /* c1116: 2번째 특공대 뒤 +1 (10명 중 3) · 3번째 뒤 +2 (10명 중 4) */ /* c989:")
rep("  function chDispatchTick(dt) {", "  function chRiotAdd() { try { const k = Math.min(chSf.n, chBossN() - 1); return k >= 3 ? 0.2 : k >= 2 ? 0.1 : 0; } catch (e) { return 0; } }   /* c1116: 진압 로봇 섞임 추가 (보스 차례는 안 센다) */\n  function chDispatchTick(dt) {")
rep("CH_DRONE_EVERY = 187.2,", "CH_DRONE_EVERY = 187.2 * 0.9 /* c1116: 주기 10% 줄임 (187 → 168초) */,")
pathlib.Path('c1116_patch.py').write_text('C1116_R = ' + repr(R) + '\n'); print('GEN_OK')
