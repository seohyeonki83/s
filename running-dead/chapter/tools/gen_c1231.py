import pathlib
s = pathlib.Path('c1230.mjs').read_text()
R = []
def rep(old, new, n=1):
    global s
    assert s.count(old) == n, (s.count(old), old[:90])
    s = s.replace(old, new); R.append((old, new))

# ── 1) 불도저 · 장갑차 체력 35% ↑ (장갑차 = 불도저 2배 유지)
for t in ("장갑차 = 불도저 2배 (9000) */", "불도저 1대 4500 */"):
    rep(t + " * 1.15 /* c1225: 15% ↑ */", t + " * 1.15 /* c1225: 15% ↑ */ * 1.35 /* c1231: 35% ↑ */")

# ── 2) 돌진 뒤 멈춤 — 쉬는 시간(2~3초) 4배 동안 제자리에 서서 숨 고르기 (안 쏜다) → 그다음 평소대로
rep("car.tkPh = null; car.dashT = 0; car.dashAt = rand(2, 3) /* c1193",
    "car.tkPh = 'rest'; car.tkPhT = rand(2, 3) * 4 /* c1231: 돌진 뒤 멈춤 4배 (8~12초) — 숨 고르기 */; car.vx = car.vz = 0; car.tkV = 0; car.dashT = 0; car.dashAt = rand(2, 3) /* c1193")
rep("    // 기관포\n    car.atkT -= dt;",
    "    if (car.tkPh === 'rest') { car.tkPhT -= dt; car.vx = car.vz = 0; car.tkV = 0; car.burstN = 0; car.spOn = false; chTankBreath(car, dt); if (car.tkPhT <= 0) { car.tkPh = null; car.brJx = car.brJz = car.brJr = car.brJy = 0; } return; }   // c1231: 돌진 뒤 숨 고르기 — 서서 증기 · 부르르 (콜라이더는 안 움직인다)\n    // 기관포\n    car.atkT -= dt;")
rep("      car.g.position.set(car.x, 0.05, car.z);\n      car.g.rotation.y = -car.h;\n    }",
    "      car.g.position.set(car.x, 0.05, car.z);\n      car.g.rotation.y = -car.h;\n      if (car.tkPh === 'rest' && car.brJx !== undefined) { car.g.position.x += car.brJx; car.g.position.z += car.brJz; car.g.position.y += car.brJy; car.g.rotation.y += car.brJr; }   // c1231: 숨 고르기 떨림 (보이기만)\n    }")
rep("  function chDozerSteam(car, dt) {",
    """  function chTankBreath(car, dt) {             // c1231: 숨 고르기 — 푹 · 푹 증기를 뿜고 · 덜컹 · 부르르 (보이기만)
    const fx = Math.cos(car.h), fz = Math.sin(car.h), rx = -fz, rz = fx, hl = CAR_L * CH_TK_KL / 2, hw = CAR_W * CH_TK_K / 2;
    car.brT = (car.brT || 0) + dt;
    if ((car.brP = (car.brP ?? 0.2) - dt) <= 0) {   // 푸시 — 양옆 · 뒤로 증기 한 번 크게, 몸이 덜컹
      car.brP = rand(0.9, 1.3); car.brK = 1;
      for (const sd of [-1, 1]) for (let i = 0; i < 5; i++) { const sp = rand(2.5, 4.5), vx = (rx * sd - fx * 0.3) * sp + rand(-0.4, 0.4), vz = (rz * sd - fz * 0.3) * sp + rand(-0.4, 0.4); const f = puff(car.x + rx * sd * hw * 0.9 - fx * hl * 0.4, 0.45, car.z + rz * sd * hw * 0.9 - fz * hl * 0.4, i % 2 ? 0xf4f1ea : 0xd9d5cc, rand(0.5, 0.7), rand(2.4, 3.4), rand(0.5, 0.75), vx, rand(0.5, 1.2), vz, 0.9, i * 0.02); f.s.renderOrder = 5.5; }
      const bx = car.x - fx * hl * 0.85, bz = car.z - fz * hl * 0.85;
      for (let i = 0; i < 4; i++) { const f = puff(bx + rand(-0.2, 0.2), 0.8, bz + rand(-0.2, 0.2), Math.random() < 0.7 ? 0xf2efe6 : 0xc9c4b8, rand(0.5, 0.65), rand(2.6, 3.6), rand(0.8, 1.1), -fx * rand(1, 2) + rand(-0.4, 0.4), rand(1.8, 2.8), -fz * rand(1, 2) + rand(-0.4, 0.4), 0.9, i * 0.04); f.s.renderOrder = 5.5; }
      dust(bx, bz, 5, 1.2);
    }
    car.brK = Math.max(0, (car.brK || 0) - dt * 2.2);   // 덜컹 → 잦아드는 부르르
    const a = 0.025 + 0.06 * car.brK, w = car.brT * 47;
    car.brJx = (Math.sin(w) * fx + Math.sin(w * 1.37) * rx) * a; car.brJz = (Math.sin(w) * fz + Math.sin(w * 1.37) * rz) * a;
    car.brJy = Math.abs(Math.sin(car.brT * 23)) * 0.03 * car.brK; car.brJr = Math.sin(w * 0.83) * 0.012 * (0.4 + car.brK);
  }
  function chDozerSteam(car, dt) {""")

