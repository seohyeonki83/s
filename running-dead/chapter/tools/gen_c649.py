import pathlib
s = pathlib.Path('c648.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c649: 무기 강화 한도 — 처음 2단계. 해금 1~6단계 +1씩 (3~8) · 9단계 별은 해금 7·8단계 둘 다 · 10단계 별은 해금 9·10단계 둘 다
F = "2 + Math.min(6, L) + (L >= 8 ? 1 : 0) + (L >= 10 ? 1 : 0)"
rep("const chWpnMax = () => { const L = chTrait('wpn'); return 1 + Math.min(8, L) + (L >= 10 ? 1 : 0); };", "const chWpnMax = () => { const L = chTrait('wpn'); return " + F + "; };   /* c649 */")
rep("fx: (L) => `무기 강화 한도 ${1 + Math.min(8, L) + (L >= 10 ? 1 : 0)}단계` + (L === 9 ? ' (다음 단계에서 10단계 해금)' : '') },",
    "fx: (L) => `무기 강화 한도 ${" + F + "}단계` + (L === 7 ? ' (다음 단계에서 9단계 해금)' : L === 9 ? ' (다음 단계에서 10단계 해금)' : '') },")
rep("const chWpnCap = (L) => 1 + Math.min(8, L) + (L >= 10 ? 1 : 0);", "const chWpnCap = (L) => " + F + ";")
i = s.index("      wpn: '판 안에서 무기"); j = s.index("\n", i)
rep(s[i:j], "      wpn: '판 안에서 무기(테이저 · 현금 · 자폭 스위치 · 변이 주사 · 각성 주사)를 강화할 수 있는 한도가 늘어납니다. 처음 한도는 2단계이고, 1~6단계는 단계마다 1씩 늘어 8단계까지 강화합니다. 9단계 한도는 7·8단계를 둘 다, 10단계 한도는 9·10단계를 둘 다 찍어야 열립니다. 장비는 이 특성과 상관없이 10단계까지입니다.',")
pathlib.Path('c649_patch.py').write_text('C649_R = ' + repr(R) + '\n')
print(len(R))
