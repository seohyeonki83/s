import pathlib
s = pathlib.Path('c1253.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
# 진압 로봇 공격 15% ↑
rep("* 0.95 /* c1166: 5% ↓ */ / (CH_EMUL * CH_E7);", "* 0.95 /* c1166: 5% ↓ */ * 1.15 /* c1254: 진압 로봇 공격 15% ↑ */ / (CH_EMUL * CH_E7);")
# 전체 난이도 1% ↑ (보스 포함)
rep("c.maxHp *= 1.02 /* c1253: 전체 2% ↑ */", "c.maxHp *= 1.01 /* c1254: 전체 1% ↑ */ * 1.02 /* c1253: 전체 2% ↑ */")
rep("dmg *= 1.02 /* c1253: 전체 2% ↑ */", "dmg *= 1.01 /* c1254: 전체 1% ↑ */ * 1.02 /* c1253: 전체 2% ↑ */")
rep("0.99 * 0.99 * 0.99 * 1.01 * 1.02 /* c1171", "0.99 * 0.99 * 0.99 * 1.01 * 1.02 * 1.01 /* c1171")
rep("c1250 · c1253 */", "c1250 · c1253 · c1254 */")
rep("* 1.02 /* c1253: 전체 2% ↑ */;", "* 1.02 /* c1253: 전체 2% ↑ */ * 1.01 /* c1254: 전체 1% ↑ */;")
# 미니맵 해골 적 = 무조건 나에게로 (보스전 중 · 뒤)
rep("    } else if (c.police && c.calls.length) {                 // 경찰 출동",
    "    } else if (CHAPTER && c.mopHunt && isZombie(me)) {   /* c1254: 미니맵 해골 적 — 배회하지 않고 나에게로 */\n      toward(c, me.foot.x, me.foot.z, copSpeed(c));\n    } else if (c.police && c.calls.length) {                 // 경찰 출동")
rep("      if (chSf.bossOut && !alive && !chSf.won && (chSf.chk -= dt) <= 0) {",
    "      if (chSf.bossOut && !chSf.won && (chSf.hk = (chSf.hk || 0) - dt) <= 0) { chSf.hk = 0.5;   /* c1254: 미니맵에 해골로 나오는 적은 무조건 나에게로 (0.5초마다 내 자리) */\n        for (const b of bodies) if (b.kind === 'citizen' && (b.cvy || ((b.tkU || b.disp) && !alive))) { b.mopHunt = true; b.recall = false; b.sleep = false; b.master = null; b.noMaster = true; }\n        if (!alive) for (const c of cars) if (c.disp && !c.wreck && c.state !== 'parked') { c.calls.length = 0; c.calls.push(new THREE.Vector2(me.foot.x, me.foot.z)); }\n      }\n      if (chSf.bossOut && !alive && !chSf.won && (chSf.chk -= dt) <= 0) {")
pathlib.Path('c1254_patch.py').write_text('C1254_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
