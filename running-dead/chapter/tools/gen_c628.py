import pathlib
s = pathlib.Path('c627.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c628: 건트럭 속도 15% 줄임 (5.67 → 4.82칸/초 · 들키기 전과 후 모두) — 불도저 · 장갑차는 그대로
rep("CAR_SPEED * 0.9) /* c421: 산성 둔화 없음 */ * (car.goo ? chStickyK() : 1)", "CAR_SPEED * 0.9) /* c421: 산성 둔화 없음 */ * (car.gt ? 0.85 : 1)   /* c628: 건트럭 15% 느리게 */ * (car.goo ? chStickyK() : 1)")
# c628: 건트럭이 무리에 에워싸였을 때 — 나한테서 멀리(맴도는 거리 밖) 막혀도 밀고 나간다
#   전: '밀고 나가기'는 맴도는 거리 밖으로 나오면 끝나게 돼 있어서, 처음부터 그 밖에서 에워싸이면 시작하자마자 끝났다 → 그 자리에 서서 맞기만 했다
#   후: 밖에서 시작한 밀고 나가기는 6칸을 가거나 2.5초가 지나야 끝난다 · 벽이 아니라 무리에 막힌 거면 후진하지 않고 바로 밀고 나간다
rep("    const out = () => { car.gtPh = 'out'; car.gtT = 2.5; const a = Math.atan2(dz, dx) + car.gtDir * 0.5; car.gtOx = Math.cos(a); car.gtOz = Math.sin(a); car.gtSt = 0; };",
    "    const out = () => { car.gtPh = 'out'; car.gtT = 2.5; const a = Math.atan2(dz, dx) + car.gtDir * 0.5; car.gtOx = Math.cos(a); car.gtOz = Math.sin(a); car.gtSt = 0; car.gtOutIn = d <= R * 1.1; car.gtOX0 = car.x; car.gtOZ0 = car.z; };")
rep("      if ((car.gtT -= dt) <= 0 || d > R * 1.1) { car.gtPh = 'orbit'; car.gtSt = 0; car.tkPh = null; }",
    "      if ((car.gtT -= dt) <= 0 || (car.gtOutIn ? d > R * 1.1 : Math.hypot(car.x - car.gtOX0, car.z - car.gtOZ0) > 6)) { car.gtPh = 'orbit'; car.gtSt = 0; car.tkPh = null; }   /* c628: 밖에서 막혔으면 6칸은 밀고 나간다 */")
rep("      if (Tr.length >= 3 && clock - (car.gtBackAt ?? -9) > 2.5) { car.gtPh = 'back';",
    "      const byHorde = (car.loadK ?? 1) < 0.5 && clock - (car.gtWallT ?? -9) > 0.6;   /* c628: 벽이 아니라 무리에 막혔다 → 물러나지 않고 바로 밀고 나간다 */\n      if (!byHorde && Tr.length >= 3 && clock - (car.gtBackAt ?? -9) > 2.5) { car.gtPh = 'back';")
pathlib.Path('c628_patch.py').write_text('C628_R = ' + repr(R) + '\n')
print(len(R))
