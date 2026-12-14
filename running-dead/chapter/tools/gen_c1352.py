import pathlib
s = pathlib.Path('c1351.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
# 1. 세팅 무기 줄 — 지금 무기 등급 (등급 아이콘 + 등급 이름)
rep(": isW(k) ? chWpnI(k, 26) : `<svg viewBox=\"0 0 24 24\" width=\"26\" height=\"26\">${(CH_GEAR.find((q) => q[0] === k) || [0, 0, ''])[2]}</svg>`;",
    ": isW(k) ? chWpImg(k, chWpGr(k), 30) /* c1352: 지금 무기 등급 아이콘 */ : `<svg viewBox=\"0 0 24 24\" width=\"26\" height=\"26\">${(CH_GEAR.find((q) => q[0] === k) || [0, 0, ''])[2]}</svg>`;")
rep("<span class=\"ln\" data-li=\"${k}\">${NM(k)}${isU(k) ? ' ×' + (k === 'ally' ? 5 : 1) : ''}</span>",
    "<span class=\"ln\" data-li=\"${k}\">${isW(k) ? `<em style=\"display:block;font:900 11px/1.1 system-ui,sans-serif;font-style:normal;color:${CH_GR[chWpGr(k)].col}\">${CH_GR[chWpGr(k)].nm}</em>` /* c1352: 등급 이름 */ : ''}${NM(k)}${isU(k) ? ' ×' + (k === 'ally' ? 5 : 1) : ''}</span>")
# 2. 돋보기 — 등급 이름 없이 해금된 기능만
rep("""      return `<div style="display:flex;align-items:baseline;gap:8px;padding:3px 0"><span style="flex:none;font:800 12px/1.4 var(--font);color:${GC[i]}">${GN[i]}</span><span style="flex:1;color:#9aa6b8">${u.nm} ${L}단계</span>""",
    """      return `<div style="display:flex;align-items:baseline;gap:8px;padding:3px 0"><span style="flex:1;color:#9aa6b8">${u.nm} ${L}단계</span>""")
rep("""color:${col};margin-bottom:5px">무기 강화</div>${rows || '<div style="color:#9aa6b8">일반 · 무기 강화 없음</div>'}</div>`;""",
    """color:${col};margin-bottom:5px">해금된 기능</div>${rows || '<div style="color:#9aa6b8">없음</div>'}</div>`;   /* c1352: 등급 이름은 빼고 해금된 기능만 나열 */""")
rep("const chLimDrone = (w) => { const b = Math.floor((w - 1) / 15); if (!chLimDrT[b]) { const o = b === 0 ? 3 : 0 /* c1343: 웨이브 1 ~ 3에는 절대 드론 없음 */; chLimDrT[b] = [o + Math.floor(Math.random() * (15 - o))]; } return chLimDrT[b].includes((w - 1) % 15); };",
    "const chLimDrone = (w) => { const b = Math.floor((w - 1) / 15); if (!chLimDrT[b]) { const lo = Math.max(b * 15 + 1, b === 0 ? 4 : 1 /* c1343: 웨이브 1 ~ 3 없음 */, (chLim && chLim.w0 || 1) + 5 /* c1352: 이번 판 시작한 웨이브부터 5개 동안 드론 없음 */), hi = b * 15 + 15; chLimDrT[b] = lo > hi ? [] : [lo + Math.floor(Math.random() * (hi - lo + 1)) - 1 - b * 15]; } return chLimDrT[b].includes((w - 1) % 15); };")
import pathlib; pathlib.Path('c1352_patch.py').write_text('C1352_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
