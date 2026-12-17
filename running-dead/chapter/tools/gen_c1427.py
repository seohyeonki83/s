import pathlib
s = pathlib.Path('c1426.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep('    if ((z.tbStunFx -= dt) <= 0) { z.tbStunFx = 0.3; const f = puff(z.foot.x + rand(-0.25, 0.25), 0.7 + rand(-0.2, 0.3), z.foot.z + rand(-0.25, 0.25), 0xfff07a, 0.25, 0.9, 0.18, 0, 0, 0, 1); f.s.material.map = flashTex; f.peak = true; }', '    if (z.tbCol0 === undefined) z.tbCol0 = z.mesh.material.color.getHex();   /* c1427: 감전 연출 = 적이 감전됐을 때와 같다 (몸이 하늘색으로 깜빡) — 노란 불꽃 대신 */\n    if (z.tbStun > 0) z.mesh.material.color.setHex(Math.floor(clock * 14) % 2 ? 0xc8f0ff : z.tbCol0); else { z.mesh.material.color.setHex(z.tbCol0); z.tbCol0 = undefined; }')
rep("    if (CH_RUN && !CH_TYPEB) chRoboDisp(dt);", "    if (CH_RUN && !(CH_TYPEB && chB && chB.mop)) chRoboDisp(dt);   /* c1427: 타입 B도 다시 (진압대처럼 북쪽에서 · 잔당 처리 중엔 없음) */")
rep("const site = lastIncident ? lastIncident.clone() : new THREE.Vector2(me.foot.x, me.foot.z), q = chEdgeSpot(chZoneAt(me.foot.x, me.foot.z));", "const site = CH_TYPEB ? new THREE.Vector2(me.foot.x, me.foot.z) /* c1427: 타입 B — 나에게로 */ : lastIncident ? lastIncident.clone() : new THREE.Vector2(me.foot.x, me.foot.z), q = CH_TYPEB && chB ? (([x, z]) => ({ x, z }))(chTbSquadAt()) /* c1427: 타입 B — 진압대처럼 내 단락 북쪽 끝에서 */ : chEdgeSpot(chZoneAt(me.foot.x, me.foot.z));")
rep("const c = addCitizen(q.x + (i - (n - 1) / 2) * 0.9, q.z, null, sg ? 'police' : 'soldier');", "let x = q.x + (i - (n - 1) / 2) * 0.9, z = q.z; if (CH_TYPEB && (!freeSpot(x, z, null) || spaceOf(x, z))) { x = q.x; z = q.z; }   /* c1427: 진압대처럼 */ const c = addCitizen(x, z, null, sg ? 'police' : 'soldier');")
rep("z.tbStun = CH_TB_TZ_T; z.tbStunFx = 0;", "z.tbStun = CH_TB_TZ_T; z.tbEnd = clock + CH_TB_TZ_T; z.tbStunFx = 0;")
rep("me.tbStun = CH_TB_TZ_T; me.tbStunFx = 0;", "me.tbStun = CH_TB_TZ_T; me.tbEnd = clock + CH_TB_TZ_T; me.tbStunFx = 0;")
rep("    z.tbStun -= dt; z.vel.set(0, 0); z.pick = null;", "    z.tbStun = z.tbEnd !== undefined ? z.tbEnd - clock /* c1427: 넉백 중에도 시계는 흐른다 — 5초 고정 */ : z.tbStun - dt; z.vel.set(0, 0); z.pick = null;")
import pathlib; pathlib.Path('c1427_patch.py').write_text('C1427_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
