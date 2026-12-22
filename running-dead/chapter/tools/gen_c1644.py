import pathlib
s = pathlib.Path('c1643.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# ── c1644: 타입 E — 처음 길거리에 깔린 노랑 · 주황 · 빨강 · 경찰의 절반을 하양으로 ──
rep("const CH_TEC = { street: 2, disp: 2, dozN: 2, bossN: 4 };", "const CH_TEC = { street: 2, disp: 2, dozN: 2, bossN: 4, white: 0.5 /* c1644: 처음 길거리에 깔린 노랑 · 주황 · 빨강 · 경찰 중 하양으로 바꿀 몫 */, crowd: 1.3 /* c1644: 길거리 인구 전체 배수 (색 비율 그대로 · 건물 안은 그대로) */, cars: 3 /* c1644: 돌아다니는 차 배수 (일반 차 · 아이템 차 같이) */ };")
a = "chMixOut(); chWhiteY30(); chColorUp(); if (CH_TYPEB) chTbStreetUp(); }"
rep(a, "chMixOut(); chWhiteY30(); chColorUp(); if (CH_TYPEB) chTbStreetUp(); if (CH_TYPEE) { chTeWhite(); chTeCrowd(); } /* c1644 */ }")
a = "  let chTbStreetN = null;"
rep(a, a + """
  function chTeWhite() {                       // c1644: 타입 E — 색을 다 섞고 난 뒤, 처음 길거리에 깔린 노랑 · 주황 · 빨강 · 경찰을 색마다 절반씩 하양으로 (자리는 그대로 · 건물 안은 안 건드린다)
    const col = (b) => b.police ? 'police' : b.vig ? 'vig' : b.attacker ? 'attacker' : b.guard ? 'guard' : '';
    const out = bodies.filter((b) => b.kind === 'citizen' && b !== me && col(b) && !b.military && !b.robot && !b.boss && !b.fixed && !b.space && !spaceOf(b.foot.x, b.foot.z));
    for (const t of ['guard', 'attacker', 'vig', 'police']) {
      const L = out.filter((b) => col(b) === t).sort(() => Math.random() - 0.5), W = L.slice(0, Math.round(L.length * CH_TEC.white)); chTeWhiteN[t] = [L.length, W.length];
      for (const b of W) {
        chDemote(b, '');
        for (const Z of chPop.one) for (const k of ['guard', 'police']) { const P = Z[k], j = P.list.indexOf(b); if (j >= 0) { P.list.splice(j, 1); P.want--; Z[''].list.push(b); Z[''].want++; } }   // 다시 채울 때도 하양으로
        for (const G of chPop.gangs) if (G.members.includes(b)) { const j = G.types.indexOf(t); if (j >= 0) G.types[j] = ''; }   // 무리가 통째로 돌아올 때도 그 자리는 하양
      }
    }
  }
  const chTeWhiteN = {};
  function chTeCrowd() {                       // c1644: 타입 E — 길거리 인구를 색마다 같은 배수로 늘린다 (늘어난 사람은 빈자리에 고르게 · 다시 채우기 규칙은 원래 길거리 사람과 같다)
    const col = (b) => b.police ? 'police' : b.vig ? 'vig' : b.attacker ? 'attacker' : b.guard ? 'guard' : '';
    const out = bodies.filter((b) => b.kind === 'citizen' && b !== me && !b.military && !b.robot && !b.boss && !b.fixed && !b.space && !spaceOf(b.foot.x, b.foot.z)), ex = chExact, P = []; chExact = true;
    for (const t of ['', 'guard', 'attacker', 'vig', 'police']) {
      const n0 = out.filter((b) => col(b) === t).length, n = Math.round(n0 * (CH_TEC.crowd - 1)); let k = 0;
      for (let i = 0; i < n; i++) {
        const p = chOutSpot(P, 1.2, 14); if (!p) continue; P.push(p); k++;
        const c = chPut(p[0], p[1], chRoamArea(p[0], p[1]), t);
        if (t === '' || t === 'guard') chReg(c, t); else if (t === 'police') c.street = true; else { chPop.gangs.push({ zone: chZoneOf(p[0], p[1]), types: [t], members: [c] }); c.area.roam.members = chPop.gangs[chPop.gangs.length - 1].members; }
      }
      chTeCrowdN[t || 'white'] = [n0, k];
    }
    chExact = ex;
  }
  const chTeCrowdN = {};""")

# 타입 E 난이도 — 전의 보통이 쉬움 · 보통 / 어려움은 아직 없음 (나중에 쉬움을 바탕으로 새로 만든다)
a = "  const CH_TE_BOSS = ["
rep(a, """  const CH_TE_DIF = { e: 'n' };   /* c1644: 타입 E — 화면의 난이도 → 쓰는 규칙 표 (쉬움 = 전의 보통 규칙 그대로) */
  const chTeDifNm = () => CH_DIF_NM[Object.keys(CH_TE_DIF).find((q) => CH_TE_DIF[q] === CH_DIF)];
""" + a)
ln = [l for l in s.split('\n') if 'class="nd tbn" data-tb="3"' in l]; assert len(ln) == 1
rep(ln[0], ln[0].replace("${['e', 'n', 'h', 'g'].map(", "${[...Object.keys(CH_TE_DIF), 'g'].map("))
rep("ov.remove(); go(1, CH_TBG ? 'e' : cb.dataset.tbd); return; }   /* c1642: E 테스트 */", "ov.remove(); go(1, CH_TE_DIF[CH_TBG ? 'e' : cb.dataset.tbd]); return; }   /* c1642: E 테스트 */")
rep("if (nm === 'rd-te:g') { CH_TE = true; CH_TBG = true; CH_STG = 1; CH_DIF = 'e';", "if (nm === 'rd-te:g') { CH_TE = true; CH_TBG = true; CH_STG = 1; CH_DIF = CH_TE_DIF.e;")
rep("if (nm.startsWith('rd-te:') && CH_DIF_NM[nm.slice(6)])", "if (nm.startsWith('rd-te:') && Object.values(CH_TE_DIF).includes(nm.slice(6)))")
rep("v.textContent = '스테이지 ' + CH_STG + ' · ' + CH_DIF_NM[CH_DIF];", "v.textContent = '스테이지 ' + CH_STG + ' · ' + (CH_TYPEE ? chTeDifNm() : CH_DIF_NM[CH_DIF]);")
rep("'타입 E · ' + CH_DIF_NM[CH_DIF]", "'타입 E · ' + chTeDifNm()")
rep("'타입 E (미리 보기) · ' + CH_DIF_NM[CH_DIF]", "'타입 E (미리 보기) · ' + chTeDifNm()")

# 타입 E — 돌아다니는 차 3배 (아이템 차 비율은 그대로라 같이 3배) · 빈자리 채우는 간격도 같은 배수로 짧게
rep("* (CH_TYPEB ? 2 : 1);   /* c1393", "* (CH_TYPEB ? 2 : 1) * chTrK;   /* c1393")
a = "  function chTrReset() {"
rep(a, "  const chTrK = CH_TYPEE ? CH_TEC.cars : 1, chTrGap = (a, b) => rand(a, b) / chTrK;   /* c1644 */\n" + a)
rep("Z.n++; Z.t = rand(8, 16); });", "Z.n++; Z.t = chTrGap(8, 16); });")
rep("Z.n++; Z.t = rand(8, 16); } });", "Z.n++; Z.t = chTrGap(8, 16); } });")
rep("Z.t = T.swap ? rand(1, 4) : rand(8, 16);", "Z.t = T.swap ? chTrGap(1, 4) : chTrGap(8, 16);")

pathlib.Path('c1644_patch.py').write_text('C1644_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
