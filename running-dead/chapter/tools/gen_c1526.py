import pathlib
s = pathlib.Path('c1525.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# ── 훈련병 — 체력 경찰의 80% · 공격 사거리 15% 짧게 (공격력 70% · 넉백 없음은 shoot 쪽)
rep("function chTcTrainee(x, z) { const c = chTcGun(x, z, 'police'); c.tcU = 'tr';",
    "function chTcTrainee(x, z) { const c = chTcGun(x, z, 'police'); c.tcU = 'tr'; c.hp = c.maxHp = c.maxHp * 0.8; c.sight *= 0.85 /* c1526: 체력 80% · 사거리 85% */;")
rep("    landHit(c, z, z === me && hasVest ? base * bk * vestK(lvE('vest')) : base * bk);",
    "    const trK = c.tcU === 'tr' ? 0.7 : 1;   /* c1526: 훈련병 공격력 70% */\n"
    "    landHit(c, z, (z === me && hasVest ? base * bk * vestK(lvE('vest')) : base * bk) * trK);")
rep("else if (CHAPTER && c.police && !c.military && isZombie(z)) { chKnock(z, c.foot.x, c.foot.z, 2); }",
    "else if (CHAPTER && c.police && !c.military && isZombie(z) && c.tcU !== 'tr' /* c1526: 훈련병은 넉백 없음 */) { chKnock(z, c.foot.x, c.foot.z, 2); }")
# ── 시작하자마자 훈련병 3마리 — 내 인지거리 바로 바깥 · 세 방향에서 동시에 나에게
rep("for (let i = 0; i < 8; i++) chC.fac.push(chTcMachine(i));",
    "for (let i = 0; i < 8; i++) chC.fac.push(chTcMachine(i));\n"
    "    { const a0 = Math.random() * Math.PI * 2, R = me.sense + 0.6;   /* c1526: 시작 훈련병 3 — 내 인지거리 바로 바깥 · 방향 랜덤 (서로 120° 안팎) */\n"
    "      for (let i = 0; i < 3; i++) { const a = a0 + i * Math.PI * 2 / 3 + rand(-0.5, 0.5); chTcTrainee(Math.cos(a) * R, Math.sin(a) * R).mopHunt = true; } }")

pathlib.Path('c1526_patch.py').write_text('C1526_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
