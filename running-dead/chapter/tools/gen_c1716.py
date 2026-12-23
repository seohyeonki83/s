# c1716: 오작동 — 몸 그림이 사라지던 버그 · 어둠 속 드론 표시 · 보스급(건잭 · 박격포 로봇 …) 제외 · 유지가 있으면 드론도 나를 따라온다 · 끝나면 원래 종류로
import io
S = io.open('c1715.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
# 1) 걸리는 대상 — 보스급 체력바(빨강 한 줄)를 단 것은 전부 제외
rep("|| c.tcGd /* c1544: 기관포 장갑 */ || !(c.drone || c.robot)) return false;", "|| c.tcGd /* c1544: 기관포 장갑 */ || c.oneBar || c.core || c.tcJack || c.tcHow || c.tbFac || c.tcAn /* c1716: 보스 · 보스급 (건잭 · 박격포 로봇) · 핵 · 공장 · 붙박이 */ || !(c.drone || c.robot)) return false;")
# 2) 몸 그림(총 무리 안에 있다)을 지키고 원래 종류를 적어 둔다
rep("const col = c.mesh.material.color.getHex(), mh = c.maxHp, fixed = c.fixed;\n    makeZombie(c);", "const col = c.mesh.material.color.getHex(), mh = c.maxHp, fixed = c.fixed, gun = c.aimGun, bc = c.baseCol, was = c.sg ? 'sg' : c.tcU === 'trbot' ? 'trbot' : 'robot';\n    c.aimGun = null; /* c1716: 로봇 몸은 총 무리 안에 그려져 있어 같이 지워졌다 */ makeZombie(c); c.aimGun = gun; c.baseCol = bc; c.madWas = was; c.shotAt = null;")
rep("sniperFx(z, best); landHit(z, best, CH_DMG_SO", "z.shotAt = best; sniperFx(z, best); landHit(z, best, CH_DMG_SO")
rep("} else z.madAtk = 0.2;   // 공격 속도 2배", "} else { z.madAtk = 0.2; z.shotAt = null; }   // 공격 속도 2배")
# 3) 끝나면 원래 종류로
rep("chNoMix = true; const t = addCitizen(x, zz, square(x, zz), 'soldier'); chNoMix = false; t.space = sp;", "chNoMix = true; const t = z.madWas === 'trbot' ? chTcTrBot(x, zz) : addCitizen(x, zz, square(x, zz), z.madWas === 'sg' ? 'police' : 'soldier'); chNoMix = false; t.space = sp;   /* c1716: 진압 로봇 · 훈련 로봇은 원래 모습으로 */")
rep("    else chMakeRobot(t);\n    t.met = true; t.disc = true; t.hp = t.maxHp * k;", "    else if (z.madWas === 'sg') chMakeSg(t); else if (z.madWas !== 'trbot') chMakeRobot(t);\n    t.met = true; t.disc = true; t.hp = t.maxHp * k;")
# 4) 드론 — 유지 시간 · 따라오기 · 끝나면 터짐 · 표시는 몸이 보일 때만
rep("madLeft: CH_MAD_T /* 드론은 그대로 */,", "madLeft: FT, madFol: !!fl /* c1716: 드론도 오작동 유지 */,")
rep("if ((d.madLeft -= dt) <= 0) { scene.remove(d.madS);", "if ((d.madLeft -= dt) <= 0 && d.madFol) { d.madEnd = true; chDroneDie(d); scene.remove(d.madS); chMadDr.splice(i, 1); continue; }   /* c1716: 따라오던 드론도 스스로 터진다 */\n      if (d.madLeft <= 0) { scene.remove(d.madS);")
rep("if (CHAPTER && isZombie(me)) gainXp();   // c422", "if (CHAPTER && isZombie(me) && !d.madEnd) gainXp();   // c422")
rep("        if ((d.madT -= dt) <= 0) { d.madT = rand(0.4, 1.0); d.madA = Math.random() * 6.283; }\n", """        const fd = Math.hypot(me.foot.x - d.x, me.foot.z - d.z), fol = d.madFol && fd > 3.2;   // c1716: 나를 따라온다 (건물은 돌아서)
        if (fol) { const f = chDroneWay(d, me.foot.x, me.foot.z) || [me.foot.x - d.x, me.foot.z - d.z]; d.madA = Math.atan2(f[1], f[0]); d.madT = 0; }
        else if ((d.madT -= dt) <= 0) { d.madT = rand(0.4, 1.0); d.madA = Math.random() * 6.283; }
""")
rep("d.s.position.z); d.madS.material.rotation += dt * 7;", "d.s.position.z); d.madS.material.rotation += dt * 7; d.madS.visible = d.s.visible;   /* c1716: 몸이 안 보이면 표시도 안 보인다 */")
rep("z.foot.z); z.madS.material.rotation += dt * 7;", "z.foot.z); z.madS.material.rotation += dt * 7; z.madS.visible = z.mesh.visible;   /* c1716 */")
io.open('c1716_patch.py', 'w', encoding='utf-8').write('C1716_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
