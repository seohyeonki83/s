import pathlib
s = pathlib.Path('c1486.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# 타입 B
rep(" * 0.85 /* c1486: 지금에서 15% 더 ↓ */;", ";   /* c1487: c1486의 15% 더 깎기 되돌림 */")
rep("if (CHAPTER && (ex * ux + ez * uz) / e >= SG_KB_CS && e <= R * 0.6 * (c.tbFac ? 1.5 : 1)", "if (CHAPTER && !c.tbFac /* c1487: 공장 진압 무기 — 넉백 없음 (피해만) */ && (ex * ux + ez * uz) / e >= SG_KB_CS && e <= R * 0.6 * (c.tbFac ? 1.5 : 1)")
rep("const CH_TB_MK_T = 10 /*", "const CH_TB_MK_T = 10 * 1.15 /* c1487: 공장 출동 15% 느리게 */ /*")
rep("const CH_TB_COREK = 24;", "const CH_TB_COREK = 24 * 0.95 /* c1487: 핵 체력 5% ↓ (난이도 전부) */;")
rep("b.hp = b.maxHp = MY_DAMAGE * 9.5 * chObjK() * 3 * 2 /* c1422: 공장 체력 2배 */;", "b.hp = b.maxHp = MY_DAMAGE * 9.5 * chObjK() * 3 * 2 /* c1422: 공장 체력 2배 */ * 0.95 /* c1487: 5% ↓ */;")
pathlib.Path('c1487_patch.py').write_text('C1487_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
