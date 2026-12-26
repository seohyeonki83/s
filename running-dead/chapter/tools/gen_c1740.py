# c1740: 자동차 테스트 버튼 2개 — 1 = 원근 있음 (원래 카메라) · 2 = 원근 없음 (c1738 카메라). 맵은 같다
import io, re
S = io.open('c1739.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
rep("  let CH_CT = false;", "  let CH_CT = false, CH_CT_P = false;   /* c1740: CH_CT_P = 원근 있음 */")
b = re.search(r'<button data-ct="1" style="[^"]*">자동차 테스트</button>', S).group(0)
st = re.search(r'style="([^"]*)"', b).group(1).replace('position:absolute;left:122px;top:6px;z-index:4;height:44px;padding:0 14px', 'height:37px;padding:0 10px').replace('900 14px', '900 13px')
rep(b, '<div style="position:absolute;left:122px;top:6px;z-index:4;display:flex;flex-direction:column;gap:5px">${[[1, \'있음\'], [2, \'없음\']].map(([k, t]) => `<button data-ct="${k}" style="' + st + '">자동차 테스트 · 원근 ${t}</button>`).join(\'\')}</div>')
rep("CH_LIM = true; CH_CT = true;", "CH_LIM = true; CH_CT = true; CH_CT_P = b.dataset.ct === '1'; /* c1740 */")
rep("""<div class="v">자동차 테스트</div></div>' /* c1733 */""", """<div class="v">자동차 테스트 · 원근 ' + (CH_CT_P ? '있음' : '없음') + '</div></div>' /* c1733 */""")
rep("v.textContent = '자동차 테스트';", "v.textContent = '자동차 테스트 · 원근 ' + (CH_CT_P ? '있음' : '없음');")
rep("CH_CT ? chCtCam() /* c1738 */", "CH_CT && !CH_CT_P ? chCtCam() /* c1738 */")
io.open('c1740_patch.py', 'w', encoding='utf-8').write('C1740_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
