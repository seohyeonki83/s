import pathlib
s = pathlib.Path('c703.mjs').read_text()
a = '''<span style="width:20px;height:20px;border-radius:6px;border:2px solid ${cx ? '#ff5a5a' : dn ? '#5fd38f' : '#4a5668'};background:${cx ? '#4a1518' : dn ? '#2e9e5b' : 'transparent'};display:flex;align-items:center;justify-content:center;font:900 13px system-ui;flex:none;color:${cx ? '#ff6b6b' : '#fff'}">${cx ? '✕' : dn ? '✓' : ''}</span>'''
assert s.count(a) == 1
# c704: 클리어 · 실패 창 서브 미션 — 공식 마름모 (달성하면 노랗게 채움 · 졌으면 빈 마름모)
R = [(a, '''<span style="display:flex;flex:none">${CH_DIA(dn && !lost, 20)}</span>''')]
b = "color:${dn && !lost ? '#fff' : '#8a93a3'}\">"
if s.count(b) == 1: R.append((b, "color:${dn && !lost ? '#ffd34d' : '#8a93a3'}\">"))
c = "R.push(['🎖', '서브 미션 '"
assert s.count(c) == 1; R.append((c, "R.push([`<span style=\"display:inline-flex\">${CH_DIA(true, 18)}</span>`, '서브 미션 '"))
pathlib.Path('c704_patch.py').write_text('C704_R = ' + repr(R) + '\n'); print(len(R))
