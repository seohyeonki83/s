import pathlib
s = pathlib.Path('c1376.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
# c1377: 한계 도전 2 — 속도 버튼 둘레에 원형 게이지 (다음 웨이브까지)
rep(r'''justify-content:center;margin-bottom:4px;font:900 10.5px/1 system-ui;color:#fff;text-shadow:0 1px 3px rgba(0,0,0,.95);white-space:nowrap">속도/보상</div><button aria-label="속도/보상 ×${n}" style="margin:0 auto;width:51px;height:51px;''',
    r'''justify-content:center;margin-bottom:9px;font:900 10.5px/1 system-ui;color:#fff;text-shadow:0 1px 3px rgba(0,0,0,.95);white-space:nowrap">속도/보상</div><button aria-label="속도/보상 ×${n}" style="position:relative;margin:0 auto;width:51px;height:51px;''')
rep(r'''touch-action:manipulation"><span class="mx" style="display:inline-block;font:900 21px/1 system-ui;color:#3a1a00">×${n}</span></button>`;''',
    r'''touch-action:manipulation"><svg viewBox="0 0 62 62" width="62" height="62" style="position:absolute;left:-5.5px;top:-5.5px;overflow:visible"><circle cx="31" cy="31" r="28.25" fill="none" stroke="rgba(12,16,22,.78)" stroke-width="5.5"/><circle class="rp" cx="31" cy="31" r="28.25" fill="none" stroke="${full ? '#b9b9b9' : '#fff'}" stroke-width="3.5" stroke-dasharray="177.5 177.5" stroke-dashoffset="177.5" transform="rotate(-90 31 31)"/></svg><span class="mx" style="display:inline-block;font:900 21px/1 system-ui;color:#3a1a00">×${n}</span></button>`; CT._rp = CT.querySelector('.rp');   /* c1377: 버튼을 감싸는 원형 게이지 (어두운 바탕 고리 + 흰 진행 고리) */''')
rep(r'''BW = 58, BH = 66; let y = (jr.height ? jr.top : sr.bottom - 180) - sr.top - 88 - BH / 2; const x0 = sr.width - 16 - BW;   // 기존 [다음 웨이브] 버튼과 똑같은 자리 (오른쪽 끝 · 가운데가 조이스틱 윗줄보다 88px 위)''',
    r'''BW = 58, BH = 76 /* c1377: 글자 10.5 + 틈 9 + 버튼 51 + 아래로 나온 게이지 5.5 */; let y = (jr.height ? jr.top : sr.bottom - 180) - sr.top - 88 - 33 - 5; const x0 = sr.width - 16 - BW;   // 버튼은 기존 [다음 웨이브] 버튼과 똑같은 자리 (오른쪽 끝) — c1377: 둘레 게이지가 생긴 만큼 위 글자만 5px 올린다''')
rep(r'''    const ws = Object.keys(chLim.lock).map(Number).filter((w) => chLim.av[w]).sort((a, b) => a - b), f = (chLim.sp - 1) / 2;''',
    r'''    { const rp = CT._rp, pv = Math.round(Math.max(0, Math.min(1, 1 - chLim.cd / CH_LIM_WAIT)) * 355); if (rp && rp._p !== pv) { rp._p = pv; rp.setAttribute('stroke-dashoffset', (177.5 - pv / 2).toFixed(1)); } }   /* c1377: 다음 웨이브까지 게이지 — 위에서 시계 방향으로 차오르고 다 차면 웨이브가 온다 (속도만큼 빨리 찬다 · 10개가 겹치면 멈춘다) */
    const ws = Object.keys(chLim.lock).map(Number).filter((w) => chLim.av[w]).sort((a, b) => a - b), f = (chLim.sp - 1) / 2;''')
import pathlib; pathlib.Path('c1377_patch.py').write_text('C1377_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
