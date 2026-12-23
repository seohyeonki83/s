# c1709: 사물 체력 상한 3대 · 튜토리얼 복도와 문 넓히기 · 클리어 화면 버튼 · 튜토리얼 뒤 안내 창 시점
import io
S = io.open('c1708.mjs', encoding='utf-8').read(); R = []
def rep(o, n, k=1):
    global S
    assert S.count(o) == k, (S.count(o), o[:110]); S = S.replace(o, n)
    R.append((o, n) if k == 1 else (o, n, k))
# 1) 사물 체력 상한 (마을 · 대도시)
rep("  const CH_FURN_CUT = 0.8; ", "  const CH_FURN_MAX = CH_TYPEA || CH_TYPEE ? 2 : Infinity;   // c1709: 사물 체력 상한 (내 기본 데미지의 몇 배 — 2 = 세 대면 부서진다 · 난이도 배수는 그 위에 똑같이 붙는다)\n  const CH_FURN_CUT = 0.8; ")
rep("b.hp = b.maxHp = MY_DAMAGE * P.hits * (P.hits >= 4 ? CH_FURN_CUT : 1) * chObjK();", "b.hp = b.maxHp = MY_DAMAGE * Math.min(P.hits * (P.hits >= 4 ? CH_FURN_CUT : 1), /^eb/.test(type) ? Infinity : CH_FURN_MAX) * chObjK();")
# 2) 튜토리얼 — 복도 4.4 → 5.6 · 문 3.4 → 4.4 · 방 구간 한 칸 1.2 → 1.5 · 마지막 복도 3.1 → 5.6
rep("doorX = W / 2 - 2.6, CW = 4.4, CL = W,", "doorX = W / 2 - 2.6, CW = 5.6 /* c1709: 복도 폭 4.4 → 5.6 (무리가 안 끼게) */, DW = 4.4 /* c1709: 문 폭 3.4 → 4.4 */, CL = W,")
rep("C8z1 = R4z1 - 2.2 + CW / 2;", "C8z1 = R4z1;")
rep("at: { e: R4z1 - 2.2 }, ow: { e: CW }", "at: { e: R4z1 - CW / 2 }, ow: { e: CW }")
rep("z: R4z1 - 2.2, w: C7L", "z: R4z1 - CW / 2, w: C7L")
rep("{ x: C8x - CW / 2 + CW, z: C8z1 - CL / 2, w: CW * 2, d: CL, doors: [], open: ['w'], at: { w: R4z1 - 2.2, n: C8x }", "{ x: C8x - CW / 2 + 4.4, z: C8z1 - CL / 2, w: 8.8, d: CL, doors: [], open: ['w'], at: { w: R4z1 - CW / 2, n: C8x }")
rep("z: R4z1 - 2.2, w: KW / 4", "z: R4z1 - CW / 2, w: KW / 4")
rep("const g = 1.2, NC = 16", "const g = 1.5 /* c1709: 1.2 → 1.5 */, NC = 16")
rep("Math.min(2.4, (G[1][1] - G[1][0] + 1) * g - 0.3)", "Math.min(3.2, (G[1][1] - G[1][0] + 1) * g - 0.3)")
rep("wd = L >= 2.4 ? 1.6 : 1.1; q.sides[sd]", "wd = L >= 3 ? 2.2 : 1.4; q.sides[sd]")
rep("wd = hi - lo >= 2.4 ? 1.6 : 1.1;", "wd = hi - lo >= 3 ? 2.2 : 1.4;")
rep("{ x: mx0 + MW + 8 + 1.56, z: ze + CW / 2 - 6, w: 2.4 * 1.3 /* c846 */, d: 12, doors: [], open: ['w'], at: { w: ze }, locks: ['n'], lw: { n: 2.2 * 1.3 }", "{ x: mx0 + MW + 8 + CW / 2, z: ze + CW / 2 - 6, w: CW /* c1709: 3.1 → 5.6 */, d: 12, doors: [], open: ['w'], at: { w: ze }, locks: ['n'], lw: { n: DW }")
rep("const X9 = mx0 + MW + 8 + 1.56 /* c846 */", "const X9 = mx0 + MW + 8 + CW / 2")
rep("ow: { s: 2.2 * 1.3, n: RW }", "ow: { s: DW, n: RW }")
rep("""    ];
  })() : [];
  const BUILDINGS = CHAPTER ?""", """    ].map((s) => {   // c1709: 폭을 안 적은 문 · 열린 자리는 4.4 (금고가 막고 선 첫 방 문만 3.4 그대로)
      if (s.t === 'room' || s.t === 'box' || s.local === 900) return s;
      for (const v of s.open || []) if (!(s.local === 902 && v === 's') && !(s.ow && s.ow[v])) (s.ow = s.ow || {})[v] = DW;
      for (const v of s.locks || []) if (!(s.lw && s.lw[v])) (s.lw = s.lw || {})[v] = DW;
      return s; });
  })() : [];
  const BUILDINGS = CHAPTER ?""")
