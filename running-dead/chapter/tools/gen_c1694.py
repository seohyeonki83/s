# c1694: 창을 닫는 탭이 밑의 버튼까지 누르던 문제 — 손을 대는 순간(pointerdown)이 아니라 손을 뗄 때(click) 닫는다
import io, re
S = io.open('c1693.mjs', encoding='utf-8').read()
R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:90])
    S = S.replace(o, n); R.append((o, n))
# 합성 결과
rep("setTimeout(() => { x.onpointerdown = (e) => { e.stopPropagation(); x.remove(); done(); }; }, 450 * MGK); };",
    "x.onpointerdown = (e) => e.stopPropagation(); setTimeout(() => { x.onclick = (e) => { e.stopPropagation(); x.remove(); done(); }; }, 450 * MGK); };   /* c1694: 손을 뗄 때 닫는다 — 전엔 손을 대자마자 닫혀서 밑의 버튼까지 눌렸다 */")
# 뽑기 결과
rep("setTimeout(() => { x.onpointerdown = (e) => { e.stopPropagation(); x.remove(); gcBusy = false; const sc",
    "x.onpointerdown = (e) => e.stopPropagation(); setTimeout(() => { x.onclick /* c1694: 손을 뗄 때 닫는다 (밑의 뽑기 버튼까지 눌려 보석이 또 나갔다) */ = (e) => { e.stopPropagation(); x.remove(); gcBusy = false; const sc")
# 강화제 · 무기 설명
i = S.index("const ehInfo = (w) =>"); j = S.index("const ehZoom = (i) =>")
a = "x.onpointerdown = (e) => { e.stopPropagation(); x.remove(); }; ov.appendChild(x);"
b = "x.onpointerdown = (e) => e.stopPropagation(); x.onclick = (e) => { e.stopPropagation(); x.remove(); }; /* c1694 */ ov.appendChild(x);"
p = S.index(a, i); assert i < p < j; pre = S[S.rindex("\n", 0, p - 40) + 1:p]; print('info 앞:', pre[-160:].replace("\n", "\\n"))
q = S.index(a, j); pre2 = S[S.rindex("\n", 0, q - 40) + 1:q]; print('zoom 앞:', pre2[-160:].replace("\n", "\\n"))
rep(pre[-110:] + a, pre[-110:] + b)
q = S.index(a); pre2 = S[S.rindex("\n", 0, q - 40) + 1:q]
rep(pre2[-110:] + a, pre2[-110:] + b)
assert S.count("x.onpointerdown = (e) => { e.stopPropagation(); x.remove()") == 0
io.open('c1694_patch.py', 'w', encoding='utf-8').write('C1694_R = ' + repr(R) + '\n')
print('GEN_OK', len(R))
