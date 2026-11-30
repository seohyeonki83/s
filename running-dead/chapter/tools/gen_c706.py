import pathlib, re
s = pathlib.Path('c705.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):                              # 그 글이 든 줄 전체 (한 줄뿐이어야 한다)
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor))
    i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def subs(anchor, pairs):
    L = line(anchor); N = L
    for x, y in pairs:
        assert N.count(x) == 1, (anchor[:60], x[:80], N.count(x)); N = N.replace(x, y)
    rep(L, N)
def sub(anchor, x, y): subs(anchor, [(x, y)])
def cut(a, z):
    assert s.count(a) == 1 and s.count(z) == 1, (a[:60], s.count(a), z[:60], s.count(z))
    i = s.index(a); j = s.index(z); assert i < j; return s[i:j]


# ══ c706: 동료 획득 — 카메라가 멈추는 순간 바로 (밝힌 동료 + 글 + 그림 + 확인 버튼), 확인 누르면 바로 돌아감 ══
rep("      chMutPanned = true; panCam(o.x, o.z, () => { hiOn(b.mesh); setTimeout(() => { hiOff(); chShowMut(type); }, 1100); }); return; } }",
    "      chMutPanned = true; chMutAt = { b, P }; panTut(o.x, o.z, () => { hiOn(b.mesh, HI_T * CH_TUT_FX); chShowMut(type); }); return; } }   /* c706: 멈추자마자 동료를 밝히고 창을 바로 (1.1초 기다림 없음) */")
rep("  const chMutFoc = [];                         // c449: 동료 획득창마다 비출 동료 (덩치 · 히드라)",
    "  const chMutFoc = [];                         // c449: 동료 획득창마다 비출 동료 (덩치 · 히드라)\n  let chMutAt = null;                          // c706: 지금 비추는 동료와 그 화면 자리")
rep("    const back = chMutPanned; chMutPanned = false;\n",
    "    const back = chMutPanned, at = chMutAt; chMutPanned = false; chMutAt = null;\n")
rep("    stage.appendChild(ov);\n    tapOk(ov, '확인', () => {\n      if (ov.dataset.done) return;\n      ov.dataset.done = '1';\n      ov.style.transition = 'opacity 0.25s'; ov.style.opacity = '0';\n      setTimeout(() => { ov.remove(); if (back) panCam(0, 0, () => { acqOpen = false; paused = false; last = 0; }); else { acqOpen = false; paused = false; last = 0; } }, 260);",
    "    stage.appendChild(ov);\n"
    "    if (back && at) {   /* c706: 어둠은 동료 밝히기가 맡는다 (창 바탕은 투명) · 설명은 동료 아래로 */\n"
    "      ov.style.background = 'transparent'; ov.style.animation = 'none';\n"
    "      const [, cy] = toStage(at.P), hh = cy - toStage(tQ.copy(at.P).addScaledVector(UP, at.b.halfH || RADIUS))[1], ds = ov.querySelector('.ds');\n"
    "      ds.style.position = 'absolute'; ds.style.left = '0'; ds.style.right = '0'; ds.style.margin = '0 auto'; ds.style.top = (cy + hh + 30) + 'px';\n"
    "    }\n"
    "    tapOk(ov, '확인', () => {\n      if (ov.dataset.done) return;\n      ov.dataset.done = '1';\n"
    "      ov.remove(); if (back) { hiOff(); renderer.render(scene, camera); panTut(0, 0, () => { acqOpen = false; paused = false; last = 0; }); } else { acqOpen = false; paused = false; last = 0; }   /* c706: 확인 → 창이 바로 사라지고 카메라가 바로 돌아간다 */")
pathlib.Path('c706_patch.py').write_text('C706_R = ' + repr(R) + '\n')
print(len(R))
