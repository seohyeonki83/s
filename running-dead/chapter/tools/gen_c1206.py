import pathlib
s = pathlib.Path('c1205.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# ── 부패가스 다시 짜기 ─────────────────────────────────────────────────────────
#  1) 판 안 강화: 지속 (4 → 10초, 그대로) 에 더해 가스 안의 적이 받는 피해 배수도 큰다 — 처음 ×1.5 → 끝 (8단계) ×3.
#     전: 배수는 무기 강화 고급 '농도' 로만 컸다 (×2 → ×5).
#  2) 무기 강화 고급: '농도' → '보호' — 가스 안에 있는 나 · 동료가 받는 피해를 나눈다. 0단계 ÷1 (그대로) → 10단계 ÷3 (3분의 1), 단계마다 0.2씩.
#     id (gas_dmg) 는 그대로 — 저장 호환 (찍어 둔 농도 단계는 보호 단계로 넘어온다).
#  3) 전설 범위 · 신화 혼란 · 초월 부패 좀비는 그대로.

# 수치
rep("const chGasM = () => 2 + 0.3 * chEu('gas_dmg');",
    "const chGasM = (n = lvW('gas')) => 1.5 + 0.15 * Math.max(0, Math.min(10, n));   /* c1206: 판 안 강화 ×1.5 → ×3 (전: 무기 강화 고급 ×2 → ×5) */\n"
    "  const chGasProt = () => 1 + 0.2 * chEu('gas_dmg');   // c1206: 무기 강화 고급 = 가스 안의 나 · 동료가 받는 피해 ÷1 → ÷3 (단계마다 0.2씩)\n"
    "  const chGasProtK = (v) => CHAPTER && chGases.length && v && isZombie(v) && chInGas(v) ? chGasProt() : 1;   // 그 몸이 지금 받는 피해를 나눌 값 (가스 밖 · 적 = 1)")
rep("//   산성 · 폭발 · 감전 피해는 그대로. 판 안 강화 = 지속 4 → 10초 (잔류제가 더 늘린다) · 고급 = 가운데 배수 ×2 → ×5 · 전설 = 범위 (내 인지거리 70% × 0.8 → 1.5) · 신화 = 혼란 · 초월 = 부패 좀비",
    "//   산성 · 폭발 · 감전 피해는 그대로. 판 안 강화 = 배수 ×1.5 → ×3 + 지속 4 → 10초 (잔류제가 더 늘린다) · 고급 = 가스 안의 나 · 동료가 받는 피해 ÷1 → ÷3 (c1206 — 전: 배수 ×2 → ×5) · 전설 = 범위 (내 인지거리 70% × 0.8 → 1.5) · 신화 = 혼란 · 초월 = 부패 좀비")

# 가스 안의 나 · 동료가 받는 피해 — 총격 · 근접 · 드론 · 보스 기관포 (landHit) + 차에 치이는 피해 (두 곳)
rep("    if (a && a.bBoss) dmg *= 2;   // c539: 기지 수호 로봇 공격 2배",
    "    if (CHAPTER && chGases.length && v && isZombie(v)) { const gp = chGasProtK(v); if (gp > 1) dmg /= gp; }   // c1206: 부패가스 고급 — 가스 안의 나 · 동료는 받는 피해 ÷1 → ÷3\n"
    "    if (a && a.bBoss) dmg *= 2;   // c539: 기지 수호 로봇 공격 2배")
rep("if (isZombie(b)) { b.hp = Math.max(0, b.hp - (b === me && chInvT > 0 ? 0 /* c1010 */ : dmg)); if (b.hp <= 0) b.knockDie = true; }",
    "if (isZombie(b)) { b.hp = Math.max(0, b.hp - (b === me && chInvT > 0 ? 0 /* c1010 */ : dmg / chGasProtK(b) /* c1206: 부패가스 고급 */)); if (b.hp <= 0) b.knockDie = true; }", 2)

# 무기 강화 (로비) — 고급 칸
rep("{ id: 'gas_dmg', nm: '농도' }", "{ id: 'gas_dmg', nm: '보호' /* c1206: 농도 (적 피해 배수) → 보호 (가스 안의 나 · 동료가 받는 피해 ÷) — id는 그대로 (저장 호환) */ }")
rep("{ ds: '가스가 짙어져 적이 더 큰 피해를 입습니다.', v: (L) => `피해 ×${chEuF(2 + 0.3 * L)}` }",
    "{ ds: '가스 안에 있는 나와 동료들이 피해를 덜 받습니다.', v: (L) => L ? `받는 피해 ÷${chEuF(1 + 0.2 * L)}` : '피해 감소 없음' }   /* c1206 */")
rep("gas: '판 안: 가스 지속 4초 → 10초'", "gas: '판 안: 가스 안의 적이 받는 피해 1.5배 → 3배 · 지속 4초 → 10초'")

# 판 안 — 강화 카드 · 지금/다음 줄 · 무기 정보 칸
rep("gas: ['지속', (n) => `${chEuF(chGasDur(n))}초`],", "gas: ['피해', (n) => `×${chEuF(chGasM(n))} · ${chEuF(chGasDur(n))}초`],   /* c1206: 배수도 판 안에서 큰다 */")
rep("(n) => `가스 지속 ${chEuF(chGasDur(n))}초`]", "(n) => `적이 받는 피해 ×${chEuF(chGasM(n))} · 지속 ${chEuF(chGasDur(n))}초`]   /* c1206: 배수도 판 안에서 큰다 (한 줄에 들어가게 '가스' 뺌) */")
rep("R.push(['범위', chEuF(chGasR()) + '칸'], ['피해', '×' + chEuF(chGasM())]);",
    "R.push(['범위', chEuF(chGasR()) + '칸']); if (E('gas_dmg')) R.push(['보호', '나 · 동료가 받는 피해 ÷' + chEuF(chGasProt())]);   /* c1206: 피해 배수는 판 안 강화 줄로 */")

pathlib.Path('c1206_patch.py').write_text('C1206_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
