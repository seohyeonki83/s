import pathlib
s = pathlib.Path('c1440.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("    if (c.aimGun) { c.aimGun.updateMatrixWorld(true); const v = c.aimGun.localToWorld(new THREE.Vector3(0.77, 0, 0)); gpx = v.x; gpz = v.z; }", "    if (c.aimGun) { c.aimGun.updateMatrixWorld(true); const v = c.aimGun.localToWorld(new THREE.Vector3(0.77, 0, 0)); gpx = v.x; gpz = v.z; }\n    if (c.tbFac) { gpx = c.foot.x + ux * (c.r + 0.1); gpz = c.foot.z + uz * (c.r + 0.1); c.recoilT = -1; }   /* c1441: 공장 진압 무기 — 이펙트는 건물 앞 가장자리에서 (지붕 총구 밑이면 건물에 가려진다) · 건물은 반동으로 안 흔들린다 */\n    const Rfx = c.tbFac ? Math.max(0.5, R - c.r) : R;   /* c1441: 공장 이펙트 크기 = 진압 로봇과 같게 (맞는 범위는 가장자리부터 그대로) */")
rep("const life = 0.15, sp = R / 2 /* c955: 이펙트 거리 절반 */ / life * 1.25;", "const life = 0.15, sp = Rfx / 2 /* c955: 이펙트 거리 절반 */ / life * 1.25;")
rep("chFanAdd(gpx, gpz /* c980: 총구에서 */, a0, R / 2 /* c955", "chFanAdd(gpx, gpz /* c980: 총구에서 */, a0, Rfx / 2 /* c955")
import pathlib; pathlib.Path('c1441_patch.py').write_text('C1441_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
