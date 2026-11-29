import pathlib
s = pathlib.Path('c636.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c637: 무기 강화 한도 — 처음 1단계, 무기 해금 1~8단계는 +1씩 (2~9), 마지막 +1은 9·10단계 두 포인트를 다 찍어야 (10). 최대 10
rep("const chWpnMax = () => Math.min(13, 3 + chTrait('wpn'));", "const chWpnMax = () => { const L = chTrait('wpn'); return 1 + Math.min(8, L) + (L >= 10 ? 1 : 0); };   /* c637: 처음 1 · 해금 1~8단계 +1씩 · 9·10단계 둘 다 찍어야 마지막 +1 (최대 10) */")
rep("{ k: 'wpn', ic: '🔓', nm: '무기 해금', fx: (L) => `무기 강화 한도 ${3 + L}단계` },",
    "{ k: 'wpn', ic: '🔓', nm: '무기 해금', fx: (L) => `무기 강화 한도 ${1 + Math.min(8, L) + (L >= 10 ? 1 : 0)}단계` + (L === 9 ? ' (다음 단계에서 10단계 해금)' : '') },")
i = s.index("      wpn: '판 안에서 무기"); j = s.index("\n", i)
rep(s[i:j], "      wpn: '판 안에서 무기(테이저 · 현금 · 자폭 스위치 · 변이 주사 · 각성 주사)를 강화할 수 있는 한도가 늘어납니다. 처음 한도는 1단계이고, 1~8단계는 단계마다 1씩 늘어 9단계까지 강화합니다. 마지막 10단계 한도는 9단계와 10단계를 둘 다 찍어야 열립니다. 장비는 이 특성과 상관없이 10단계까지입니다.',")
# c637: 스테이지 1 보통 서브 미션 — 보물상자 15개 부수기 · 동료 100마리 모으기
rep("chMisChest = (n, d) => n === 1 && d === 'e' ? 10 : 0, chMisAlly = (n, d) => n === 1 && d === 'e' ? 30 : CH_MIS_T[d][1];",
    "chMisChest = (n, d) => n === 1 && d === 'e' ? 10 : n === 1 && d === 'n' ? 15 : 0, chMisAlly = (n, d) => n === 1 && d === 'e' ? 30 : n === 1 && d === 'n' ? 100 : CH_MIS_T[d][1];   /* c637: 1-보통 */")
pathlib.Path('c637_patch.py').write_text('C637_R = ' + repr(R) + '\n')
print(len(R))
