import pathlib
s = pathlib.Path('c1307.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("=> 4 + 0.2 * L + 0.2 * Math.max(0, Math.min(10, n));   /* c1236", "=> 4 + 0.5 * L /* c1308: 무기 강화 0 → +5초 */ + 0.2 * Math.max(0, Math.min(10, n));   /* c1236")
rep("유혹, 부패가스, 분노 바이러스 시간이", "유혹, 재생가스, 분노 바이러스 시간이")
rep('"linger": "테이저건, 현금, 부패가스, 분노 바이러스,', '"linger": "테이저건, 현금, 재생가스, 분노 바이러스,')
rep("'테이저건, 현금, 부패가스, 분노 바이러스, 산성 자폭 스위치, 산성 폭발의 효과가 더 오래 지속됩니다.', '테이저건, 현금, 부패가스, 분노 바이러스,", "'테이저건, 현금, 재생가스, 분노 바이러스, 산성 자폭 스위치, 산성 폭발의 효과가 더 오래 지속됩니다.', '테이저건, 현금, 재생가스, 분노 바이러스,")
pathlib.Path('c1308_patch.py').write_text('C1308_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