# ── 3) 부패가스 → 재생가스
# 판 안: 보호 25 → 70% (나 · 동료) · 범위 지금의 80% → 200%. 지속은 판 안에서 빠짐 (무기 강화 4 → 8초)
rep("const chGasDur = (n = lvW('gas')) => 4 + 0.6 * Math.max(0, Math.min(10, n));",
    "const chGasDur = (L = chEu('gas_rng')) => 4 + 0.4 * L;   /* c1231: 재생가스 — 지속은 무기 강화(전설)만: 4 → 8초 */")
rep("const chGasR = () => ((me && me.sense) || SIGHT) * 0.7 * (0.88 + 0.062 * chEu('gas_rng'));",
    "const chGasR = (n = lvW('gas'), s = (me && me.sense) || SIGHT) => s * 0.7 * 0.88 * (0.8 + 0.12 * Math.max(0, Math.min(10, n)));   /* c1231: 판 안 범위 — c1230 처음 범위의 80% → 10단계 2배 */")
rep("const chGasM = (n = lvW('gas')) => 1.5 + 0.15 * Math.max(0, Math.min(10, n));",
    "const chGasM = (L = chEu('gas_conf')) => 1 + 0.1 * L;   /* c1231: 무기 강화(신화) — 적이 받는 피해 ×1 → ×2 */")
rep("const chGasProt = () => 1 + 0.2 * chEu('gas_dmg');",
    "const chGasRed = (n = lvW('gas')) => 0.25 + 0.045 * Math.max(0, Math.min(10, n)), chGasProt = () => 1 / (1 - chGasRed());   /* c1231: 판 안 보호 — 나 · 동료가 받는 피해 25 → 70% ↓ */ const chGasHeal = () => chEuNew('gas_dmg', 0.02, 0.05);   /* c1231: 무기 강화(고급) 힐링 — 초당 최대 체력 2 → 5% */")
rep("const chGasConfP = () => chEuNew('gas_conf', 0.05, 0.20), chGasRotP = () => chEuNew('gas_rot', 0.05, 0.20);",
    "const chGasConfP = () => chEuNew('gas_rot', 0.05, 0.20), chGasRotP = () => 0;   /* c1231: 혼란 = 초월 칸 · 부패 좀비 없앰 */")
rep("    let k = 1;\n    for (const g of chGases) { const d = Math.hypot(x - g.x, z - g.z);",
    "    let k = 0;   /* c1231: 가스 밖 = 0 (배수가 1이어도 가스 안을 알게) */\n    for (const g of chGases) { const d = Math.hypot(x - g.x, z - g.z);")
