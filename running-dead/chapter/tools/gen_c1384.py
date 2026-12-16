import pathlib
s = pathlib.Path('c1383.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
# c1384: 획득 · 강화 창이 열린 채로 게임이 흘러가던 버그 — 다른 창(경보 단계 · 서브 미션 달성 · 큰 지도 · 결과)이 멈춘 사이 겹쳐 뜨고, 먼저 뜬 창을 닫으면 정지가 풀렸다
rep(r"""    if (!paused && !(CH_LIM && chLdxWait) /* c1335""",
    r"""    if (!paused && !chHoldAny() /* c1384: 멈추는 창이 하나라도 떠 있으면 판이 안 돈다 (정지 깃발을 누가 풀어도) */ && !(CH_LIM && chLdxWait) /* c1335""")
rep(r"""  function frame(now) {
    const dt = last ?""",
    r"""  const chHoldExt = () => (mmBig && mmPaused) || !!document.getElementById('alp') || !!document.getElementById('misx');   /* c1384: 줄 밖에서 게임을 멈추는 창 — 큰 지도 · 경보 단계 · 서브 미션 달성 */
  const chHoldAny = () => acqOpen || lvOpen || !!menuOv || chRunOver || chHoldExt();
  function frame(now) {
    const dt = last ?""")
rep(r"""    if (ai >= 0 && !acqOpen && !lvOpen && !tutOpen && !menuOv && !victoryOn && goalShown) {""",
    r"""    const ext = chHoldExt() || chRunOver;   /* c1384: 다른 창이 멈춰 둔 동안엔 획득 · 강화 창을 겹쳐 띄우지 않는다 (닫힌 뒤에 뜬다) */
    if (ai >= 0 && !ext && !acqOpen && !lvOpen && !tutOpen && !menuOv && !victoryOn && goalShown) {""")
rep(r"""    const busy = acqOpen || starAnim || lvOpen || rankAnim || squadAnim || tutOpen, now = performance.now();""",
    r"""    const busy = acqOpen || starAnim || lvOpen || rankAnim || squadAnim || tutOpen || ext, now = performance.now();""")
import pathlib; pathlib.Path('c1384_patch.py').write_text('C1384_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
