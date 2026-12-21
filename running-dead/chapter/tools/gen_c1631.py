import pathlib
s = pathlib.Path('c1630.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("for (let i = C.sh2.length - 1; i >= 0; i--) if (chTcHwFly(C.sh2[i], dt)) C.sh2.splice(i, 1);",
    "for (let i = C.sh2.length - 1; i >= 0; i--) { const S = C.sh2[i], o = S.c; if (!(o && o.kind === 'citizen' && o.hp > 0 && bodies.includes(o))) { scene.remove(S.ret); if (S.shell) scene.remove(S.shell); C.sh2.splice(i, 1); continue; } /* c1631: 박격포가 죽는 순간 조준점 · 날아가던 포탄 전부 사라진다 */ if (chTcHwFly(S, dt)) C.sh2.splice(i, 1); }")
rep("    if (CHAPTER && a && a.tcSh && !a.splashing && v && isZombie(v)) chTcShSplash(a, v, dmg);", "    if (CHAPTER && a && a.tcSh && !a.splashing) dmg *= 2;   /* c1631: 방패 군인 몽둥이 데미지 2배 */\n    if (CHAPTER && a && a.tcSh && !a.splashing && v && isZombie(v)) chTcShSplash(a, v, dmg);")
pathlib.Path('c1631_patch.py').write_text('C1631_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