rep("  const chGasK = (v) => !chGases.length || !v ? 1 : v.kind === 'obj' ? (v.car ? chGasAt(v.car.x, v.car.z, null) : 1) : v.drone ? chGasAt(v.x, v.z, null) : v.foot ? chGasAt(v.foot.x, v.foot.z, v.space || null) : 1;\n  const chInGas = (v) => chGasK(v) > 1;",
    "  const chGasRaw = (v) => !chGases.length || !v ? 0 : v.kind === 'obj' ? (v.car ? chGasAt(v.car.x, v.car.z, null) : 0) : v.drone ? chGasAt(v.x, v.z, null) : v.foot ? chGasAt(v.foot.x, v.foot.z, v.space || null) : 0;\n  const chGasK = (v) => Math.max(1, chGasRaw(v));\n  const chInGas = (v) => chGasRaw(v) > 0;")
rep("    if (chConfL.length) chConfTick(dt);\n  }",
    "    if (chConfL.length) chConfTick(dt);\n    const hl = chGases.length ? chGasHeal() : 0;   // c1231: 힐링 — 가스 안의 나 · 동료\n    if (hl > 0) for (const z of bodies) if (isZombie(z) && z.hp > 0 && z.hp < z.maxHp && chInGas(z)) z.hp = Math.min(z.maxHp, z.hp + z.maxHp * hl * dt);\n  }")
# 혼란: 생명체만 (드론 · 로봇 안 걸림)
rep("    if (c.drone) return !c.dead && !c.conf && !c.mad && !c.ride && !c.cvy && !(c.lureT > 0);\n    return c.kind === 'citizen' && !c.conf",
    "    if (c.drone) return false;   // c1231: 혼란은 생명체만 (기계류 안 걸림)\n    return c.kind === 'citizen' && !c.robot && !c.conf")
# 이름 · 문구
rep("icon: IC.gas, name: '부패가스'", "icon: IC.gas, name: '재생가스' /* c1231 */")
rep("wp: '부패가스'", "wp: '재생가스' /* c1231 */")
rep("gas: [{ id: 'gas_dmg', nm: '보호' /* c1206", "gas: [{ id: 'gas_dmg', nm: '힐링' /* c1231: 재생가스 — 고급 힐링 · 전설 지속시간 · 신화 피해 증가 · 초월 혼란 (id는 칸 자리 그대로 — 저장 호환) */ /* c1206")
rep("{ id: 'gas_rng', nm: '범위' }, { id: 'gas_conf', nm: '혼란' }, { id: 'gas_rot', nm: '부패 좀비' }]",
    "{ id: 'gas_rng', nm: '지속시간' }, { id: 'gas_conf', nm: '피해 증가' }, { id: 'gas_rot', nm: '혼란' }]")
rep("gas: [{ ds: '가스 안에 있는 나와 동료들이 피해를 덜 받습니다.', v: (L) => L ? `받는 피해 ÷${chEuF(1 + 0.2 * L)}` : '피해 감소 없음' }",
    "gas: [{ ds: '가스 안에 있는 나와 동료들이 체력을 회복합니다.', v: (L) => L ? `초당 최대 체력의 ${chEuF(2 + 3 * (L - 1) / 9)}%` : '힐링 없음' } /* c1231 */")
rep("{ ds: '가스가 더 넓게 퍼집니다.', v: (L) => `범위 ${chEuF(SIGHT * 0.7 * (0.88 + 0.062 * L))}칸` }",
    "{ ds: '가스가 더 오래 남습니다.', v: (L) => `지속 ${chEuF(4 + 0.4 * L)}초` } /* c1231 */")
