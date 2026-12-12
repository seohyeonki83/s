import pathlib
s = pathlib.Path('c1301.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("chFuryD = chFuryDur(); chFuryT", "chFuryD = chFuryDur() * chLingK() /* c1302: 잔류제 */; chFuryT")
rep("R.push(['지속', s(chFuryDur())]);", "R.push(['지속', s(chFuryDur() * chLingK() /* c1302 */)]);")
rep('"linger": "테이저건, 현금, 재생가스, 산성 자폭 스위치, 산성 폭발의 효과가 더 오래 지속됩니다."', '"linger": "테이저건, 현금, 부패가스, 분노 바이러스, 산성 자폭 스위치, 산성 폭발의 효과가 더 오래 지속됩니다."')
rep("linger: '적이 입은 부정적 효과가 더 오래 갑니다. 감전, 산성(산성 자폭 스위치 · 산성 폭발), 유혹 시간이 늘어납니다. 강화하면 더 오래 갑니다.'", "linger: '감전, 산성(산성 자폭 스위치 · 산성 폭발), 유혹, 부패가스, 분노 바이러스 시간이 늘어납니다. 강화하면 더 오래 갑니다.'")
rep("linger: (n) => `감전·산성·유혹 시간 +${", "linger: (n) => `감전·산성·유혹·가스·분노 시간 +${")
rep("linger: ['지속 시간 증가', '테이저건, 현금, 재생가스, 산성 자폭 스위치, 산성 폭발의 효과가 더 오래 지속됩니다.', '테이저건, 현금, 재생가스, 산성 자폭 스위치, 산성 폭발의 효과가 더 오래 지속됩니다.', (n) => `감전·산성·유혹·가스 시간", "linger: ['지속 시간 증가', '테이저건, 현금, 부패가스, 분노 바이러스, 산성 자폭 스위치, 산성 폭발의 효과가 더 오래 지속됩니다.', '테이저건, 현금, 부패가스, 분노 바이러스, 산성 자폭 스위치, 산성 폭발의 효과가 더 오래 지속됩니다.', (n) => `감전·산성·유혹·가스·분노 시간")
pathlib.Path('c1302_patch.py').write_text('C1302_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
