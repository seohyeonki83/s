import pathlib
s = pathlib.Path('c1557.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
G = "const P = ['bomb', 'mutate', 'taser', 'awaken', 'cash', 'fury', 'gas', 'book', 'bag', 'rage', 'crowbar', 'vest', 'shoes'].filter((k) => !chFull(k))"
rep("if (car.gbike && CH_TYPEC && chC) chTcDrop(car.x, car.z, false) /* c1555: 건바이크 — 무기나 장비 하나 */;", "if (car.gbike && CH_TYPEC && chC) { " + G + "; if (P.length) dropPickup(P[Math.floor(Math.random() * P.length)], car.x, car.z, null); }   /* c1558: 건바이크 — 무기나 판 안 장비 하나만 */")
rep("const P = CH_ITEMS.filter((k) => !chFull(k)); s.loot", G + "; (chTcOutS = chTcOutS || []).push(S); s.loot")
rep("  function chTcOutSafes() {", "  let chTcOutS = null;   // c1558: 구역 밖 보물상자 자리 (nearSafe가 같이 본다)\n  function chTcOutSafes() {\n    chTcOutS = [];")
rep("    for (const S of (CH_TUT ? chTutSafeList() : CHAPTER ? chBNear(z.foot.x - 4 * MELEE - 4, z.foot.z - 4 * MELEE - 4, z.foot.x + 4 * MELEE + 4, z.foot.z + 4 * MELEE + 4, chQ4) : buildings)) {",
    "    for (const S of (CH_TUT ? chTutSafeList() : CHAPTER ? chBNear(z.foot.x - 4 * MELEE - 4, z.foot.z - 4 * MELEE - 4, z.foot.x + 4 * MELEE + 4, z.foot.z + 4 * MELEE + 4, chQ4).concat(CH_TYPEC && chTcOutS && !z.space ? chTcOutS : []) /* c1558: 구역 밖 보물상자 */ : buildings)) {")
rep("{ C.vt += 30;", "{ C.vt += 40 /* c1558: 40초마다 */;")
rep("chBossSpawn({ at: [x, z] }, 'gbike'); Q.pop = 0.6;", "{ chBossSpawn({ at: [x, z] }, 'gbike'); const car = cars[cars.length - 1], q = new THREE.Sprite(new THREE.SpriteMaterial({ map: SAFE_Q, transparent: true, depthTest: false, depthWrite: false })); q.renderOrder = UI - 1; q.scale.set(2.7 / car.kl, 1.35, 1); q.position.set(0, 1.6, 0); car.g.add(q); car.qm = q; } Q.pop = 0.6;   /* c1558: 수송차처럼 물음표 */")
# 건트럭 크기 — 그림 · 충돌 1.35배 (건바이크는 그대로)
rep("0.75 * (car.gbike ? 0.8 * 1.3 /* c1556: 1.3배 */ : 1) /* c1205", "0.75 * (car.gbike ? 0.8 * 1.3 /* c1556: 1.3배 */ : 1.35 /* c1558: 건트럭 더 크게 */) /* c1205", 2)
rep("B = CH_GT_BACK * (car.gbike ? 0.8 * 1.3 : 1)", "B = CH_GT_BACK * (car.gbike ? 0.8 * 1.3 : 1.35)")
rep("} else if (car.gt) car.hpK *= 3000 / 2828.157818744237;", "} else if (car.gt) { car.hpK *= 3000 / 2828.157818744237; car.kw *= 1.35; car.kl *= 1.35; }")
pathlib.Path('c1558_patch.py').write_text('C1558_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
