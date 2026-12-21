import pathlib
s = pathlib.Path('c1628.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("C.vt += (CH_TD ? 30 : 40) * 1.15 /* c1628: 보스 스킬 쿨타임 15% 느리게 */", "C.vt += CH_TD ? 30 : 40")
rep("M.tcW += CH_TC_FCD * K * 1.15 /* c1628: 출동 쿨타임 15% 느리게 */;", "M.tcW += CH_TC_FCD * K;")
rep("const T = chTbSkT(), kk = { meat: 'meat', taser: 'taser', wave: 'wave' }[P.k];", "const T = chTbSkT() * 1.15 /* c1629: 보스 스킬 쿨타임 15% 느리게 */, kk = { meat: 'meat', taser: 'taser', wave: 'wave' }[P.k];")
rep("sc += c.tcJack || c.tcHow ? 1e4 /* c1628: 건잭 · 박격포는 산성 무조건 먼저 */ : c.boss ? 40 : CH_BOMB_PT[chTier(c)]; }", "sc += c.boss ? 40 : CH_BOMB_PT[chTier(c)]; }")
rep("sc += CH_TYPEC ? 40 : 80; }", "sc += CH_TYPEC ? (tk.gbike ? CH_BOMB_PT[5] /* c1629: 건바이크 = 군인 점수 */ : 40) : 80; }")
rep("cand.push({ c: T, k: 98, d }); }", "cand.push({ c: T, k: T.gbike ? 5 /* c1629: 건바이크 = 군인 순위 */ : 98, d }); }")
rep("for (const T of chTanks) if (chGunOk(T)) cand.push({ c: T, k: 98,", "for (const T of chTanks) if (chGunOk(T)) cand.push({ c: T, k: T.gbike ? 5 : 98,")
pathlib.Path('c1629_patch.py').write_text('C1629_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
