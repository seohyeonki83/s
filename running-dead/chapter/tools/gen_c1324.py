import pathlib
s = pathlib.Path('c1323.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
# ── c1324: 한계 도전 — 세팅 줄은 이름 한 줄 (설명 없음, 동료는 '이름 ×수'), 웨이브 버튼은 작은 동그라미 (남은 초 · 보석 두 줄, 출동 목록 없음) ──
rep('<span class="ln" data-li="${k}">${NM(k)}<small>${ST(k, n)}</small></span>', '<span class="ln" data-li="${k}">${NM(k)}${isU(k) ? \' ×\' + (k === \'ally\' ? 5 : 1) : \'\'}</span>')
rep("const NM = (k) => k === 'ally' ? '동료 좀비'", "const NM = (k) => k === 'ally' ? '일반 동료'")
rep("#outg .lmo .ln{flex:1;min-width:0;display:flex;flex-direction:column;gap:2px;white-space:nowrap;overflow:hidden}", "#outg .lmo .ln{flex:1;min-width:0;display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}")
_i = s.index('    const C = CH_LIM_ORD.filter'); _j = s.index('\n  }\n', _i)
rep(s[_i:_j], r'''    chLimB.innerHTML = `<button style="width:64px;height:64px;padding:0;border:0;border-radius:50%;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;background:radial-gradient(circle at 50% 35%,#ffc56b,#f07b12 70%);box-shadow:0 3px 0 #8a4205,0 5px 12px rgba(0,0,0,.5),inset 0 0 0 2px rgba(255,255,255,.35);touch-action:manipulation">` +
      `<span style="font:900 15px/1 system-ui;color:#3a1a00">${sec}초</span><span class="rw" style="display:flex;align-items:center;gap:2px;font:900 15px/1 system-ui;color:#fff;text-shadow:0 1px 2px rgba(0,0,0,.6)">${CH_GEM_I(15)}${n}</span></button>`;   /* c1324: 작은 동그라미 — 남은 초 · 보상 (출동 목록 없음) */''')
import pathlib
pathlib.Path('c1324_patch.py').write_text('C1324_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
