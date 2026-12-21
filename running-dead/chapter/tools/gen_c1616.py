import pathlib
s = pathlib.Path('c1615.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("CH_TC = col.t === 'C' /* c1515 */;", "CH_TC = col.t === 'C' /* c1515 */; CH_TD = CH_TC; if (CH_TD) CH_TC_B = 4.78 + 13.166 / 3 * 0.75 /* c1616: 본편 타입 C = 컨펌된 타입 C (집 없는 버전) */;")
rep("CH_TD = nd.dataset.tb === '2'; if (CH_TD) CH_TC_B = 4.78 + 13.166 / 3 * 0.75 /* c1571: 4분의 1 더 줄임 */;", "CH_TD = true; CH_TC_B = 4.78 + 13.166 / 3 * 0.75 /* c1571: 4분의 1 더 줄임 */ /* c1616: C 테스트도 컨펌된 타입 C (집 없는 버전) */;")
pathlib.Path('c1616_patch.py').write_text('C1616_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
