import pathlib
s = pathlib.Path('c1607.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("* 1.2 /* c1571: 기본 체력 20% ↑ */", "* 1.2 /* c1571: 기본 체력 20% ↑ */ * 1.15 /* c1608: 보스 앞 터렛 기본 HP 15% ↑ */")
rep("* 2 * 500 / 4469 /* c1591: 기관포 장갑 500 */", "* 2 * 500 / 4469 /* c1591: 기관포 장갑 500 */ * 1.15 /* c1608: 장갑 HP 15% ↑ */")
rep("items.filter((it) => CH_WPN5.includes(it.kind)).length >= SLOT_A.length;   /* c1607: 무기 칸 최대까지 다 들었으면 무기는 그만 */", "items.filter((it) => CH_WPN5.includes(it.kind)).length >= SLOT_A.length && !items.some((it) => it.kind === k);   /* c1607 · c1608: 무기 칸이 다 차면 새 무기만 그만 (가진 무기 강화 · 장비는 그대로 — 강화가 끝까지 찬 것은 원래대로 빠진다) */")
rep("* 7000 / 10065.288258667504 * 2 / 3 * 0.8 * 0.7 /* c1564: 30% ↓ */", "* 7000 / 10065.288258667504 * 2 / 3 * 0.8 * 0.7 /* c1564: 30% ↓ */ * 1.05 /* c1608: 보스 본체 HP 5% ↑ */")
rep("chTcBigHp() * 0.85 /* c1598: 곡사포 HP 15% ↓ */", "chTcBigHp() * 0.85 /* c1598: 곡사포 HP 15% ↓ */ * 1.15 /* c1608: 박격포 본체 HP 15% ↑ */")
pathlib.Path('c1608_patch.py').write_text('C1608_R = ' + repr(R) + '\n')
print('GEN_OK', len(R))
