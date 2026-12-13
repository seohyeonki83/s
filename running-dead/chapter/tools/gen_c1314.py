import pathlib
s = pathlib.Path('c1313.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
# --- c1314: 전체 난이도 2 ↓ + 전체 조정이 닿는 곳을 숫자 하나(CH_ALL)로 묶는다 ---
rep("  const CH_SK = CH_RUN ? ", "  const CH_ALL = 0.98;   /* c1314: 전체 난이도 조정은 이제 이 숫자 하나 — 사람 · 드론 · 보스 차량 · 수감자 체력 / 적 공격 / 돌진 / 차 충돌이 전부 이걸 읽는다 (c1314: 전체 2 ↓) */\n  const CH_SK = CH_RUN ? ")
# 사람: 실제 체력(hp)도 최대 체력과 똑같이 곱한다 — c1248부터 전체 조정이 최대 체력에만 들어가고 있었다
rep("c.maxHp *= 0.96 /* c1297: 전체 4% ↓ */", "const hp0 = c.maxHp; c.maxHp *= CH_ALL /* c1314 */ * 0.96 /* c1297: 전체 4% ↓ */")
rep("c.hp *= CH_SK * CH_E7H * 0.97 * 0.99 * 0.98 * 0.98 * 0.99 * 0.99 * 1.01 * yk; }", "c.hp *= c.maxHp / hp0;   /* c1314: 실제 체력 = 최대 체력과 같은 배율 (c1248 ~ c1297의 전체 조정이 실제 체력에는 빠져 있었다) */ }")
# 적 공격
rep("dmg *= 0.96 /* c1297: 전체 4% ↓ */", "dmg *= CH_ALL /* c1314 */ * 0.96 /* c1297: 전체 4% ↓ */")
# 드론: hp · maxHp 를 한 식으로 (c1270부터 최대 체력만 내려가고 실제 체력은 그대로였다)
i0 = s.index("const d = { kind: 'drone', drone: true, space: null, x, z, foot: new THREE.Vector3(x, 0, z), hp: CH_DRONE_HP * CH_SK")
i1 = s.index(", maxHp: CH_DRONE_HP * CH_SK", i0); i2 = s.index(", h: CH_DRONE_H", i1)
head = "const d = { kind: 'drone', drone: true, space: null, x, z, foot: new THREE.Vector3(x, 0, z), "
assert s[i0:i0 + len(head)] == head
chain = s[i1 + len(", maxHp: "):i2]
assert chain.startswith("CH_DRONE_HP * CH_SK") and chain.endswith("* 0.96 /* c1297 */") and '\n' not in chain, chain[-60:]
rep(s[i0:i2] + ", h: CH_DRONE_H", "const dh = " + chain + " * CH_ALL /* c1314 */;   /* c1314: 실제 체력 = 최대 체력 (한 식) */ " + head + "hp: dh, maxHp: dh, h: CH_DRONE_H")
# 보스 차량
rep("* 0.99 /* c1287 */ * 0.96 /* c1297 */ * (car.gt ? 1 : 0.88)", "* 0.99 /* c1287 */ * 0.96 /* c1297 */ * CH_ALL /* c1314 */ * (car.gt ? 1 : 0.88)")
# 수감자 (분홍) — 체력이 전체 조정에서 빠져 있었다. 이제부터 따른다
rep("* CH_E7H * CH_SK /* c1007: 분홍도 스테이지 강화 */", "* CH_E7H * CH_SK /* c1007: 분홍도 스테이지 강화 */ * CH_ALL /* c1314: 수감자 체력도 전체 조정을 따른다 */")
# 돌진 · 차 충돌
rep("0.96 /* c1298: 전체 4% ↓ (c1297) — 돌진도 난이도에 물린다 */", "0.96 /* c1298: 전체 4% ↓ (c1297) — 돌진도 난이도에 물린다 */ * CH_ALL /* c1314 */")
rep("0.96 /* c1298: 전체 4% ↓ (c1297) — 적 차에 치일 때도 */", "0.96 /* c1298: 전체 4% ↓ (c1297) — 적 차에 치일 때도 */ * CH_ALL /* c1314 */")
import pathlib
pathlib.Path('c1314_patch.py').write_text('C1314_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
