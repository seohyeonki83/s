# c1703: 동료 획득 연출 — 화면 버튼 어둡게 하는 효과가 획득 창에는 안 걸린다 · 진짜 덩치 · 히드라가 어둠 위에 보인다 (덮던 그림은 숨김)
import io
S = io.open('c1702.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
rep("#stage.hiDim > :not(#view):not(#tut) { filter: brightness(0.4) !important; }'", "#stage.hiDim > :not(#view):not(#tut):not(#acq) { filter: brightness(0.4) !important; } #stage.hiDim > #acq { filter: none !important; }'")
rep("panTut(o.x, o.z, () => { hiOn(b.mesh, HI_T * CH_TUT_FX); chShowMut(type); }); return; } }", "panTut(o.x, o.z, () => { b.mesh.position.copy(b.foot).addScaledVector(UP, b.halfH || RADIUS); /* c1703 */ hiOn(b.mesh, HI_T * CH_TUT_FX); chShowMut(type); }); return; } }")
rep("ds.style.top = (cy + hh + 30) + 'px';\n", """ds.style.top = (cy + hh + 66) + 'px';
      const nm = ov.querySelector('.t'); ov.querySelector('.big').style.visibility = 'hidden'; nm.style.position = 'absolute'; nm.style.left = nm.style.right = '0'; nm.style.margin = '0'; nm.style.textAlign = 'center'; nm.style.top = (cy + hh + 18) + 'px';   /* c1703: 진짜 동료가 보이니 덮는 그림은 숨긴다 · 이름 → 설명 순서로 그 아래 */
""")
io.open('c1703_patch.py', 'w', encoding='utf-8').write('C1703_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
