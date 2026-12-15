import pathlib
s = pathlib.Path('c1378.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
# c1379: 한계 도전 세팅 — 일반 동료 한 칸 = 5마리 → 3마리 (비용 1 · 1 · 2 · 2 · 3 …은 그대로 · 한계 도전 · 한계 도전 2 공통)
rep(r'''const chLimMax = (k) => CH_LIM_W.includes(k) ? 9 /* 얻기 + 강화 8 */''',
    r'''const CH_LIM_AN = 3;   /* c1379: 일반 동료 한 칸 = 3마리 (전 5마리) — 세팅 창 표시와 판 시작이 같이 쓴다 */
    const chLimMax = (k) => CH_LIM_W.includes(k) ? 9 /* 얻기 + 강화 8 */''')
rep(r"""font-family="system-ui">5</text>'""", r"""font-family="system-ui">' + CH_LIM_AN + '</text>'""")
rep(r"""(n ? `${n * 5}마리 데리고 시작` : '5마리씩')""", r"""(n ? `${n * CH_LIM_AN}마리 데리고 시작` : CH_LIM_AN + '마리씩')""")
rep(r"""' ×' + (k === 'ally' ? 5 : 1)""", r"""' ×' + (k === 'ally' ? CH_LIM_AN : 1)""")
rep(r"""<span class="v">${k === 'ally' ? n * 5 : n}</span>""", r"""<span class="v">${k === 'ally' ? n * CH_LIM_AN : n}</span>""")
rep(r"""ally: '일반 동료 좀비 5마리를 데리고 시작합니다.'""", r"""ally: '일반 동료 좀비 ' + CH_LIM_AN + '마리를 데리고 시작합니다.'""")
rep(r"""for (let i = 0; i < 5 * (S.ally || 0); i++) put(null);""", r"""for (let i = 0; i < CH_LIM_AN * (S.ally || 0); i++) put(null);   /* c1379: 한 칸 3마리 (전 5) */""")
import pathlib; pathlib.Path('c1379_patch.py').write_text('C1379_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
