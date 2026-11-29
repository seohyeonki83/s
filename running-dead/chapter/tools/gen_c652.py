import pathlib
s = pathlib.Path('c651.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c652: 적 소개 카메라 — 거리만큼만 걸리고(가까우면 짧게) 끝에 오래 멈춘 듯한 감속 꼬리를 없앤다 → 도착하자마자 확인창, 닫으면 바로 돌아옴
rep("function panCam(tx, tz, done, T) { camAnim = { fx: camOff.x, fz: camOff.y, tx, tz, t0: performance.now(), done, T: T || PAN_T }; }",
    "function panCam(tx, tz, done, T, q) { camAnim = { fx: camOff.x, fz: camOff.y, tx, tz, t0: performance.now(), done, T: T || PAN_T, q }; }")
rep("const panTut = (tx, tz, done) => panCam(tx, tz, done, PAN_T * CH_TUT_K);",
    "const panTut = (tx, tz, done) => { const d = Math.hypot(tx - camOff.x, tz - camOff.y); if (d < 0.05) { camOff.set(tx, tz); done(); return; } panCam(tx, tz, done, PAN_T * CH_TUT_K * Math.min(1, Math.max(0.35, Math.sqrt(d / 12))), true); };   /* c652: 먼 곳(12칸 이상)은 그대로 · 가까우면 그만큼 짧게 · 거의 제자리면 바로 */")
rep("e = u < 0.5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2;   // 가속 → 감속",
    "e = a.q ? (u < 0.5 ? 2 * u * u : 1 - Math.pow(-2 * u + 2, 2) / 2) : u < 0.5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2;   // 가속 → 감속 (c652: 소개 카메라는 끝 감속이 짧은 곡선 — 멈춘 듯 끄는 꼬리 없음)")
pathlib.Path('c652_patch.py').write_text('C652_R = ' + repr(R) + '\n')
print(len(R))
