import pathlib
s = pathlib.Path('c1625.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# c1626: 군수공장 변신해도 부서진 앞 기관포는 다시 안 생긴다 (c1610 되돌림 — 터지면 끝)
L = [l for l in s.split('\n') if 'c1610: 변신하면 부서진 앞 기관포가 새로 생긴다' in l]
assert len(L) == 1
rep(L[0] + '\n', '')
# c1626: 보스(군수공장)에 달린 터렛 (앞 기관포 · 지붕 터렛) 공격력 10% 낮춤
rep("dmg *= 0.85 * 1.1 /* c1601: 10% 올림 */ * 1.2 /* c1612: 20% 더 */;", "dmg *= 0.85 * 1.1 /* c1601: 10% 올림 */ * 1.2 /* c1612: 20% 더 */ * 0.9 /* c1626: 10% 낮춤 */;")
# c1626: 타입 C 훈련병 공격력 10% 낮춤 (훈련 로봇은 그대로)
rep("* (a.tcU === 'trbot' ? 1.15 : 1) /* c1614: 훈련 로봇 공격력 15% 올림 (체력 그대로) */;", "* (a.tcU === 'trbot' ? 1.15 : 1) /* c1614: 훈련 로봇 공격력 15% 올림 (체력 그대로) */ * (a.tcU === 'tr' ? 0.9 : 1) /* c1626: 훈련병 10% 낮춤 */;")
pathlib.Path('c1626_patch.py').write_text('C1626_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
