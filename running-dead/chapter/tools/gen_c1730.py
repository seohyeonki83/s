# c1730: 판 시간 옆에 지금 동료 수 (유전자 줄 아래 — 경보 느낌표를 안 가리게) · 새끼 좀비 살짝 어둡게
import io
S = io.open('c1729.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
rep("+ t + '|' + sec;   /* c1199 */", "+ t + '|' + sec + '|' + chMisAllyN() /* c1730 */;   /* c1199 */")
rep("""(sec >= 0 ? '<span style="margin-left:14px;padding:2px 9px;border-radius:9px;background:rgba(0,0,0,.45);font-weight:800;font-size:1.25em;color:#fff">⏱ ' + sec + '초</span>' : '')""",
    """'<span class="now">' + (sec >= 0 ? '⏱ ' + sec + '초<i></i>' : '') + '🧟 ' + chMisAllyN() + '</span>' /* c1730: 시간 옆에 지금 동료 수 — 모든 맵 */""")
rep("#chmis .dm{flex:none;display:flex}", "#chmis .dm{flex:none;display:flex}#chmis .r .now,#chmis .r.on>.now:last-child{position:absolute;left:0;top:59px;padding:2px 9px;border-radius:9px;background:rgba(0,0,0,.45);font-weight:800;font-size:1.25em;color:#fff;white-space:nowrap;text-decoration:none}#chmis .now i{display:inline-block;width:10px}")
rep("#chmis .r.on>span:last-child{text-decoration", "#chmis .r.on>span:nth-last-child(2){text-decoration")
rep("c.mesh.material.color.setHex(0x8cff4a);", "c.mesh.material.color.setHex(0x79dd40) /* c1730: 살짝 어둡게 (전 0x8cff4a) */;")
io.open('c1730_patch.py', 'w', encoding='utf-8').write('C1730_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
