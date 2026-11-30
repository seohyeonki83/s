import pathlib
s = pathlib.Path('c697.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor)); i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]

# c698: 장비 14종 · 무기 5종 설명 새 문구 — 카드 한 줄 · 획득창 · 자세히 · 지금/다음 · 강화제 효과
# 1. 획득창 — 한 줄만 (강화 시 줄 없음)
rep("    return `<div class=\"main\">${t[0]}${t[2] ? '<br>' + t[2] : ''}</div><div class=\"up\"><span style=\"display:inline-block;width:1.15em;vertical-align:-0.22em;margin-right:4px\">${IC.tool}</span>${t[1]}</div>`;",
    "    if (CHAPTER) return `<div class=\"main\">${t[0]}</div>`;   // c698: 획득창 = 한 줄\n    return `<div class=\"main\">${t[0]}${t[2] ? '<br>' + t[2] : ''}</div><div class=\"up\"><span style=\"display:inline-block;width:1.15em;vertical-align:-0.22em;margin-right:4px\">${IC.tool}</span>${t[1]}</div>`;")
# 2. 지금 / 다음 (별 · '강화 뒤' 없음) + 강화제 효과
L = line("  const lvText = (kind) => { const n = lv(kind); if (!CHAPTER)")
rep(L, "  const lvText = (kind) => { const n = lv(kind); if (!CHAPTER) return `지금 (강화 ${n}단계): ${statLine(kind, n)}<br>다음 강화: ${statLine(kind, n + 1)}`; const max = n >= chLvMax(kind); return `지금: ${statLine(kind, n)}` + (max ? '' : `<br>다음: ${statLine(kind, n + 1)}`) + chEuTail(kind); };   /* c698 */")
rep("      (max ? `지금${starTag(n, kind)} (최대): ${statLine(kind, n)}` : `지금${starTag(n, kind)}: ${statLine(kind, n)}<br>${kind === 'bag' ? '획득 뒤' : '강화 뒤'}${starTag(n + 1, kind)}: ${statLine(kind, n + 1)}`) + chEuTail(kind) + `</div></div>`;",
    "      (max ? `지금: ${statLine(kind, n)}` : `지금: ${statLine(kind, n)}<br>다음: ${statLine(kind, n + 1)}`) + chEuTail(kind) + `</div></div>`;   /* c698 */")
rep("const n = lv(k), now = chHas(k) ? lvText(k) : `획득 시: ${statLine(k, 0)}` + chEuTail(k);", "const n = lv(k), now = chHas(k) ? lvText(k) : `지금: ${statLine(k, 0)}` + chEuTail(k);   /* c698 */")
# 3. 강화제 효과 줄 — 지금 값만
L = line("  const chEuTail = (k) => {")
i = s.index(L); j = s.index("  const chTzNm = (n) =>")
rep(s[i:j], r'''  const chEuTail = (k) => {                    // c698: 강화제 효과 — 아웃게임 강화로 정해진 지금 값만 (판 안에서는 안 변한다)
    if (!CHAPTER) return ''; let t = '';
    if (k === 'bomb') t = `산성 지속 ${chEuF(chEuLin('bomb_dur', 4, 7))}초` + (chEu('bomb_stk') ? ` · 느려짐 ${chEuF(chEuNew('bomb_stk', 10, 80))}%` : '');
    else if (k === 'taser') t = `감전 시간 ${chEuF(chEuLin('taser_dur', 1, 6))}초` + (chEu('taser_mal') ? ` · 오작동 확률 ${chEuF(chEuNew('taser_mal', 5, 25))}%` : '');
    else if (k === 'cash') t = `유혹 ${chEuF(chEuLin('cash_str', 3, 8))}초` + (chEu('cash_mach') ? ` · 기계 유혹 ${chEuF(chEuNew('cash_mach', 1, 5))}초` : '');
    else if (k === 'mutate' || k === 'awaken') { const a = chEu(k + '_mon'), b = chEu(k + '_mut'); t = [a ? `덩치 좀비 힘 +${chEuF(0.3 * a)} · 히드라 좀비 사거리 ×${(1 + 0.05 * a).toFixed(2)}` : '', b ? `덩치 좀비 스플래시 데미지 ×${b} · 히드라 좀비 회피 ${chEuF(chEuNew(k + '_mut', 5, 30))}%` : ''].filter(Boolean).join(' · '); }
    return t ? `<br><span style="color:#7fdca6">강화제 효과: ${t}</span>` : ''; };
''')
# 4. 카드 — 한 줄 설명만 (수치 없음)
rep("<div class=\"ds\" style=\"margin-top:8px\">${has ? (k === 'bag' ? '하나 더 획득' : '강화') : CH_BRIEF[k]}</div>", "<div class=\"ds\" style=\"margin-top:8px\">${CH_BRIEF[k]}</div>")
# 5. 이름 · 문구 · 수치 (n = 강화 단계 0 ~ 10 — 장비는 반씩 쪼갠 효과 단계 e = n / 2)
NEW = r'''
  {   // c698: 장비 · 무기 새 문구 (카드 · 획득창 · 자세히 · 지금/다음)
    ITEM.rage.name = '가속 바이러스'; ITEM.revive.name = '줄기세포';
    const T = {   // [카드, 획득창, 자세히, 지금/다음 (n = 강화 단계)]
      book: ['무기 쿨타임 단축', '모든 사용 무기의 쿨타임 감소', '내가 사용하는 모든 무기의 쿨타임이 감소합니다.', (n) => `무기 쿨타임 -${chEuF(5 + 9 * n / 2)}%`],
      bag: ['사용 가능 무기 +1', '사용할 수 있는 무기가 하나 늘어납니다.', () => `현재 ${chToolCap()}개의 무기를 사용할 수 있습니다.`, (n) => `무기 ${Math.min(5, 2 + n)}개 사용 가능`],
      rage: ['30초마다 동료 한 명 가속화', '30초마다 동료 한 명의 공격 속도가 상승합니다.', '30초마다 동료 한 명의 공격 속도가 상승합니다.', (n) => `${chEuF(10 + 10 * n / 2)}% 가속`],
      crowbar: ['건물·사물 피해 증가', '나와 동료들이 건물과 사물을 더 잘 부숩니다.', '나와 동료들이 문, 벽, 금고, 차 등의 사물을 더 잘 부숩니다.', (n) => `피해 +${chEuF(15 * (1 + n / 2))}%`],
      vest: ['총격 피해와 밀림 감소', '총격 데미지가 감소하고, 총격에 밀리지 않습니다.', '총격 등의 원거리 피해가 줄어들고, 총격에 의해 뒤로 쉽게 밀리지 않습니다.', (n) => `원거리 피해 -${chEuF(10 * (1 + n / 2))}% · 밀림 저항 ${1 + n}`],
      shoes: ['나와 동료들의 이동속도 증가', '나와 동료들의 이동속도 증가', '나와 동료들의 이동속도 증가', (n) => `이동속도 +${chEuF(5 * (1 + n / 2))}%`],
      catalyst: ['변이된 좀비들의 공격력과 체력 증가', '동료와 내가 변이됐을 때 공격력과 체력이 상승합니다.', '동료와 내가 변이됐을 때 공격력과 체력이 상승합니다.', (n) => `공격력·체력 +${chEuF(5 * (1 + n / 2))}%`],
      blood: ['내 최대 체력 증가', '내 최대 체력 증가', '내 최대 체력 증가', (n) => `내 최대 체력 +${chEuF(12 * (1 + n / 2))}%`],
      revive: ['되살아남', '되살아납니다. 재사용까지 2분이 걸립니다.', () => { const c = Math.round(120 * Math.pow(0.9, lvE('revive'))), m = Math.floor(c / 60), q = c % 60; return `체력이 가득 찬 채로 되살아납니다. 다시 쓰려면 재사용까지 ${m ? m + '분' : ''}${m && q ? ' ' : ''}${q ? q + '초' : ''}${q ? '가' : '이'} 걸립니다.`; }, (n) => `쿨타임 ${Math.round(120 * Math.pow(0.9, n / 2))}초`],
      teeth: ['감염 속도·회복량 증가', '인간을 덮쳐 감염시키는 시간이 줄고 체력 회복량이 늘어납니다.', '인간을 덮쳐 감염시키는 시간이 줄고 체력 회복량이 늘어납니다.', (n) => `감염 속도 +${Math.round(80 / 6 * (1 + n / 2))}% · 회복량 +${chEuF(5 * (1 + n / 2))}%`],
      acid: ['동료가 죽으면서 폭발', '동료들이 전사할 때 폭발하며 산성피를 뿌립니다.', '동료들이 죽을 때 폭파하며 데미지를 입히고, 산성피에 묻은 적은 지속 데미지를 입습니다.', (n) => `터질 확률 ${chEuF(30 + 10 * n / 2)}% · 폭파 데미지 ${Math.round(3 + 7 * (n / 2) / 5) * HPK}`],
      acidp: ['산성 도트 데미지 증가', '산성 피해를 입은 적이 더 강한 지속 데미지를 입습니다.', '산성 폭발과 산성 자폭 스위치가 주는 지속 피해가 강해집니다.', (n) => `산성 도트 +${chEuF(1 + n / 2)}`],
      parasite: ['감염 시 작은 좀비 추가', '인간이 좀비가 될 때 20% 확률로 작은 좀비가 만들어집니다.', '인간이 좀비가 될 때 20% 확률로 작은 좀비가 만들어집니다. 작은 좀비는 3분의 1의 능력치를 가집니다.', (n) => `확률 ${chEuF(20 + 5 * n / 2)}%`],
      linger: ['지속 시간 증가', '테이저건, 현금, 자폭 스위치, 산성 폭발의 효과가 더 오래 지속됩니다.', '테이저건, 현금, 자폭 스위치, 산성 폭발의 효과가 더 오래 지속됩니다.', (n) => `감전·산성·유혹 시간 +${chEuF(5 * (1 + n / 2))}%`],
      cash: ['적들의 정신을 흔듭니다.', '인간들이 돈에 현혹되어 달려듭니다.', '인간들이 돈에 현혹되어 달려듭니다. 훈련된 인간은 유혹에 강합니다.', (n) => `알아채는 거리 ${chEuF(chCashR(Math.min(10, n)))}칸`],
      taser: ['적을 감전시킵니다.', '대상을 일정시간 감전시켜 못 움직이게 합니다.', '대상을 일정시간 감전시켜 못 움직이게 합니다. 장탄 3발.', (n) => `${chEuF(1 + 0.5 * Math.min(10, n))}명 감전`],
      bomb: ['동료 하나가 자폭합니다.', '동료 하나가 자폭하여 지속 데미지를 입힙니다.', '동료 하나가 자폭하여 지속 데미지를 입힙니다.', (n) => `폭발 범위 ${chEuF(1.7 + 0.3 * Math.min(10, n) + 0.085 * chTrait('bomb'))}칸`],
      awaken: ['내가 변이합니다.', '충전한 시간만큼 내가 변이하며 체력을 회복합니다. 가득 충전하는데 40초가 걸립니다.', '충전한 시간만큼 내가 변이하며 체력을 회복합니다. 가득 충전하는데 40초가 걸립니다.', (n) => `최대 변이 시간 ${chEuF(chMutT10(n))}초`],
      mutate: ['동료 하나를 변이시킵니다.', '동료 하나가 일정 시간 변이합니다.', '동료 하나가 일정 시간 변이합니다.', (n) => `변이 시간 ${chEuF(chMutT10(n))}초`],
    };
    for (const k of Object.keys(T)) { const [c, g, d, v] = T[k]; CH_BRIEF[k] = c; ITEM_TEXT[k] = [g]; if (typeof d === 'function') Object.defineProperty(CH_DETAIL, k, { get: d, configurable: true, enumerable: true }); else CH_DETAIL[k] = d; CH_STAT[k] = v; }
  }
'''
rep('  function chUpPool() {', NEW.lstrip('\n') + '  function chUpPool() {')
pathlib.Path('c698_patch.py').write_text('C698_R = ' + repr(R) + '\n'); print(len(R))
