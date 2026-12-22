# c1669: 타입 E — 동료 수 10단위를 처음 넘을 때 나오는 로봇 표 (타입 E만)
s = open('c1668.mjs').read(); R = []
def rep(o, n):
    global s
    assert s.count(o) == 1, (s.count(o), o[:90]); s = s.replace(o, n); R.append((o, n))
rep("at: [100, 195, 320] /* c1665:", "rb: { 2: [0, 0], 3: [0, 0], 4: [1, 1], 5: [1, 1], 6: [2, 2], 7: [2, 2], 8: [3, 3], 9: [3, 4] }, rbOn: [5, 5] /* c1669: 동료 수 10단위를 처음 넘을 때 [군사 로봇, 진압 로봇] · rbOn = 표 뒤로 10마리마다 끝없이 */, at: [100, 195, 320] /* c1665:")
rep("const d = Math.min(7 /* c1457: 60 · 70까지 (A · B 둘 다) */,", "const d = Math.min(CH_TYPEE ? Infinity /* c1669 */ : 7 /* c1457: 60 · 70까지 (A · B 둘 다) */,")
rep("else { const A = k >= 6 ? CH_TB_RB[k] : N;", "else { const A = CH_TYPEE ? CH_TEC.rb[k] || CH_TEC.rbOn /* c1669 */ : k >= 6 ? CH_TB_RB[k] : N;")
open('c1669_patch.py', 'w').write('C1669_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
