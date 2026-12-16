import pathlib
s = pathlib.Path('c1388.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
# ── c1389: 자폭 스위치 무기 강화 — 포식(산성 묻은 적을 덮치면 회복 ↑) 삭제 → 폭발 (산성 묻은 적이 쓰러지면 터진다 · 피해 6 → 20 · 범위 = 산성 폭발과 같음 · 도트 없음) · 쿨타임 최대 15 → 25% ──
rep(r"""{ id: 'bomb_heal', nm: '포식' }""", r"""{ id: 'bomb_heal', nm: '폭발' /* c1389: 포식 → 폭발 (id는 그대로 — 저장 호환) */ }""")
rep(r"""bomb: [{ ds: '쿨타임이 줄어듭니다.', v: (L) => `쿨타임 -${chEuF(1.5 * L)}%` }""", r"""bomb: [{ ds: '쿨타임이 줄어듭니다.', v: (L) => `쿨타임 -${chEuF(2.5 * L)}%` /* c1389: 최대 25% */ }""")
rep(r"""{ ds: '산성이 묻은 적을 덮치면 더 많이 회복합니다.', v: (L) => L ? `회복 +${chP(L, 20, 100)}%` : '추가 회복 없음' }""",
    r"""{ ds: '산성이 묻은 적이 쓰러지면 폭발해 주변 적에게 피해를 줍니다.', v: (L) => L ? `폭발 피해 ${chEuF(6 + 14 * (L - 1) / 9)}` : '폭발하지 않음' }""")
rep(r""" * (z.target && z.target.goo ? 1 + chEuNew('bomb_heal', 0.2, 1.0) : 1) /* c844: 포식 */""", r""" /* c1389: 포식 삭제 */""")
rep(r"""1 - 0.015 * chEu('bomb_dur')""", r"""1 - 0.025 * chEu('bomb_dur') /* c1389: 10단계 -25% */""")
rep(r"""`쿨타임 -${chEuF(1.5 * chEu('bomb_dur'))}%`""", r"""`쿨타임 -${chEuF(2.5 * chEu('bomb_dur'))}%`""")
rep(r"""(chEu('bomb_heal') ? ` · 포식 +${Math.round(100 * chEuNew('bomb_heal', 0.2, 1.0))}%` : '')""", r"""(chEu('bomb_heal') ? ` · 폭발 ${chEuF(chEuNew('bomb_heal', 6, 20))}` : '')""")
rep(r"""R.push(['포식', '회복 +' + Math.round(100 * chEuNew('bomb_heal', 0.2, 1.0)) + '%']);""", r"""R.push(['폭발', '피해 ' + chEuF(chEuNew('bomb_heal', 6, 20))]);""")
rep(r"""'끈적임', '새끼 번식', '포식',""", r"""'끈적임', '새끼 번식', '폭발',""")
rep(r"""      if (CHAPTER && c.maxHp > 0 && c.hp <= 0 && !c.robot && !c.babyT && c.state !== 'held') {""",
    r"""      if (CHAPTER && c.maxHp > 0 && c.hp <= 0 && !c.robot && !c.gooBoom) { c.gooBoom = 1; chGooBoom(c); }   /* c1389: 폭발 — 쓰러지는 순간 한 번 */
      if (CHAPTER && c.maxHp > 0 && c.hp <= 0 && !c.robot && !c.babyT && c.state !== 'held') {""")
rep(r"""    if (CHAPTER && c.shP) { chTbShPartDie(c); return; } if (CHAPTER && c.shR) chTbShDie(c);""",
    r"""    if (CHAPTER && c.shP) { chTbShPartDie(c); return; } if (CHAPTER && c.shR) chTbShDie(c);
    if (CHAPTER && c.goo && !c.gooBoom && !c.mad) { c.gooBoom = 1; chGooBoom(c); }   /* c1389: 산성 묻은 기계가 터질 때도 */""")
rep(r"""  function chAcidBurst(z) {""",
    r"""  function chGooBoom(c) {                      // c1389: 자폭 스위치 '폭발' — 산성 묻은 적이 쓰러지면 터진다. 연출 · 범위는 산성 폭발(장비)과 같고, 터질 때 한 번만 피해 (산성 · 도트 없음)
    const v = chEuNew('bomb_heal', 6, 20); if (!v) return;
    const dmg = v * CH_UPK.atk, shown = v /* 화면 숫자 그대로 6 → 20 (산성 폭발 장비의 5 · 10 · 15 · 20과 같은 단위) */, R = chReach(c) * 1.2, x = c.foot.x, zz = c.foot.z;
    const f = puff(x, 0.5, zz, 0xd8ff9a, R * 0.8, R * 2.4, 0.22, 0, 0, 0, 0.9); f.s.renderOrder = UI - 0.6; f.peak = true;
    for (const [col, s0, s1, life] of [[0xffffff, 2.2 * 2 / 3, 4.0 * 2 / 3, 0.1], [0xf4ff6a, 1.4 * 2 / 3, 6.0 * 2 / 3, 0.17]]) { const g = puff(x, 0.8, zz, col, s0, s1, life, 0, 0, 0, 1); g.s.material.map = flashTex; g.s.renderOrder = UI - 0.55; g.peak = true; g.s.material.opacity = 1; }
    for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2 + rand(-0.2, 0.2), sp = rand(5, 8); const g = puff(x, 0.8, zz, i % 2 ? 0xffffff : 0xd8ff6a, 0.44 * 2 / 3, 0.16 * 2 / 3, 0.14, Math.cos(a) * sp * 2 * 2 / 3, rand(0.5, 1.5), Math.sin(a) * sp * 2 * 2 / 3, 1); g.s.material.map = flashTex; g.s.renderOrder = UI - 0.55; g.peak = true; }
    for (let i = 0; i < 12; i++) { const a = Math.random() * Math.PI * 2, sp = rand(1.5, 3.5) * R; const g = puff(x, 0.3, zz, i % 2 ? 0x3f8f2a : 0x7ed321, rand(0.25, 0.4), rand(0.3, 0.5), rand(0.35, 0.6), Math.cos(a) * sp, 0, Math.sin(a) * sp, 0.95); g.s.material.map = flashTex; }
    for (const o of nearIn(cCells, x, zz, R + 1, chAcBuf).slice()) {
      if (o === c || o.kind !== 'citizen' || o.space !== c.space || !(o.hp > 0)) continue;
      if (Math.hypot(o.foot.x - x, o.foot.z - zz) > R + (o.r || BODY) || blocked(x, zz, o.foot.x, o.foot.z)) continue;
      o.hp = Math.max(0, o.hp - dmg); if (o.mesh.visible) chHitPop(o.foot.x + 0.6, o.foot.z, shown); if (o.hp <= 0 && !o.police && o.state !== 'held') enterPanic(o, null, true);
    }
    if (!c.space) { for (const d of chDrones) if (!d.dead && !d.mad && Math.hypot(d.x - x, d.z - zz) <= R) chDroneDmg(d, dmg);
      for (const tk of chTanks) if (!tk.wreck && Math.hypot(tk.x - x, tk.z - zz) - CAR_L * CH_TK_KL / 2 <= R) { const o = tk.obj; if (o && o.hp > dmg) { o.hp -= dmg; chHitPop(tk.x + 0.9, tk.z, shown, 2.2); } } }
    chGooBoomN++;
  }
  let chGooBoomN = 0;
  function chAcidBurst(z) {""")
import pathlib; pathlib.Path('c1389_patch.py').write_text('C1389_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
