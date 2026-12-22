# c1690: 전체 검수에서 나온 버그 — 특성 비용 · 산성 폭발이 보스 차량에 두 번 · 노숙자 피해 · 각성 중 혈액팩 · 괴력/성장 기금/강화제 글자
s = open('c1689.mjs').read(); R = []
def rep(o, n):
    global s
    assert s.count(o) == 1, (s.count(o), o[:110]); s = s.replace(o, n); R.append((o, n))
# 특성 — 버튼에 적힌 비용 그대로 빠진다 (전: 버튼은 c1508 비용, 실제로 빠지는 건 옛 비용)
rep("const chTpSpent = () => CH_TR_ON.reduce((n, k) => { const lv = chTrG(k); return n + 6 * lv + lv * (lv - 1) / 2; }, 0);   /* c1452: 특성에 쓴 포인트 (초기화하면 이만큼 돌려받는다) */",
    "const chTrSum = (lv) => { let t = 0; for (let i = 0; i < lv; i++) t += chTrCost(i); return t; };   /* c1690: 0 → lv칸까지 든 포인트 — 비용 식은 chTrCost 하나 */\n  const chTpSpent = () => CH_TR_ON.reduce((n, k) => n + chTrSum(chTrG(k)), 0);   /* c1690 · c1452: 특성에 쓴 포인트 (초기화하면 이만큼 돌려받는다) */")
rep("const chTpLeft = () => Math.max(0, chTpAll() - CH_TR_ON.reduce((n, k) => { const lv = chTrG(k); return n + 6 * lv + lv * (lv - 1) / 2; }   /* c1041 */, 0));",
    "const chTpLeft = () => Math.max(0, chTpAll() - chTpSpent());   /* c1690 */")
# 옛 저장 정리 — 보상 표(chClrRw · chSubRw1)가 만들어진 뒤에
rep("  const chStgNm = () => { const c = CH_BR ? +CH_BR.k.split('_')[0] : CH_STG;", "  if (!CH_SV.t1690) { const d = chTpSpent() - chTpAll(); if (d > 0) CH_SV.tpB = (CH_SV.tpB || 0) + d; CH_SV.t1690 = 1; chSave(); }   /* c1690: 옛 비용으로 올려 둔 특성은 그대로 두고, 모자란 만큼은 한 번만 메워 준다 (새로 얻는 포인트가 빚으로 사라지지 않게) */\n  const chStgNm = () => { const c = CH_BR ? +CH_BR.k.split('_')[0] : CH_STG;")
# 산성 폭발 — 보스 차량은 몸에 묻는 산성 한 번만 (전: 사물로도 한 번 더 묻어 도트 두 배)
rep("for (const L of [objs, chDecoObjs]) for (const o of L) { if (o.dead || o.off || o.type === 'table') continue; const ox = o.car ? o.car.x : o.foot ? o.foot.x : 0, oz",
    "for (const L of [objs, chDecoObjs]) for (const o of L) { if (o.dead || o.off || o.type === 'table' || (o.car && chTanks.includes(o.car)) /* c1690: 보스 차량은 chAcidOn에서 한 번만 */) continue; const ox = o.car ? o.car.x : o.foot ? o.foot.x : 0, oz")
rep("if (car) { const o = e.obj; if (o && o.hp > d) { o.hp -= d; chDotPop(e.x + 0.9, e.z, CH_ACID_DOT + chAcidB(), 2.2); } continue; }",
    "if (car) { const o = e.obj; if (o && !o.dead && o.hp > 0) { o.hp -= d; chDotPop(e.x + 0.9, e.z, CH_ACID_DOT + chAcidB(), 2.2); if (o.hp <= 0) breakObj(o); /* c1690: 마무리도 여기서 (전: 사물 쪽 도트가 했다) */ } continue; }")
# 노숙자 — 초당 1 (전: 화면은 1, 실제는 2)
rep("const d = 1 * HPK * CH_UPK.atk, R = chReach(me), mx = me.foot.x, mz = me.foot.z;", "const d = CH_UPK.atk /* c1690: 초당 1 (화면 숫자 그대로 · 공격력 성장만 곱한다) */, R = chReach(me), mx = me.foot.x, mz = me.foot.z;")
# 혈액팩 — 각성 중(촉매제 배수)에 먹어도 풀리고 나면 그대로 +25%
rep("me.hp = Math.min(me.maxHp, me.hp + d * 3); } else { me.maxHp += d; me.hp = Math.min(me.maxHp, me.hp + d); }", "me.hp = Math.min(me.maxHp, me.hp + d * 3); } else { const q = d * (me.catK || 1) /* c1690: 각성 중이면 촉매제 배수만큼 더해야 풀릴 때 d가 남는다 */; me.maxHp += q; me.hp = Math.min(me.maxHp, me.hp + q); }")
# 괴력 글자 = 실제 값 (10단계 +4)
rep("v: (S) => `미는 힘 ${S} · 버티는 힘 ${S}` }", "v: (S) => { const q = +(4 * S / 10).toFixed(1); return S ? `미는 힘 +${q} · 버티는 힘 +${q}` : '없음'; } }   /* c1690: 실제 값 (10단계 +4 — chStrB · chKbN) */")
# 성장 기금 — 지금 지도의 기록까지 센다 (지급 계산과 같은 목록)
rep("chFundN = () => { let got = 0, all = 0; for (let st = 1; st <= 4; st++) for (const q of CH_DIFS) { all++; if (CH_SV.clr[st + q]) got++; } return { got, all }; };", "chFundN = () => Object.keys(CH_SV.clr).filter((k) => CH_SV.clr[k] && chClrRw(k).fund > 0).length;   /* c1690: 지급 계산과 같은 목록 */")
rep("${S.fund ? ` · 받은 ${n.got}/${n.all}` : ` · 지금까지 깬 ${n.got}개 바로 지급`}", "${S.fund ? ` · 지금까지 ${n}번 받음` : ` · 지금까지 깬 ${n}개 바로 지급`}")
# 강화제 개수 — 네 자리부터 글자를 줄여 칸 안에
rep("${chEnhImg(k, 22)}<b>${have(k)}</b></span>`).join('')}<button class=\"ehq\" data-ehq=\"h\">", "${chEnhImg(k, 22)}<b${have(k) > 999 ? ' style=\"font-size:10px;letter-spacing:-.3px\"' : ''}>${have(k) > 9999 ? Math.floor(have(k) / 1000) / 10 + '만' : have(k)}</b></span>`).join('')}<button class=\"ehq\" data-ehq=\"h\">")
open('c1690_patch.py', 'w').write('C1690_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
