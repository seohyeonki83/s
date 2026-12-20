import pathlib
s = pathlib.Path('c1536.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# ── 1. 타입 C 집 구역마다 하양 3명 고정 추가 (집 밖 · 자기 구역 배회) — 지금 3~4명(하양 · 노랑)에 더해서
rep("for (let i = 0, n = 3 + (Math.random() < 2 / 3 ? 1 : 0) /* c1535: 구역 길거리 사람 3~4명 (전 4~7) */; i < n; i++)",
    "for (let i = 0, n0 = 3 + (Math.random() < 2 / 3 ? 1 : 0) /* c1535: 구역 길거리 사람 3~4명 (전 4~7) */, n = n0 + 3 /* c1537: + 하양 3명 고정 */; i < n; i++)")
rep("put.push([x, z]); P.push({ x, z, tc: [x0, z0, x1, z1], y: Math.random() < 0.5 }); break;",
    "put.push([x, z]); P.push({ x, z, tc: [x0, z0, x1, z1], y: i < n0 && Math.random() < 0.5 /* c1537: 덧붙인 3명은 늘 하양 */ }); break;")
# ── 2. 훈련병 사거리 3분의 1 줄임
rep("c.sight *= 0.85 /* c1526: 체력 80% · 사거리 85% */", "c.sight *= 0.85 * 2 / 3 /* c1526: 체력 80% · 사거리 85% · c1537: 사거리 3분의 1 더 줄임 */")

pathlib.Path('c1537_patch.py').write_text('C1537_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
