import pathlib
s = pathlib.Path('c1110.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a, s.count(a))
    R.append((a, b))
rep("{ id: 'bomb_dur', nm: '산성 지속' }", "{ id: 'bomb_dur', nm: '쿨타임' /* c1111: 산성 지속 ↔ 쿨타임 자리 바꿈 (id는 그대로 — 저장 호환) */ }")
rep("bomb: [{ ds: '산성이 더 오래갑니다.', v: (L) => `산성 +${chEuF(0.6 * L)}초` },", "bomb: [{ ds: '쿨타임이 줄어듭니다.', v: (L) => `쿨타임 -${chEuF(2 * L)}%` },   /* c1111 */")
rep("(CHAPTER ? 1 - 0.02 * Math.min(10, lvW('bomb')) : 1)", "(CHAPTER ? 1 - 0.02 * chEu('bomb_dur') /* c1111: 쿨타임은 아웃게임 강화로 (10단계 -20%) */ : 1)")
rep("4 + 0.6 * chEu('bomb_dur') /* c920: 4초 · c844: 3초 + 0~6초 */", "4 + 0.6 * Math.min(10, lvW('bomb')) /* c1111: 산성 지속은 판 안 강화로 (4초 → 8단계 10초) */ /* c920: 4초 · c844: 3초 + 0~6초 */")
rep("const chGooSz = () => CHAPTER && !chEu('bomb_dur') ? 0.5 : 1;", "const chGooSz = () => CHAPTER && !lv('bomb') ? 0.5 : 1;   /* c1111: 판 안에서 한 번 강화하면 원래 크기 */")
rep("chTrait('bomb'))}칸${n ? ` · 쿨타임 -${2 * Math.min(10, n)}%` : ''}`,", "chTrait('bomb'))}칸 · 산성 ${chEuF(4 + 0.6 * Math.min(10, n))}초`,   /* c1111 */")
rep("chTrait('bomb'))}칸${n ? ` · 쿨타임 -${2 * Math.min(10, n)}%` : ''}`],", "chTrait('bomb'))}칸 · 산성 ${chEuF(4 + 0.6 * Math.min(10, n))}초`],   /* c1111 */")
rep("R.push(['산성', s(4 + 0.6 * E('bomb_dur'))]);", "R.push(['산성', s(4 + 0.6 * Math.min(10, lvW('bomb')))]);   /* c1111 */")
pathlib.Path('c1111_patch.py').write_text('C1111_R = ' + repr(R) + '\n'); print('GEN_OK')