rep("sf.foot.set((C.x0 + C.x1) / 2, 0, (C.z0 + C.z1) / 2 - 1);", "sf.foot.set(C.x1 - 1.1, 0, (C.z0 + C.z1) / 2 - 1);   /* c1709: 길 한가운데 → 오른쪽 벽에 붙여서 옆으로 지나갈 수 있게 */")
rep("for (const s of [-0.5, 0.5]) barr((C5.x0 + C5.x1) / 2 + s * Lp, C5.z1 - 7, 0);", "for (const s of [-1, 0, 1]) barr((C5.x0 + C5.x1) / 2 + s * ((C5.x1 - C5.x0) - CAR_L) / 2, C5.z1 - 7, 0);   /* c1709: 넓어진 복도를 셋이 막는다 */")
rep("for (const dx of [0, 1.25]) for (const k of [-1, 0, 1]) barr(C7.x0 + 10 + dx, zc + k * Lp, Math.PI / 2);", "for (const dx of [0, 1.25]) for (const k of [-1.5, -0.5, 0.5, 1.5]) barr(C7.x0 + 10 + dx, zc + k * Lp, Math.PI / 2);   /* c1709: 넓어진 복도를 넷씩 */")
rep("['zvat', 7.85, 6.55], ['zvat', 7.85, 4.85],", "['zvat', 7.85, 5.9], ['zvat', 7.85, 4.2],")
rep("[7.85, 6.55], [7.85, 4.85], [6.55, 5.7]", "[7.85, 5.9], [7.85, 4.2], [6.55, 5.05]")
rep("put(L3, [['hvat', 5.0, 1.0]", "put(L3, [['hvat', 5.6, 1.0]")
# 3) 클리어 화면 — 지도로 = 위에 크게 주황 · 다시 하기 = 밑에 작게 회색 (실패 화면은 그대로)
i = S.index("""    h += `<div style="display:flex;gap:10px;margin-top:16px;width:min(340px,88vw)"><button data-a="map\""""); j = S.index('\n', i); old = S[i:j]
new = old.replace("    h += `", "    if (win) { const sm = 'align-self:center;min-width:150px;font:800 13px system-ui;color:#a9b3c2;background:#2a313c;border:none;border-radius:11px;padding:9px 18px;display:flex;align-items:center;justify-content:center;gap:5px', free = CH_TUT || (CH_TYPEB && !CH_BR) || (CH_TYPEE && !CH_BR), ok = free || chEn() >= CH_EN_RUN;   /* c1709 */\n      h += `<div style=\"display:flex;flex-direction:column;gap:12px;margin-top:16px;width:min(340px,88vw)\"><button data-a=\"map\" style=\"font:900 22px system-ui;color:#2b1400;background:linear-gradient(#ffb547,#f07b12);border:none;border-radius:16px;padding:18px 0\">지도로</button><button data-a=\"${ok ? 'again' : 'map'}\" style=\"${sm}\">${ok ? '다시 하기' : '에너지 부족'}${free ? '' : `<small style=\"display:flex;align-items:center;gap:2px;font:800 11px system-ui;filter:grayscale(1);opacity:.7\">${CH_EN_I(12)}${CH_EN_RUN}</small>`}</button></div>`; }\n    else h += `", 1)
rep(old, new)
# 4) 안내 창 — 날아가는 보상 · '+수량' 글자 · 반짝이가 화면에서 전부 없어지고도 0.8초 조용해야 뜬다 (느린 폰에서도)
rep("""      setTimeout(() => { o.style.opacity = ''; const bx = o.querySelector('.bx'); if (bx.animate)""", """      const t0 = performance.now(); let q0 = t0; const chk = () => { if (!o.isConnected) return; const t = performance.now(); if (document.querySelector('.gvfx, .stamp')) q0 = t; if (t - t0 < ms || t - q0 < (ms ? 800 : 0)) { setTimeout(chk, 80); return; } show(); }, show = () => { o.style.opacity = ''; const bx = o.querySelector('.bx'); if (bx.animate)""")
rep("""{ duration: 160, easing: 'ease-out' }); }, ms); };   /* c1706: 바깥을""", """{ duration: 160, easing: 'ease-out' }); }; chk(); };   /* c1709 */   /* c1706: 바깥을""")
# 5) 자동차 체력 25% ↓ — 다니는 차 · 아이템 차 · 주차된 차 · 경찰차 · 군인 버스 (보스 차량은 자기 배수가 따로 있어 그대로)
rep("  const CH_FURN_MAX = ", "  const CH_CAR_HP = 0.75;   // c1709: 일반 자동차 체력 배수 (보스 차량 · 바리케이드 제외)\n  const CH_FURN_MAX = ")
rep("hp: MY_DAMAGE * 9.5 * chObjK(car), maxHp: MY_DAMAGE * 9.5 * chObjK(car),", "hp: MY_DAMAGE * 9.5 * CH_CAR_HP * chObjK(car), maxHp: MY_DAMAGE * 9.5 * CH_CAR_HP * chObjK(car),")
rep("(barr ? CH_HP_CAP * 3 : MY_DAMAGE * 9.5) * chObjK()", "(barr ? CH_HP_CAP * 3 : MY_DAMAGE * 9.5 * CH_CAR_HP) * chObjK()")
rep("const hp = MY_DAMAGE * 9.5 * (car.hpK || 1) * chObjK(car);", "const hp = MY_DAMAGE * 9.5 * (car.hpK || 1) * (car.civ || !car.hpK ? CH_CAR_HP : 1 /* 보스 차량 */) * chObjK(car);")
# 6) 마을에 처음부터 주차된 차 절반
rep("Math.round(all.length * (1 - 0.8 * 0.8)));", "Math.round(all.length * (1 - 0.8 * 0.8 * (CH_TYPEA ? 0.5 : 1) /* c1709: 마을은 절반 */)));")
rep("sort(() => Math.random() - 0.5), n = Math.floor(Math.random() * 3);", "sort(() => Math.random() - 0.5), n = Math.floor(Math.random() * (CH_TYPEA ? 2 : 3));   /* c1709: 마을은 절반 */")
# 7) 튜토리얼 길 찾기 — 꺾인 복도에서 직선으로 가깝다고 방금 온 문으로 되돌아가지 않게, 이어진 방 순서로 문을 고른다
rep("  function via0_(b, tx, tz) {", """  const chTutNx = new Map();
  function chTutDoor(from, to) {               // c1709: from에서 to로 가는 가장 적은 방을 거치는 길의 첫 문 (0.3초 기억)
    const k = from.local + '>' + to.local, m = chTutNx.get(k); if (m && m.t > clock) return m.D;
    const seen = new Set([from]), Q = [[from, null]]; let R = null;
    while (Q.length && !R) { const [B, first] = Q.shift();
      for (const D of B.doors || []) { let N = spaceOf(D.cx + D.nx * 0.8, D.cz + D.nz * 0.8); if (N && N.parent) N = N.parent; if (!N || seen.has(N)) continue; seen.add(N); const f = first || D; if (N === to) { R = f; break; } Q.push([N, f]); } }
    chTutNx.set(k, { t: clock + 0.3, D: R }); return R;
  }
  function via0_(b, tx, tz) {""")
