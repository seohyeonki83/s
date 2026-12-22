# c1688: 확인을 누르면 그 자리에서 게임이 돈다 — 날아가 박히기 · 카드 · 카메라 복귀는 게임이 도는 위에서 따로
s = open('c1687.mjs').read(); R = []
def rep(o, n):
    global s
    assert s.count(o) == 1, (s.count(o), o[:110]); s = s.replace(o, n); R.append((o, n))
# 획득 창
rep("      big.style.visibility = 'hidden';\n      ov.style.opacity = '0';\n      fly.getBoundingClientRect();", """      ov.remove();   /* c1688: 창은 바로 사라지고 게임도 바로 돈다 — 능력도 바로 */
      if (it.passive) { owned[kind] = true; if (kind === 'vest') hasVest = true; if (kind === 'shoes' && isZombie(me)) me.speed = meSpeed(); refreshBadges(); } else { items.push(it); addActiveBadge(kind); }
      if (CHAPTER) chItemChanged(kind); refreshItems();
      if (CHAPTER && kind === 'bag') { const e = chBagSlot(); if (e) e.style.visibility = 'hidden'; }   /* 새 칸은 가방이 박힐 때 나타난다 */
      acqOpen = false; paused = false; last = 0; const gn = gameNo;
      fly.getBoundingClientRect();""")
rep("""        fly.remove(); ov.remove();
        if (it.passive) { owned[kind] = true; if (kind === 'vest') hasVest = true; if (kind === 'shoes' && isZombie(me)) me.speed = meSpeed(); refreshBadges(); } else { items.push(it); addActiveBadge(kind); }
        if (CHAPTER) chItemChanged(kind);
        it.el.style.visibility = ''; it.el.classList.add('pop'); refreshItems();
""", """        fly.remove(); if (gn !== gameNo) return;   /* c1688: 그새 새 판이면 그만 */
        it.el.style.visibility = ''; it.el.classList.add('pop');
""")
rep("chBagFly(r.left + r.width / 2, r.top + r.height / 2, 18); }   // c397\n        acqOpen = false; paused = false; last = 0;\n", "chBagFly(r.left + r.width / 2, r.top + r.height / 2, 18); }   // c397\n")
rep("  function chBagFly(sx, sy, s0) {", "  const chBagSlot = () => { chEmptySlots(); const i = chToolCap() - 1; return i < items.length ? items[i] && items[i].el : chEmpty[chEmpty.length - 1]; };   /* c1688: 가방으로 새로 열린 칸 */\n  function chBagFly(sx, sy, s0) {")
# 카드 창 (레벨업 · 무기 강화)
rep("  function chPickClose(ov, fn) { setTimeout(() => { ov.style.opacity = '0'; }, 550); setTimeout(() => { ov.remove(); fn(); paused = false; last = 0; }, 850); }", """  function chPickClose(ov, fn) {               // c1688: 고르면 게임은 바로 돌고, 고른 카드만 잠깐 빛나다 사라진다 (손을 안 막는다)
    ov.style.pointerEvents = 'none'; ov.style.background = 'transparent'; const ok = ov.querySelector('.ok'); if (ok) ok.remove();
    for (const q of ov.querySelectorAll('.hd, .sub, .det')) q.style.visibility = 'hidden';
    fn(); paused = false; last = 0;
    setTimeout(() => { ov.style.opacity = '0'; }, 250); setTimeout(() => ov.remove(), 550);
  }""")
two = "      setTimeout(() => { ov.style.opacity = '0'; }, 550);\n      setTimeout(() => { ov.remove(); lvOpen = false; paused = false; last = 0; }, 850);\n"
a = "      drawLv();\n" + two
i = s.index(a); j = s.index(a, i + 1); assert s.find(a, j + 1) < 0
for o in ("drawLv();\n" + two + "    });\n  }\n  function showVictory", "drawLv();\n" + two + "    });\n  }\n  let rageT"):
    rep(o, o.replace(two, "      chPickClose(ov, () => { lvOpen = false; });   /* c1688 */\n"))
# 소개 창 닫기 · 변이 동료 획득
rep("panTut(0, 0, () => { tutOpen = false; paused = false; last = 0; });\n", "tutOpen = false; paused = false; last = 0; chCamBack();   /* c1688: 게임은 바로 돌고 카메라는 돌면서 돌아온다 */\n")
rep("panTut(0, 0, () => { acqOpen = false; paused = false; last = 0; }); } else {", "acqOpen = false; paused = false; last = 0; chCamBack(); /* c1688 */ } else {")
rep("  function panCam(tx, tz, done, T, q) { camAnim", """  let camBack = null;                          // c1688: 게임이 도는 동안 카메라가 나에게 돌아오는 중
  function chCamBack() { const d = Math.hypot(camOff.x, camOff.y); if (d < 0.05) { camOff.set(0, 0); return; } camVel.set(0, 0); camBack = { x: camOff.x, z: camOff.y, t: 0, T: PAN_T * CH_TUT_K * Math.min(1, Math.max(0.35, Math.sqrt(d / 12))) }; }
  function panCam(tx, tz, done, T, q) { camBack = null; camAnim""")
rep("    const tx = on ? cmdDir.x * CMD_PEEK : 0, tz", """    if (on) camBack = null;
    if (camBack) { const B = camBack, u = Math.min(1, (B.t += dt) / B.T), e = u < 0.5 ? 2 * u * u : 1 - Math.pow(-2 * u + 2, 2) / 2; camOff.set(B.x * (1 - e), B.z * (1 - e)); camVel.set(0, 0); if (u >= 1) camBack = null; return; }   /* c1688 */
    const tx = on ? cmdDir.x * CMD_PEEK : 0, tz""")
rep("mmBang = false; camAnim = null;", "mmBang = false; camAnim = null; camBack = null;")
# 시작 목표
rep("      setTimeout(() => { el.remove(); dim.remove(); okBtn.remove(); stage.classList.remove('misHide'); if (CH_TL", "      if (!CH_TL) { okBtn.remove(); tutOpen = false; paused = false; last = 0; }   /* c1688: 바로 시작 · 서브 미션은 돌면서 날아가 박힌다 */\n      setTimeout(() => { el.remove(); dim.remove(); okBtn.remove(); stage.classList.remove('misHide'); if (!CH_TL) return; if (CH_TL")
open('c1688_patch.py', 'w').write('C1688_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
