import pathlib
s = pathlib.Path('c1479.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
i = s.index("  const CH_CG_DL = {"); j = s.index("};", i) + 2
rep(s[i:j], """  const CH_CG_DL = {   /* c1480: 돋보기 — 유저용 설명만 (짧게) */
    wrestler: '각성 주사로 덩치 좀비가 되면, 각성 주사에서 해금된 모든 무기 특성이 +2단계 올라갑니다.',
    homeless: '주변 적에게 초당 1 데미지를 줍니다. 기계와 건물도 데미지를 받습니다.',
    madsci: '분열세포 확률이 20% 올라갑니다.<br><br>새끼 좀비의 산성 폭발 확률이 20% 올라갑니다.',
    gun: '20초마다 한 번씩 내 공격력의 3배 데미지로 원거리 공격을 가합니다.<br><br>테이저건에서 해금된 모든 무기 특성이 +1단계 올라갑니다.',
    tycoon: '현금을 사용할 때 10% 확률로 보석 1개를 얻습니다.<br><br>현금에서 해금된 모든 무기 특성이 +1단계 올라갑니다.',
    chemist: '보호가스에서 해금된 모든 무기 특성이 +1단계 올라갑니다.<br><br>보호가스 안에 있는 동안 다른 무기의 쿨타임 회복 속도가 50% 상승합니다.',
    champ: '일반 공격이 10% 확률로 적을 2초 동안 기절시킵니다. 보스도 기절합니다.',
    fighter: '분노 바이러스에서 해금된 모든 무기 특성이 +2단계 올라갑니다.',
    shoes: '덮치기 거리가 1.5배로 늘어납니다.<br><br>적의 근접 공격을 10% 확률로 회피합니다.',
    inventor: '무기를 얻을 때 확률로 강화된 상태로 얻습니다.<br>1단계 30% · 2단계 15% · 3단계 5%' };""")
pathlib.Path('c1480_patch.py').write_text('C1480_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