rep("if (l < best) { best = l; D = o; } }\n      const rx", "if (l < best) { best = l; D = o; } }\n      if (CH_TUT && from && to) { const q = chTutDoor(from, to.parent || to); if (q) D = q; }   /* c1709 */\n      const rx")
# 8) 튜토리얼 문에서 맞붙지 않게 — 내가 나가려고 미는 문을 먼저 나간 동료는 도로 들어오지 않고 문 앞을 비켜 선다
rep("    if (B) { x = Math.max(B.x0 + m, Math.min(B.x1 - m, x)); y = Math.max(B.z0 + m, Math.min(B.z1 - m, y)); }\n    else for (const C of chSlotBs())", """    if (B) { const ux = x, uy = y; x = Math.max(B.x0 + m, Math.min(B.x1 - m, x)); y = Math.max(B.z0 + m, Math.min(B.z1 - m, y));
      if (CH_TUT && z.space) { const Z = z.space.parent || z.space, M = B.parent || B, D = Z !== M && chTutDoor(M, Z);   /* c1709 */
        if (D && Math.hypot(D.cx - me.foot.x, D.cz - me.foot.z) < 4 && move.x * D.nx + move.y * D.nz > 0.3) {
          const o = 2.2 - ((ux - D.cx) * D.nx + (uy - D.cz) * D.nz), k = Math.max(0, o);   /* 문 바깥으로 2.2칸 넘게 */
          x = Math.max(Z.x0 + m, Math.min(Z.x1 - m, ux + D.nx * k)); y = Math.max(Z.z0 + m, Math.min(Z.z1 - m, uy + D.nz * k)); return slotV.set(x, y); } } }
    else for (const C of chSlotBs())""")
