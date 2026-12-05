import pathlib, re
s = pathlib.Path('c1070.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor))
    i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def subs(anchor, pairs):
    L = line(anchor); N = L
    for x, y in pairs:
        assert N.count(x) == 1, (anchor[:60], x[:80], N.count(x)); N = N.replace(x, y)
    rep(L, N)
def sub(anchor, x, y): subs(anchor, [(x, y)])

# c1071: 출동 경찰차 — 내가 건물 안이라 문 앞에 닿으면 기다리지 않고 바로 내린다 · 목적지 10칸 안에서 막혀 1.5초 넘게 못 가면 (빼 주기 순간이동 대신) 그 자리에서 내린다
rep("          else if (k < 0 && d < 1.5) carSteer(car, 0, 0, CAR_BRAKE * dt);   // 주인공이 건물 안이라 문 앞까지 왔다 → 문 앞에서 기다린다 (내리지는 않는다)",
    "          else if (k < 0 && d < 1.5) { if (CHAPTER) { car.state = 'brake'; car.brakeT = 0; } else carSteer(car, 0, 0, CAR_BRAKE * dt); }   // 주인공이 건물 안이라 문 앞까지 왔다 → c1071: 챕터는 바로 내린다 (전엔 문 앞에서 기다리기만 했다)")
rep("        const goal = zombie ? null : carGoal(car);",
    "        const goal = zombie ? null : carGoal(car);\n        if (CHAPTER && !car.tank && goal) { if (Math.hypot(car.vx, car.vz) < 0.35 && Math.hypot(goal[0] - car.x, goal[1] - car.z) < 10) car.st71 = (car.st71 || 0) + dt; else car.st71 = 0; if (car.st71 > 1.5) { car.st71 = 0; car.state = 'brake'; car.brakeT = 0; } }   // c1071: 목적지 가까이(10칸 안)에서 막혀 못 가면 순간이동(빼 주기) 대신 그 자리에서 내린다")

pathlib.Path('c1071_patch.py').write_text('C1071_R = ' + repr(R) + '\n')
print(len(R))
