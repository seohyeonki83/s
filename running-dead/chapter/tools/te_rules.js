  let chTeW = 0, chTeRe = false;
  function chTeSegs(n) {   // c1642: 타입 E — 내가 있는 단락 가장자리에서, 나에게서 본 방향이 서로 가장 덜 겹치는 자리 n곳
    const S = [teamSeg()], ang = (p) => Math.atan2(p.z - me.foot.z, p.x - me.foot.x), gap = (a, b) => Math.abs(Math.atan2(Math.sin(a - b), Math.cos(a - b)));
    while (S.length < n) {
      let best = null, bd = -1;
      for (let k = 0; k < 24; k++) { const p = chEdgeSpot(S[0].zi), d = Math.min(...S.map((s) => gap(ang(p), ang(s)))); if (d > bd) { bd = d; best = p; } }
      S.push({ x: best.x, z: best.z, zi: S[0].zi });
    }
    return S;
  }
  function chTeDozQ() {    // c1642: 특공대 차례 — 불도저 (행동 = 타입 A 보스 불도저) · 저마다 다른 가장자리에서
    teamsSpawned++; chBanner.push('tedz'); const w = ++chTeW;
    chTeSegs(CH_TEC.dozN).forEach((seg, i) => teamWait.push({ teDz: w, t: i * 1.5, seg, hold: true }));
  }
  function chTeBossQ() {   // c1642: 보스 차례 — 장갑차 · 저마다 다른 방향에서
    teamsSpawned++; chBanner.push('boss');
    chTeSegs(CH_TEC.bossN).forEach((seg, i) => teamWait.push({ boss: true, kind: 'tank', t: i * 1.5, seg, hold: true }));
  }