rep("{ ds: '가스 안의 적들이 일정 확률로 혼란에 빠져 서로 공격합니다.', v: (L) => L ? `혼란 확률 ${chEuF(5 + 15 * (L - 1) / 9)}%` : '혼란 없음' },",
    "{ ds: '가스 안의 적들이 더 많은 피해를 입습니다.', v: (L) => L ? `적이 받는 피해 ×${chEuF(1 + 0.1 * L)}` : '피해 증가 없음' }, /* c1231 */")
rep("{ ds: '가스 안에서 감염된 인간이 확률로 가스를 쏘는 부패 좀비가 됩니다.', v: (L) => L ? `부패 좀비 확률 ${chEuF(5 + 15 * (L - 1) / 9)}%` : '부패 좀비 없음' }]",
    "{ ds: '가스 안의 인간들이 일정 확률로 혼란에 빠져 서로 공격합니다. 가스를 벗어나기 전까지 풀리지 않습니다. 기계는 걸리지 않습니다.', v: (L) => L ? `혼란 확률 ${chEuF(5 + 15 * (L - 1) / 9)}%` : '혼란 없음' }] /* c1231 */")
rep("gas: ['피해', (n) => `×${chEuF(chGasM(n))} · ${chEuF(chGasDur(n))}초`],",
    "gas: ['보호', (n) => `${chEuF(chGasRed(n) * 100)}% · ${chEuF(chGasR(n, SIGHT))}칸`],   /* c1231 */")
rep("gas: ['부패가스를 뿌립니다.', '가스 안의 적들이 더 많은 피해를 입습니다.', '내가 선 자리에 가스가 퍼집니다. 가스 안의 적은 어디에 있든 때리는 공격에 똑같이 더 큰 피해를 입습니다. 산성 · 폭발 · 감전 피해는 그대로입니다.', (n) => `적이 받는 피해 ×${chEuF(chGasM(n))} · 지속 ${chEuF(chGasDur(n))}초`]",
    "gas: ['재생가스를 뿌립니다.', '가스 안의 나와 동료들이 피해를 덜 받습니다.', '내가 선 자리에 가스가 퍼집니다. 가스 안의 나와 동료들은 받는 피해가 줄어듭니다. 강화하면 더 많이 줄고 가스가 더 넓게 퍼집니다.', (n) => `받는 피해 ${chEuF(chGasRed(n) * 100)}% ↓ · 범위 ${chEuF(chGasR(n, SIGHT))}칸`] /* c1231 */")
rep("if (k === 'gas') { R.push(['범위', chEuF(chGasR()) + '칸']); if (E('gas_dmg')) R.push(['보호', '나 · 동료가 받는 피해 ÷' + chEuF(chGasProt())]);",
    "if (k === 'gas') { R.push(['범위', chEuF(chGasR()) + '칸'], ['보호', chEuF(chGasRed() * 100) + '%'], ['지속', chEuF(chGasDur()) + '초']); if (E('gas_dmg')) R.push(['힐링', '초당 ' + chEuF(chGasHeal() * 100) + '%']); if (E('gas_conf')) R.push(['피해 증가', '×' + chEuF(chGasM())]); if (E('gas_rot')) R.push(['혼란', P('gas_rot', 5, 20) + '%']); } if (false) {   /* c1231 */")
rep("'테이저건, 현금, 부패가스, 산성 자폭 스위치, 산성 폭발의 효과가 더 오래 지속됩니다.', '테이저건, 현금, 부패가스, 산성 자폭 스위치, 산성 폭발의 효과가 더 오래 지속됩니다.'", "'테이저건, 현금, 재생가스, 산성 자폭 스위치, 산성 폭발의 효과가 더 오래 지속됩니다.', '테이저건, 현금, 재생가스, 산성 자폭 스위치, 산성 폭발의 효과가 더 오래 지속됩니다.'")
rep('"테이저건, 현금, 부패가스, 산성', '"테이저건, 현금, 재생가스, 산성')
pathlib.Path('c1231_patch.py').write_text('C1231_R = ' + repr(R) + '\n')
print('ok', len(R))
