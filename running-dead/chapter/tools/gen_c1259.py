import pathlib
s = pathlib.Path('c1258.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
# 쫓기를 경계 · 쉬기 · 순찰보다 먼저
rep("    wantV.set(0, 0);\n    if (c.state === 'alert') {",
    "    wantV.set(0, 0);\n    if (CHAPTER && c.mopHunt && isZombie(me) && c.state !== 'super') {   /* c1259: 잔당 — 경계 · 쉬기 · 순찰 · 지키기보다 먼저 나에게로 (싸움 · 유혹 · 혼란은 위에서 따로) */\n      if (c.state !== 'normal') c.state = 'normal'; toward(c, me.foot.x, me.foot.z, copSpeed(c));\n    } else if (c.state === 'alert') {")
# 대상: 해골 적 + 보스가 죽은 뒤엔 짝 스폰 경찰 · 진압 로봇(dz)도
rep("if (b.kind === 'citizen' && (b.cvy || ((b.tkU || b.disp) && !alive))) { b.mopHunt = true; b.recall = false; b.sleep = false; b.master = null; b.noMaster = true; }",
    "if (b.kind === 'citizen' && !b.mad && (b.cvy || ((b.tkU || b.disp || b.dz) && !alive))) { b.mopHunt = true; b.recall = false; b.sleep = false; b.met = true; b.master = null; b.noMaster = true; b.post = null; b.guardOf = null; b.station = false; b.calls.length = 0; b.heading = null; }   /* c1259: 짝 스폰(dz) · 순찰 · 지키기 경찰도 */")
rep("function chCanSleep(b) {", "function chCanSleep(b) { if (b.mopHunt) return false;   /* c1259: 잔당은 안 잔다 */")
pathlib.Path('c1259_patch.py').write_text('C1259_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
