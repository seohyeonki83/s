import pathlib
s = pathlib.Path('c1200.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# ── 군사 로봇 출동: 10마리 출동은 없앤다. 20마리 처음 되면 2대 · 30마리부터 루프 (처음 2대 · 그 뒤 23초 (40마리 이상 18초)마다 1대)는 그대로.
#    세는 수는 지금 나와 같이 있는 동료 (chMisAllyN — 죽인 수가 아님)
rep("  let chRbT = 0, chRbOn = false, chRb10 = false, chRb20 = false, chDieN = 0",
    "  let chRbT = 0, chRbOn = false, chRb20 = false /* c1201: chRb10 (10마리 출동) 없앰 */, chDieN = 0")
rep("  function chRoboDisp(dt) {                   // c1169: 동료 30마리 이상이면 군사 로봇 1대 출동 — 30마리 되는 순간 바로 · 그 뒤 25초마다 · 30 아래면 쿨타임 멈춤 (보통 · 어려움)\n",
    "  function chRoboDisp(dt) {                   /* c1201: 지금 같이 있는 동료 수로 — 20마리 처음 되면 2대 · 30마리 처음 되면 2대 · 그 뒤 23초 (40마리 이상 18초)마다 1대 · 30 아래면 쿨타임 멈춤 (쉬움 · 보통 · 어려움). 10마리 출동은 없앰 */   // c1169\n")
rep("    if (an >= 10 && !chRb10) { chRb10 = true; chRoboOut(1); }   // c1181: 10마리 처음 모이면 1대\n", "")
rep("chRbT = 0; chRbOn = false; chRb10 = false; chRb20 = false; chDieN = 0;", "chRbT = 0; chRbOn = false; chRb20 = false; chDieN = 0;")
assert s.count('chRb10') == 4, s.count('chRb10')   # 선언 1 · 출동 줄 2 · 초기화 1 — 다 없어져야 한다

pathlib.Path('c1201_patch.py').write_text('C1201_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
