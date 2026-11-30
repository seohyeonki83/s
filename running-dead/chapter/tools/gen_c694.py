import pathlib
s = pathlib.Path('c693.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, (a[:90], s.count(a)); R.append((a, b))
# c694: 특성 '무기 해금' — 설명 밑에 무기 5종 아이콘을 나란히, 그 밑에 판 안 강화 단계
rep("wpn: { ds: '다섯 종의 무기를 한 단계 더 강화시킬 수 있습니다.'", "wpn: { ds: '5종류의 무기를 한 단계 더 강화시킬 수 있습니다.'")
rep("const de = D.k === 'wpn' ? chWpnStars(L, mx) :", "const de = D.k === 'wpn' ? `<div class=\"wi\">${['cash', 'taser', 'bomb', 'awaken', 'mutate'].map((k) => `<span>${chWpnI(k, 30)}</span>`).join('')}</div>` + chWpnStars(L, mx) :")
a = "#outg .gof .go:disabled{box-shadow:0 4px 0 #20262f,0 8px 18px rgba(0,0,0,.55)}"
rep(a, a + "#outg .tr2 .wi{display:flex;gap:8px;margin:12px 0 2px}#outg .tr2 .wi span{width:46px;height:46px;border-radius:12px;background:#1e2530;border:1px solid #2a3442;display:flex;align-items:center;justify-content:center}")
pathlib.Path('c694_patch.py').write_text('C694_R = ' + repr(R) + '\n'); print(len(R))
