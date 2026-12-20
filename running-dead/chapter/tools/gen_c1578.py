import pathlib
s = pathlib.Path('c1577.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("Math.random() < 0.5 ? ['soldier', 'robot'] : ['soldier', 'trbot'] /* c1566",
    "Math.random() < 0.5 ? ['soldier', 'robot', 'tr', 'tr'] : ['soldier', 'tr', 'tr', 'trbot'] /* c1578: 1차 변신 후 — 반반 군인 + 군사 로봇 + 훈련병 2 / 군인 + 훈련병 2 + 훈련 로봇 */ /* c1566")
rep("F = [k === 3 ? 'tr' : 'sniper'];", "F = k === 3 ? ['tr', 'tr', 'tr', 'trbot'] : ['sniper', 'tr', 'tr', 'tr'];   /* c1578: 2차 — 방패 군인 + 훈련병 3 + 훈련 로봇 · 3차 — 방패 군인 + 저격수 + 훈련병 3 */")
rep("c = t === 'tr' ? chTcTrainee(bx, bz) : chTcGun(bx, bz, t);", "c = t === 'tr' ? chTcTrainee(bx, bz) : t === 'trbot' ? chTcTrBot(bx, bz) : chTcGun(bx, bz, t);")
pathlib.Path('c1578_patch.py').write_text('C1578_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
