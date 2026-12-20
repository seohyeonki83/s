import pathlib
s = pathlib.Path('c1568.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# 중간 보스 1마리 · 출동 쿨타임 30% 줄임
rep(".sort((a, b) => b[0] - a[0]).slice(0, 2).map((e) => e[1]);\n    if (A.length < 2) {", ".sort((a, b) => b[0] - a[0]).slice(0, 1).map((e) => e[1]) /* c1569: 다시 1마리 */;\n    if (A.length < 1) {")
rep("/ L.length * 0.8 /* c1553: 출동 20% 빠르게 */", "/ L.length * 0.8 /* c1553: 출동 20% 빠르게 */ * 0.7 /* c1569: 쿨타임 30% 줄임 */")
# 박격포 탄 — A: 땅 위 직선 등속 · B: 화면 위쪽(카메라 각도대로 기운 방향)으로 솟았다 떨어짐 → 카메라 거리가 그대로라 크기 조절 없음
rep("P = (w, o) => o.set(S.sx + (S.x - S.sx) * w, S.my + (0.4 - S.my) * w + H * 4 * w * (1 - w), S.sz + (S.z - S.sz) * w);", "P = (w, o) => { const h = H * 4 * w * (1 - w); return o.set(S.sx + (S.x - S.sx) * w, S.my + (0.4 - S.my) * w + UP.y * h, S.sz + (S.z - S.sz) * w + UP.z * h); } /* c1569: A = 땅 위 직선 등속 · B = 화면 위쪽(수직에서 40° 기운 카메라 방향)으로 솟았다 떨어진다 */;")
rep("chTcV1.set(g.position.x, 0, g.position.z); g.scale.setScalar(CH_TC_HW_SK * camera.position.distanceTo(g.position) / camera.position.distanceTo(chTcV1)) /* c1568: 높이와 상관없이 화면에서 같은 크기 (전: 꼭대기에서 1.3배 + 원근) */;", "g.scale.setScalar(CH_TC_HW_SK) /* c1569: 크기 조절 없음 (B가 카메라 방향과 직각이라 거리가 그대로) */;")
pathlib.Path('c1569_patch.py').write_text('C1569_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
