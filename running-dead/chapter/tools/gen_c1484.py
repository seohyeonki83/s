import pathlib, json
s = pathlib.Path('c1483.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# 11번째 캐릭터: 현상수배범 — 히드라 강화(사거리 · 회피) +2
rep("inventor: ['괴짜 발명가', '렌치'] };", "inventor: ['괴짜 발명가', '렌치'], wanted: ['현상수배범', '족쇄 쇠공'] };   /* c1484: 11번째 */")
rep("CH_CG_FR = ['shoes', 'wrestler', 'chemist', 'madsci', 'fighter', 'tycoon', 'champ', 'gun'];", "CH_CG_FR = ['shoes', 'wanted', 'wrestler', 'chemist', 'madsci', 'fighter', 'tycoon', 'champ', 'gun'];")
rep("const CH_CG_D = { wrestler: '각성 주사로 덩치 좀비가 되면 각성 주사 무기 강화 +2',", "const CH_CG_D = { wanted: '각성 주사로 히드라 좀비가 되면 각성 주사 무기 강화 +2', wrestler: '각성 주사로 덩치 좀비가 되면 각성 주사 무기 강화 +2',")
rep("    wrestler: '각성 주사로 덩치 좀비가 되면, 각성 주사에서 해금된 모든 무기 특성이 +2단계 올라갑니다.',", "    wrestler: '각성 주사로 덩치 좀비가 되면, 각성 주사에서 해금된 모든 무기 특성이 +2단계 올라갑니다.',\n    wanted: '각성 주사로 히드라 좀비가 되면, 각성 주사에서 해금된 모든 무기 특성이 +2단계 올라갑니다.',")
rep("if (S.has('wrestler')) (CH_EU.awaken || []).forEach((u, i) => { if (chEuOpen('awaken', i) && /_(spl|pow)$/.test(u.id)) M[u.id] = 2; });",
    "if (S.has('wrestler')) (CH_EU.awaken || []).forEach((u, i) => { if (chEuOpen('awaken', i) && /_(spl|pow)$/.test(u.id)) M[u.id] = 2; });\n    if (S.has('wanted')) (CH_EU.awaken || []).forEach((u, i) => { if (chEuOpen('awaken', i) && /_(rng|eva)$/.test(u.id)) M[u.id] = 2; });   /* c1484: 현상수배범 — 히드라 사거리 · 히드라 회피 +2 */")
rep("chFuseP = (n) => Math.max(10, 50 - 5 * (n - 2));", "chFuseP = (n) => Math.max(5, 50 - 5 * (n - 2));   /* c1484: 11마리째 5% */")
# 그림: 오른발에 족쇄 + 사슬 + 쇠공 (오른쪽 아래 바닥)
LK = [(83, 104, 15), (88, 106.5, 25), (93, 108, 5)]
ART = ('<g clip-path="url(#fc)"><rect x="28" y="51.5" width="64" height="11" fill="#15171c"/><rect x="28" y="51.5" width="64" height="1.6" fill="#3a3f48"/></g>'
  + '<ellipse cx="48.5" cy="57.2" rx="5.6" ry="3.4" fill="#266038" stroke="#000" stroke-width=".8"/><ellipse cx="71.5" cy="57.2" rx="5.6" ry="3.4" fill="#266038" stroke="#000" stroke-width=".8"/>'
  + '<circle cx="48.5" cy="57.4" r="1.6" fill="#e9fff0"/><circle cx="71.5" cy="57.4" r="1.6" fill="#e9fff0"/>'
  + '<path d="M90 55q8-1 12 4M90 58q7 3 9 9" fill="none" stroke="#15171c" stroke-width="3.4" stroke-linecap="round"/>'
  + '<g fill="none" stroke="#2a2f37" stroke-width="3">' + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="3" ry="2" transform="rotate({r} {x} {y})"/>' for x, y, r in LK) + '</g>'
  + '<g fill="none" stroke="#8a95a2" stroke-width="1.2">' + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="3" ry="2" transform="rotate({r} {x} {y})"/>' for x, y, r in LK) + '</g>'
  + '<rect x="72" y="98.5" width="13" height="7" rx="2.2" fill="#5d6773" stroke="#1d2127" stroke-width="1.6"/><rect x="76" y="100.4" width="5" height="3.2" rx="1" fill="#2a2f37"/>'
  + '<circle cx="104" cy="108" r="11" fill="#2d323a" stroke="#0e1013" stroke-width="2"/><path d="M97 103.5a8 8 0 0 1 7-4.5" fill="none" stroke="#fff" stroke-opacity=".45" stroke-width="2.4" stroke-linecap="round"/><circle cx="107.5" cy="112" r="1.6" fill="#11141a"/>')
i = s.index('const CH_CG_P = {'); j = s.index('};', i)
rep(s[i:j + 2], s[i:j] + ', "wanted": ' + json.dumps(ART) + '};')
pathlib.Path('c1484_patch.py').write_text('C1484_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
