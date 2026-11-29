import pathlib
s = pathlib.Path('c623.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c624: 처음 만난 적 소개 연출 2배 빠르게 — 카메라가 가는 시간 · 돌아오는 시간 0.8 → 0.4초, 어두워지는 시간 0.25 → 0.125초, 이름이 튀어나오는 시간 0.35 → 0.175초
#   (변이 좀비 소개 등 다른 연출의 카메라 이동은 그대로)
rep("  function panCam(tx, tz, done) { camAnim = { fx: camOff.x, fz: camOff.y, tx, tz, t0: performance.now(), done }; }",
    "  function panCam(tx, tz, done, T) { camAnim = { fx: camOff.x, fz: camOff.y, tx, tz, t0: performance.now(), done, T: T || PAN_T }; }\n  const CH_TUT_K = 0.5;   /* c624: 적 소개 연출에 걸리는 시간 배율 (0.5 = 2배 빠르게) */\n  const panTut = (tx, tz, done) => panCam(tx, tz, done, PAN_T * CH_TUT_K);\n  { const st = document.createElement('style'); st.textContent = '#stage.hiDim.hiFast > :not(#view):not(#tut) { transition-duration: ' + 0.25 * CH_TUT_K + 's !important; } #stage #tut .nm { animation-duration: ' + 0.35 * CH_TUT_K + 's !important; }'; document.head.appendChild(st); }")
rep("const a = camAnim, u = Math.min(1, (now - a.t0) / 1000 / PAN_T),", "const a = camAnim, u = Math.min(1, (now - a.t0) / 1000 / (a.T || PAN_T)),")
rep("    panCam(o.x, o.z, () => {   // 발견한 게 화면 중앙", "    panTut(o.x, o.z, () => {   // 발견한 게 화면 중앙")
rep("        panCam(0, 0, () => { tutOpen = false; paused = false; last = 0; });", "        panTut(0, 0, () => { tutOpen = false; paused = false; last = 0; });")
rep("  let hiSaved = [], hiT0 = 0, hiAnim = false;", "  let hiSaved = [], hiT0 = 0, hiAnim = false, hiDur = HI_T;")
rep("  function hiOn(obj) {\n", "  function hiOn(obj, T) {\n")
rep("    hiT0 = performance.now(); hiAnim = true;\n", "    hiT0 = performance.now(); hiDur = T || HI_T; stage.classList.toggle('hiFast', !!T); hiAnim = true;\n")
rep("    const u = Math.min(1, (now - hiT0) / 1000 / HI_T);", "    const u = Math.min(1, (now - hiT0) / 1000 / hiDur);")
rep("    stage.classList.remove('hiDim');\n", "    stage.classList.remove('hiDim'); stage.classList.remove('hiFast');\n")
rep("      hiOn(S ? S.bang : b ? b.mesh : null);\n", "      hiOn(S ? S.bang : b ? b.mesh : null, HI_T * CH_TUT_K);\n")
pathlib.Path('c624_patch.py').write_text('C624_R = ' + repr(R) + '\n')
print(len(R))
