import pathlib
s = pathlib.Path('c1385.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
# ── c1386: 타입 B 2단계 — 진압대 (경계부터 15초마다 60점 한 팀 · 내 단락 북쪽 끝에서) · 보스 공간 안에선 출동 시계 정지 ──
rep(r"""chB = { base, inside: cores, cores, cz, entered: false, inN, T: 0, lim: CH_TB_LIM[CH_DIF] };""",
    r"""chB = { base, inside: cores, cores, cz, entered: false, inN, T: 0, lim: CH_TB_LIM[CH_DIF], zi: CH_MAP.zones.length - 1, hold: false, sqT: 0, sqN: 0 };""")
rep(r"""  const chTbLeft = () =>""",
    r"""  const CH_TB_SQ_T = 15, CH_TB_SQ_P = 60;   /* c1386: 진압대 — 15초마다 60점 (한계 도전 점수표) */
  function chTbZone() {                         // c1386: 내가 있는 단락 — 건널목에 올라선 순간부터 다음(북쪽) 단락으로 친다
    const o = chClass(me.foot.x, me.foot.z, chBarTmp);
    if (o.corr >= 0 && !o.land) return CH_MAP.passes2[o.corr].za;
    return o.zone >= 0 ? o.zone : chB.zi;
  }
  function chTbSquadAt() {                      // 진압대가 나오는 자리 — 내 단락 북쪽 끝: 다음 건널목 바리케이드 바로 앞(남쪽) · 마지막 단락이면 보스 공간 바로 앞
    const zi = Math.max(1, chB.zi), X = chBar && chBar.X.find((q) => q.P.zb === zi);
    if (X) return chBarXZ(X, -(CH_BAR_ROW0 - 1.6 - rand(0, 1.2)), rand(-(CH_BAR_HALF - 1.2), CH_BAR_HALF - 1.2));
    const R = CH_MAP.zones[1]; return [(R[0] + R[2]) / 2 + rand(-6, 6), R[1] + CH_MAP.ring / 2 + rand(-0.8, 0.8)];
  }
  function chTbSquad() {                        // 60점짜리 한 팀 (랜덤 조합) — 나를 쫓아온다
    const T = CH_LIM_HUM.concat(CH_LIM_MAC.filter((k) => k !== 'drone')), G = chLimMakeG(T, null, CH_TB_SQ_P), [bx, bz] = chTbSquadAt(); chB.sqN++; chB.sqLast = { u: G.u.slice(), s: G.s, x: bx, z: bz, zi: chB.zi };
    G.u.forEach((t, i) => { let x = bx + (i - (G.u.length - 1) / 2) * 0.9, z = bz + rand(-0.5, 0.5); if (!freeSpot(x, z, null) || spaceOf(x, z)) { x = bx; z = bz; }
      const c = addCitizen(x, z, square(x, z), t === 'red' || t === 'orange' ? 'attacker' : t === 'sg' ? 'police' : t); if (t === 'red') chVig(c); else if (t === 'sg') chMakeSg(c);
      c.met = true; c.sleep = false; c.mopHunt = true; c.noMaster = true; c.master = null; c.tbSq = chB.sqN; c.tbT = t; });
  }
  const chTbLeft = () =>""")
rep(r"""    if (!chB.entered && chB.inN(me.foot.x, me.foot.z)) chB.entered = true;
    if (!chSf.won && chB.cores.every(""",
    r"""    if (!chB.entered && chB.inN(me.foot.x, me.foot.z)) chB.entered = true;
    if (isZombie(me)) { chB.zi = chTbZone(); chB.hold = chB.inN(me.foot.x, me.foot.z); }   /* c1386: 보스 공간 안 = 출동 시계 전부 정지 (제한 시간 · 무기 쿨타임은 그대로 흐른다) */
    if (chSf.on && !chSf.won && !chRunOver && !chB.hold && isZombie(me) && (chB.sqT += dt) >= CH_TB_SQ_T) { chB.sqT -= CH_TB_SQ_T; chTbSquad(); }
    if (!chSf.won && chB.cores.every(""")
rep("""    chCopTick();   // c189
""",
    """    chCopTick();   // c189
    if (CH_TYPEB && chB && chB.hold) return;   /* c1386: 타입 B — 보스 공간 안에선 경찰 · 로봇 출동 시계 정지 */
""")
import pathlib; pathlib.Path('c1386_patch.py').write_text('C1386_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