rep("    if (from === to) return from ? chInside(b, from, tx, tz) : via0_(b, tx, tz);\n", """    if (from === to) return from ? chInside(b, from, tx, tz) : via0_(b, tx, tz);
    if (CH_TUT && from && to) { const A = from.parent || from, T = to.parent || to; if (A !== T) {   /* c1709: 방이 많은 구간도 이어진 방 순서로 — 온 문으로 되돌아가지 않게 */
      if (!A.rooms) return via0_(b, tx, tz);
      const q = chTutDoor(A, T); if (q) { tx = q.cx + q.nx * 0.6; tz = q.cz + q.nz * 0.6; } } }
""")
# 9) 산성 '새끼 번식' — 분열세포와 상관없이, 산성이 묻은 적이 죽을 때 확률로 새끼 좀비 3마리 (분열세포는 따로 1마리 더)
rep("{ const n = chBbAc && Math.random() * 100 < 7 * chEu('bomb_baby') ? 3 : 1; for (let i = 0; i < n; i++) chParasite(t); }", "chParasite(t);")
rep("const chBbAc = CHAPTER && t.goo;   /* c1482: makeZombie가 산성을 지우니 먼저 기억 */ makeZombie(t);", "if (CHAPTER && t.goo) chBombBaby(t);   /* c1709: 쓰러지자마자 물려서 아직 안 굴렸으면 여기서 */ makeZombie(t);")
rep("  function chParasite(t) {", """  function chBombBaby(t) {                     // c1709: 산성이 묻은 적이 죽는 순간 한 번 — 확률(단계 × 7%)로 새끼 좀비 3마리
    if (t.bbRoll) return; t.bbRoll = 1; if (Math.random() * 100 < 7 * chEu('bomb_baby')) for (let i = 0; i < 3; i++) chParasite(t);
  }
  function chParasite(t) {""")
rep("&& !c.robot && !c.gooBoom) { c.gooBoom = 1; chGooBoom(c); }", "&& !c.robot && !c.gooBoom) { c.gooBoom = 1; chBombBaby(c); /* c1709 */ chGooBoom(c); }")
rep("산성이 묻은 인간이 분열세포로 새끼 좀비를 낳을 때 확률로 3마리가 나옵니다.", "산성이 묻은 적이 죽을 때 새끼 좀비를 3마리 만듭니다.")
# 10) 군사기지 시작 연출 — 카메라가 맨 북쪽 기지에서 시작해 0.6초 동안 나에게 내려온 다음 게임이 시작된다
rep("  function chTdIntro() {", """  const CH_TB_INTRO = 0.6;                     // c1709: 내려오는 시간 (초)
  function chTbIntro() {                       // c1709: 시작했으면 true (끝나면 알아서 게임을 푼다)
    const C0 = chB && chB.cores && chB.cores[0]; if (!CH_TYPEB || !C0 || !me) return false;
    tutOpen = true; paused = true; stopInput(); chSecWakeAll(); fog.visible = false;
    chIntroSee = true;   // 연출 동안만 시야 밖 거점 · 병력도 보인다
    const [sx, sy] = viewCenter(), to = centerOn(chB.cores.reduce((q, c) => q + c.foot.x, 0) / chB.cores.length, 0, C0.foot.z, sx, sy);
    panCam(to.x, to.z, () => panCam(0, 0, () => { chIntroSee = false; fog.visible = true; visDirty = true; camOff.set(0, 0); tutOpen = false; paused = false; last = 0; }, CH_TB_INTRO), 0.35);   // 앞 0.35초 = 로딩 화면이 걷히는 동안 기지에 머문다
    camAnim.fx = to.x; camAnim.fz = to.z; camOff.set(to.x, to.z);
    return true;
  }
  function chTdIntro() {""")
rep("if (!CH_TL) { okBtn.remove(); tutOpen = false; paused = false; last = 0; }", "if (!CH_TL) { okBtn.remove(); if (!chTbIntro() /* c1709 */) { tutOpen = false; paused = false; last = 0; } }")
rep("      const hide = b.out ? chOutHidden(b, eyes) :", "      const hide = chIntroSee /* c1709 */ ? !!b.space : b.out ? chOutHidden(b, eyes) :")
rep("  const camOff = new THREE.Vector2();", "  let chIntroSee = false;                    // c1709: 군사기지 시작 연출 중 — 시야 밖 거점도 보인다\n  const camOff = new THREE.Vector2();")
io.open('c1709_patch.py', 'w', encoding='utf-8').write('C1709_R = ' + repr([r for r in R]) + '\n'); print('GEN_OK', len(R))
