    /* c1076: 상점 — 카피바라 고 · 탕탕특공대 틀 (가상 결제: 결제하기를 누르면 바로 들어온다) */
    const shDay = () => new Date().toDateString(), shWeek = () => { const d = new Date(); d.setHours(0, 0, 0, 0); return 'w' + Math.floor((d.getTime() / 864e5 + 3) / 7); };
    const shS = () => { const S = CH_SV.shop = CH_SV.shop || { once: {} }; S.once = S.once || {}; const d = shDay(), w = shWeek(); if (S.d !== d) { S.d = d; S.day = {}; } if (S.w !== w) { S.w = w; S.wk = {}; } return S; };
    const shMc = () => { const S = shS(); return S.mc && S.mc > Date.now() ? Math.ceil((S.mc - Date.now()) / 864e5) : 0; };   // 월간 카드 남은 날
    const SH_PKG = [   // 현금 패키지 — lim: once 한 번 · wk 주마다 1 · day 하루 1
      { id: 'starter', nm: '초보자 패키지', won: 1200, lim: 'once', tag: '첫 구매 한정', rw: { gem: 60, genes: 1000, en: 30, enh: 30 } },
      { id: 'grow', nm: '성장 패키지', won: 6000, lim: 'once', rw: { gem: 120, genes: 6000 } },
      { id: 'weapon', nm: '무기 패키지', won: 12000, lim: 'once', rw: { gem: 150, enh: 120, card: [1, 3] } },
      { id: 'week', nm: '주간 보급', won: 3900, lim: 'wk', rw: { gem: 50, en: 45, genes: 1500 } },
      { id: 'day', nm: '일일 특가', won: 1200, lim: 'day', rw: { gem: 15, en: 15 } } ];
    const SH_GEMX = [   // 보석으로 사는 것 (하루 횟수 제한)
      { id: 'g1', rw: { genes: 800 }, gem: 20, n: 3 }, { id: 'g2', rw: { genes: 3000 }, gem: 60, n: 2 },
      { id: 'e1', rw: { enh: 10 }, gem: 25, n: 3 }, { id: 'c1', rw: { card: [0, 5] }, gem: 30, n: 2 } ];
    const SH_AD = [ { id: 'aen', rw: { en: 10 }, n: 3 }, { id: 'agem', rw: { gem: 5 }, n: 3 }, { id: 'aenh', rw: { enh: 5 }, n: 2 }, { id: 'agene', rw: { genes: 400 }, n: 3 } ];
    const shGive = (rw) => {   // 보상을 넣고 팝업에 쓸 [아이콘, 수] 목록을 돌려준다
      const L = []; CH_SV.enh = CH_SV.enh || {};
      if (rw.gem) { CH_SV.gem = (CH_SV.gem || 0) + rw.gem; L.push([CH_GEM_I(30), rw.gem]); }
      if (rw.genes) { CH_SV.genes += rw.genes; L.push([CH_GENE_I(30), rw.genes]); }
      if (rw.en) { chEn(); CH_SV.en += rw.en; L.push([CH_EN_I(30), rw.en]); }
      if (rw.enh) { const got = {}; for (let i = 0; i < rw.enh; i++) { const k = CH_EU_TABS[Math.floor(Math.random() * CH_EU_TABS.length)]; got[k] = (got[k] || 0) + 1; } for (const k in got) { CH_SV.enh[k] = (CH_SV.enh[k] || 0) + got[k]; L.push([chEnhImg(k, 30), got[k]]); } }
      if (rw.card) { const [g, n] = rw.card, got = {}; for (let i = 0; i < n; i++) { const k = CH_WP_K[Math.floor(Math.random() * CH_WP_K.length)]; chWpPut(k, g); got[k] = (got[k] || 0) + 1; } for (const k in got) L.push([chWpImg(k, g, 34), got[k]]); }
      chSave(); return L; };
    const shIcons = (rw, s = 18) => [rw.gem && [CH_GEM_I(s), rw.gem], rw.genes && [CH_GENE_I(s), rw.genes], rw.en && [CH_EN_I(s), rw.en], rw.enh && [chEnhImg('taser', s), rw.enh], rw.card && [chWpImg('taser', rw.card[0], s + 4), rw.card[1]]].filter(Boolean).map(([i, n]) => `<span class="ri">${i}<b>${n}</b></span>`).join('');
    const shTop = () => { const g = ov.querySelector('.top .gmw b'); if (g) g.textContent = CH_SV.gem || 0; const e = ov.querySelector('.top .enn'); if (e) e.textContent = chEn(); const n = ov.querySelector('.top .gnw span'); if (n) n.textContent = CH_SV.genes; };
    const shGot = (L, t = '획득!') => { const o = swPop(`<div class="t">${t}</div><div class="rgot">${L.map(([i, n]) => `<span>${i}<b>+${n}</b></span>`).join('')}</div>`);
      for (const s of o.querySelectorAll('.rgot span')) if (s.animate) s.animate([{ transform: 'scale(.4)', opacity: 0 }, { transform: 'scale(1.15)', opacity: 1, offset: 0.7 }, { transform: 'scale(1)' }], { duration: 320, delay: 60, fill: 'backwards', easing: 'ease-out' }); shTop(); shopSheet(); };
    const shPay = (nm, won, inner, done) => {   // 가상 결제 창
      const o = document.createElement('div'); o.className = 'swp';
      o.innerHTML = `<div class="bx"><div class="t">${nm}</div><div class="py">${inner}<div class="pw">₩${won.toLocaleString('ko-KR')}</div></div><button class="pay">결제하기</button><button class="cl">취소</button></div>`;
      o.onclick = (e) => { if (e.target === o || e.target.closest('.cl')) { o.remove(); return; } if (!e.target.closest('.pay')) return; o.remove(); done(); };
      ov.appendChild(o); const bx = o.querySelector('.bx'); if (bx.animate) bx.animate([{ transform: 'scale(.85)', opacity: 0 }, { transform: 'scale(1)', opacity: 1 }], { duration: 160, easing: 'cubic-bezier(.2,1.4,.4,1)' }); };
    const shAd = (done) => {   // 가짜 광고 — 5초 (평생 카드가 있으면 건너뛴다)
      if (shS().life) { done(); return; }
      const o = document.createElement('div'); o.className = 'adx'; let t = 5;
      o.innerHTML = `<div class="adb"><div class="adl">AD</div><div class="adm">러닝 데드</div><div class="ads">광고 시청 중</div></div><div class="adt">${t}</div>`; ov.appendChild(o);
      const iv = setInterval(() => { t--; const c = o.querySelector('.adt'); if (t > 0) { c.textContent = t; return; } clearInterval(iv); c.textContent = '✕'; c.classList.add('cx'); c.onclick = () => { o.remove(); done(); }; }, 1000); };
    const shopSheet = () => { const S = shS(), day = S.day, wk = S.wk, gem = CH_SV.gem || 0, mc = shMc();
      const lim = (P) => P.lim === 'once' ? !!S.once[P.id] : P.lim === 'wk' ? !!wk[P.id] : !!day[P.id];
      const pkg = SH_PKG.filter((P) => !(P.lim === 'once' && S.once[P.id])).map((P) => { const sold = lim(P); return `<div class="pk"><div class="pn2">${P.nm}${P.tag ? `<small>${P.tag}</small>` : P.lim === 'wk' ? '<small>주 1회</small>' : P.lim === 'day' ? '<small>하루 1회</small>' : ''}</div><div class="pr">${shIcons(P.rw)}</div><button class="sb won" data-pkg="${P.id}" ${sold ? 'disabled data-why="이미 구매했습니다"' : ''}>${sold ? '구매 완료' : '₩' + P.won.toLocaleString('ko-KR')}</button></div>`; }).join('');
      const card = (id, nm, won, sub, on, act) => `<div class="pk cd2${on ? ' on' : ''}"><div class="pn2">${nm}<small>${sub}</small></div>${act}</div>`;
      const mcAct = mc ? (S.mcC === shDay() ? `<button class="sb" disabled data-why="내일 다시 받을 수 있습니다">${mc}일 남음 · 받음</button>` : `<button class="sb gold" data-mcc="1">${CH_GEM_I(16)}10 받기 · ${mc}일</button>`) : `<button class="sb won" data-mc="1">₩5,900</button>`;
      const lfAct = S.life ? (S.lfC === shDay() ? `<button class="sb" disabled data-why="내일 다시 받을 수 있습니다">오늘 받음</button>` : `<button class="sb gold" data-lfc="1">${CH_GEM_I(16)}15 받기</button>`) : `<button class="sb won" data-lf="1">₩29,000</button>`;
      const psAct = S.pass ? `<button class="sb" disabled data-why="이미 적용 중입니다">적용 중</button>` : `<button class="sb won" data-ps="1">₩19,000</button>`;
      const free = day.free ? `<button class="sb" disabled data-why="내일 다시 받을 수 있습니다">받음</button>` : `<button class="sb gold" data-free="1">무료</button>`;
      const ad = SH_AD.map((A) => { const left = A.n - (day[A.id] || 0); return `<div class="sc"><div class="si">${shIcons(A.rw, 26)}</div><div class="sm">${left}/${A.n}</div><button class="sb ad" data-ad="${A.id}" ${left <= 0 ? 'disabled data-why="오늘은 다 봤습니다"' : ''}>${S.life ? '받기' : '▶ 광고'}</button></div>`; }).join('');
      const gx = SH_GEMX.map((X) => { const left = X.n - (day[X.id] || 0); return `<div class="sc"><div class="si">${shIcons(X.rw, 26)}</div><div class="sm">${left}/${X.n}</div><button class="sb" data-gx="${X.id}" ${left <= 0 ? 'disabled data-why="오늘은 다 샀습니다"' : gem < X.gem ? 'disabled data-why="보석이 부족합니다"' : ''}>${CH_GEM_I(15)}${X.gem}</button></div>`; }).join('');
      const n = chEnBuyN(), eleft = CH_SHOP_P.length - n, epr = CH_SHOP_P[Math.min(n, CH_SHOP_P.length - 1)];
      const gemC = (P, i) => { const f = !(CH_SV.gemFirst || {})[i]; return `<div class="sc">${f ? '<span class="x2">첫 구매 2배</span>' : ''}<div class="si">${CH_GEM_I(24 + i * 4)}<b>${f ? P[0] * 2 : P[0]}</b></div><button class="sb won" data-gbuy="${i}">₩${P[1].toLocaleString('ko-KR')}</button></div>`; };
      openSheet(`<div class="shp">` +
        `<div class="sl">카드 · 패스</div>` +
        card('mc', '월간 카드', 5900, '즉시 💎50 · 30일 동안 매일 💎10', mc, mcAct) +
        card('lf', '평생 카드', 29000, '즉시 💎150 · 매일 💎15 · 광고 없이 보상', S.life, lfAct) +
        card('ps', '프리미엄 패스', 19000, '영구 · 클리어 · 소탕 보상 +50% · 클리어마다 💎5', S.pass, psAct) +
        `<div class="sl">일일 상점</div><div class="sg"><div class="sc"><div class="si">${CH_GEM_I(26)}<b>5</b></div><div class="sm">매일</div>${free}</div>${ad}</div>` +
        `<div class="sg">${gx}</div>` +
        (pkg ? `<div class="sl">패키지</div>${pkg}` : '') +
        `<div class="sl">보석</div><div class="sg">${CH_SHOP_GEM.map(gemC).join('')}</div>` +
        `<div class="sl">에너지</div><div class="sg"><div class="sc"><div class="si">${CH_EN_I(30)}<b>×${CH_SHOP_EN}</b></div><div class="sm">${eleft}/${CH_SHOP_P.length}</div><button class="sb" data-buy="en" ${eleft <= 0 ? 'disabled data-why="오늘은 더 살 수 없습니다"' : gem < epr ? 'disabled data-why="보석이 부족합니다"' : ''}>${eleft <= 0 ? '매진' : CH_GEM_I(15) + epr}</button></div></div>` +
        `</div>`,
        (b) => { const S = shS(), d = b.dataset;
          if (d.gbuy !== undefined) { gemPay(+d.gbuy); return; }
          if (d.free) { S.day.free = 1; shGot(shGive({ gem: 5 })); return; }
          if (d.ad) { const A = SH_AD.find((q) => q.id === d.ad); if ((S.day[A.id] || 0) >= A.n) return; shAd(() => { const S2 = shS(); S2.day[A.id] = (S2.day[A.id] || 0) + 1; shGot(shGive(A.rw)); }); return; }
          if (d.gx) { const X = SH_GEMX.find((q) => q.id === d.gx); if ((S.day[X.id] || 0) >= X.n || (CH_SV.gem || 0) < X.gem) return; CH_SV.gem -= X.gem; S.day[X.id] = (S.day[X.id] || 0) + 1; shGot(shGive(X.rw)); return; }
          if (d.pkg) { const P = SH_PKG.find((q) => q.id === d.pkg); shPay(P.nm, P.won, `<div class="pr big">${shIcons(P.rw, 26)}</div>`, () => { const S2 = shS(); if (P.lim === 'once') S2.once[P.id] = 1; else if (P.lim === 'wk') S2.wk[P.id] = 1; else S2.day[P.id] = 1; shGot(shGive(P.rw)); }); return; }
          if (d.mc) { shPay('월간 카드', 5900, `<div class="pr big">${shIcons({ gem: 50 }, 26)}</div><small>30일 동안 매일 💎10</small>`, () => { const S2 = shS(); S2.mc = Math.max(Date.now(), S2.mc || 0) + 30 * 864e5; S2.mcC = shDay(); shGot(shGive({ gem: 60 })); }); return; }
          if (d.mcc) { if (!shMc() || S.mcC === shDay()) return; S.mcC = shDay(); shGot(shGive({ gem: 10 })); return; }
          if (d.lf) { shPay('평생 카드', 29000, `<div class="pr big">${shIcons({ gem: 150 }, 26)}</div><small>매일 💎15 · 광고 없이 보상</small>`, () => { const S2 = shS(); S2.life = 1; S2.lfC = shDay(); shGot(shGive({ gem: 165 })); }); return; }
          if (d.lfc) { if (!S.life || S.lfC === shDay()) return; S.lfC = shDay(); shGot(shGive({ gem: 15 })); return; }
          if (d.ps) { shPay('프리미엄 패스', 19000, `<small>영구 · 클리어 · 소탕 보상 +50%<br>클리어할 때마다 💎5</small>`, () => { shS().pass = 1; chSave(); shTop(); shopSheet(); swPop('<div class="t">프리미엄 패스 적용!</div>'); }); return; }
          if (d.buy !== 'en') return; const k = chEnBuyN(); if (k >= CH_SHOP_P.length) return; const p = CH_SHOP_P[k]; if ((CH_SV.gem || 0) < p) return;
          CH_SV.gem -= p; CH_SV.enBuy.n++; shGot(shGive({ en: CH_SHOP_EN })); }); };
