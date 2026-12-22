import pathlib
s = pathlib.Path('c1647.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:110])
    R.append((old, new) if n == 1 else (old, new, n))
# ── c1648: 타입 C — 보스 터렛 공격력 10% 낮춤 (앞 기관포 · 지붕 터렛 · 저격 터렛) · 2차 변신 군사 로봇 → 군인만 · 3차 변신 저격수 → 군사 로봇 ──
rep("  const CH_TC_RSOL = 0.5;   /* c1643: 군수공장 출동 — 군사 로봇 자리에 군인이 대신 나올 확률 */\n", "  const CH_TC_TURK = 0.9;   /* c1648: 보스에 붙은 터렛 전부 — 공격력 배율 */\n")
rep("* 0.9 /* c1638: 타입 C 터렛 10% 더 낮춤 */;", "* 0.9 /* c1638: 타입 C 터렛 10% 더 낮춤 */ * CH_TC_TURK;")
rep("* 0.75 /* c1632: 보스 저격 터렛 데미지 25% 낮춤 */;", "* 0.75 /* c1632: 보스 저격 터렛 데미지 25% 낮춤 */ * CH_TC_TURK;")
rep("(r4 < 0.6 ? ['sniper', 'tr', 'tr', 'tr']", "(r4 < 0.6 ? ['robot', 'tr', 'tr', 'tr'] /* c1648: 저격수 → 군사 로봇 */")
rep("(Math.random() < 0.5 ? ['robot', 'tr', 'tr', 'tr', 'trbot'] :", "(Math.random() < 0.5 ? ['soldier', 'tr', 'tr', 'tr', 'trbot'] /* c1648: 군인만 */ :")
rep(" if (t === 'robot' && Math.random() < CH_TC_RSOL) t = 'soldier';   /* c1643 */", "")
rep("30% 저격수 + 훈련병 3 ·", "30% 군사 로봇 + 훈련병 3 (c1648) ·")
pathlib.Path('c1648_patch.py').write_text('C1648_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
