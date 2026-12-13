import pathlib
s = pathlib.Path('c1314.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
# ── c1315: 전수 감사에서 확정된 것들 ──
# 1) 사물(벽 · 문 · 차 · 바리케이트 · 금고)에 묻은 산성 — 마지막 초 도트
rep("if (o.dead || o.off || (e.T -= dt) <= 0) { chAcidObjL.splice(i, 1); continue; }",
    "if (o.dead || o.off || (e.T -= dt) <= -0.05 /* c1315: 마지막 초 도트까지 (3초 = 3번) — 사람(c1307)과 같게 */) { chAcidObjL.splice(i, 1); continue; }")
# 2) 보스 차량에 묻은 자폭 산성 — 마지막 초 도트
rep("if (car.goo && (car.gooLeft -= dt) <= 0) { car.goo = false;",
    "if (car.goo && (car.gooLeft -= dt) <= -0.05 /* c1315: 마지막 초 도트까지 (4초 = 4번) */) { car.goo = false;")
# 3) 재생가스 — 마지막 초 회복 (구름이 0.05초 더 남는다 · 혼란 굴림은 그대로)
rep("if (g.t >= g.T) { chGasDrop(g); chGases.splice(i, 1); continue; }",
    "if (g.t >= g.T + 0.05 /* c1315: 마지막 초 회복까지 (4초 = 4번) */) { chGasDrop(g); chGases.splice(i, 1); continue; }")
rep("out = Math.min(1, (g.T - g.t) / 0.6);", "out = Math.max(0, Math.min(1, (g.T - g.t) / 0.6));")
rep("if (chGasConfP() > 0 && (g.cf -= dt) <= 0) { g.cf += 2; chGasConf(g); }",
    "if (chGasConfP() > 0 && g.t < g.T - 1e-6 /* c1315: 가스가 끝나는 순간의 굴림은 안 한다 — 걸려도 가스가 바로 사라져 풀리는데, 30Hz 이하에서만 굴려지던 것 */ && (g.cf -= dt) <= 0) { g.cf += 2; chGasConf(g); }")
# 4) 테이저 방전 — 감전이 실제로 흐른 시간으로 센다
rep("if (c.kind !== 'citizen' || !c.tzAoe) continue; if (!(c.stunT > 0)) { c.tzAoe = false; continue; } if ((c.tzT = (c.tzT || 0) + dt) < 1) continue; c.tzT -= 1;",
    "if (c.kind !== 'citizen' || !c.tzAoe) continue;"
    " /* c1315: 방전은 감전이 실제로 흐른 시간으로 센다 — 감전 2초 = 2번 (전: 마지막 한 번이 화면 주사율에 따라 빠졌다) · 잠든 구역은 감전이 멈춰 있으니 방전도 멈춘다 (전: 끝없이 방전) */"
    " const st = Math.max(0, c.stunT || 0), was = c.tzP ?? st; c.tzP = st; if (st < was) c.tzT = (c.tzT || 0) + Math.min(0.25, was - st); if (st <= 0) c.tzAoe = false;"
    " if (!((c.tzT || 0) >= 1 - 1e-6)) continue; c.tzT -= 1;")
rep("c.tzAoe = true; /* c844: 방전 */", "if (!c.tzAoe) c.tzT = 0; c.tzAoe = true; c.tzP = c.stunT; /* c1315: 새 감전은 0부터 센다 */ /* c844: 방전 */")
# 5) 덩치 가시 — 사물도 일반 피해 그대로 (c1312와 같게 · 지금은 특성이 꺼져 있어 안 도는 코드)
rep("const hitO = (o) => { const k = CH_SK !== 1 && !(o.car && (o.car.tank || o.car.cvy)) ? CH_SK : 1, dd = d / k; o.hp = Math.max(0, o.hp - dd);",
    "const hitO = (o) => { const dd = d;   /* c1315: 사물도 일반 피해 그대로 (c1312 — 난이도는 사물 체력 쪽에) */ o.hp = Math.max(0, o.hp - dd);")
# 6) 자폭 스위치 강화 카드 — 범위 숫자를 실제(0.35씩)와 같게
rep("bomb: ['범위', (n) => `${chEuF(2.5 + 0.25 * n + 0.085 * chTrait('bomb'))}칸`]",
    "bomb: ['범위', (n) => `${chEuF(2.5 + 0.35 * n /* c1315: 실제와 같게 (c1243) */ + 0.085 * chTrait('bomb'))}칸`]")
# 7) 테이저 강화 카드 — 실제처럼 0.5명 단위
rep("taser: ['', (n) => `${chEuF(1 + 0.5 * n)}명`]", "taser: ['', (n) => `${chEuF(1 + 0.5 * Math.round(n) /* c1315: 실제와 같게 (c1108) */)}명`]")
# 8) 재생가스 지속 강화 문구 — 실제(+0.5초씩)와 같게
rep("v: (L) => `지속 +${chEuF(0.2 * L)}초` }", "v: (L) => `지속 +${chEuF(0.5 * L /* c1315: 실제와 같게 (c1308) */)}초` }")
# 9) 테이저 방전 범위 문구 — 실제 거리로
rep("v: (L) => L ? `범위 ${chEuF(1 + 2 * (L - 1) / 9)}칸` : '방전 없음' }", "v: (L) => L ? `범위 ${chEuF(MELEE * 0.7 * (1 + 2 * (L - 1) / 9) /* c1315: 실제 거리 */)}칸` : '방전 없음' }")
rep("'범위 ' + chEuF(1 + 2 * (E('taser_aoe') - 1) / 9) + '칸'", "'범위 ' + chEuF(MELEE * 0.7 * (1 + 2 * (E('taser_aoe') - 1) / 9) /* c1315 */) + '칸'")
# 10) 도트 숫자 — 소수 한 자리까지
rep("function chDotPop(x, z, n, y = 1.3) { n = Math.round(n);", "function chDotPop(x, z, n, y = 1.3) { n = Math.round(n * 10) / 10;   /* c1315: 소수 한 자리까지 — 산성 강도 +1.5 일 때 5.5 를 6 으로 올려 보이던 것 */")
rep("g.font = '800 52px system-ui, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineWidth = 10; g.strokeStyle = 'rgba(0,0,0,0.75)'; g.strokeText('-' + n, 64, 34); g.fillStyle = '#7ed321'",
    "g.font = '800 ' + (String(n).length > 3 ? 38 : String(n).length > 2 ? 44 : 52) /* c1315: 소수가 붙은 숫자는 조금 작게 (글자판 128칸 안에 여유 있게) */ + 'px system-ui, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineWidth = 10; g.strokeStyle = 'rgba(0,0,0,0.75)'; g.strokeText('-' + n, 64, 34); g.fillStyle = '#7ed321'")
# 11) 드론에 묻은 산성 — 실제 시간으로 센다 · 끝나는 순간의 마지막 한 번 · 새로 묻으면 0부터
rep("if (d.goo > 0) { d.goo -= dt; if ((d.gooT += dt) >= CH_DOT_T) { d.gooT -= CH_DOT_T;",
    "if (d.goo > 0) { d.goo -= dt0;   /* c1315: 도트 시간은 실제 시간 — 끈적임 · 정전기로 느려진 시간(dt)으로 세면 산성 4초가 최대 40초로 늘어졌다 (사람은 원래 실제 시간) */ if ((d.gooT += dt0) >= CH_DOT_T - (d.goo <= 0 ? 0.05 : 0) /* 끝나는 순간의 마지막 한 번 */) { d.gooT -= CH_DOT_T;")
rep("else if (d.acid > 0) { d.acid -= dt; if ((d.acidT += dt) >= CH_DOT_T) { d.acidT -= CH_DOT_T;",
    "else if (d.acid > 0) { d.acid -= dt0; if ((d.acidT += dt0) >= CH_DOT_T - (d.acid <= 0 ? 0.05 : 0) /* c1315 */) { d.acidT -= CH_DOT_T;")
rep("d.goo = Math.max(d.goo, chGooT());   /* c420 */ d.acid = 0; }", "if (!(d.goo > 0)) d.gooT = 0;   /* c1315: 새로 묻으면 0부터 센다 (사람과 같게) */ d.goo = Math.max(d.goo, chGooT());   /* c420 */ d.acid = 0; }")
rep("if (d.goo <= 0) { d.acid = Math.max(d.acid, T); }", "if (d.goo <= 0) { if (!(d.acid > 0)) d.acidT = 0;   /* c1315 */ d.acid = Math.max(d.acid, T); }")

# 12) 판 안 무기 돋보기 — 감전 · 가스 지속 · 산성 시간도 잔류제를 넣은 실제 값으로 (분노는 c1302부터 그랬다)
rep("R.push(['감전', s(2 + 0.3 * E('taser_dur'))]);", "R.push(['감전', s((2 + 0.3 * E('taser_dur')) * chLingK() /* c1315: 잔류제 포함 (분노 c1302와 같게) */)]);")
rep("['지속', chEuF(chGasDur()) + '초']", "['지속', chEuF(chGasDur() * chLingK() /* c1315: 잔류제 포함 */) + '초']")
rep("R.push(['산성', s(4 + 0.6 * Math.min(10, lvW('bomb')))]);", "R.push(['산성', s(chGooT() /* c1315: 잔류제 포함 */)]);")

import pathlib
pathlib.Path('c1315_patch.py').write_text('C1315_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
