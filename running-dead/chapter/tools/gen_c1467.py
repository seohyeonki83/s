import pathlib
s = pathlib.Path('c1466.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# 촉매제 아이콘: 청록 → 노랑 (장비와 헷갈리지 않게)
rep('''<path d="M8.2 15h7.6l2 3.5a1 1 0 0 1-.9 1.5H7.1a1 1 0 0 1-.9-1.5z" fill="#35d6c8"/><circle cx="10" cy="17.5" r="1" fill="#eafffb"/><circle cx="14" cy="18.2" r=".8" fill="#eafffb"/>''',
    '''<path d="M8.2 15h7.6l2 3.5a1 1 0 0 1-.9 1.5H7.1a1 1 0 0 1-.9-1.5z" fill="#ffd34d"/><circle cx="10" cy="17.5" r="1" fill="#fff8d6"/><circle cx="14" cy="18.2" r=".8" fill="#fff8d6"/>''')
# 확률 막대의 촉매제 부분도 노랑
rep('''repeating-linear-gradient(135deg,#35d6c8 0 6px,#1fa79b 6px 12px)''', '''repeating-linear-gradient(135deg,#ffd34d 0 6px,#e0a91c 6px 12px)''')
# 촉매제 줄: 이름 · 설명 없애고 아이콘만
rep('''<div class="fzc">${CH_CAT_I(24)}<div style="flex:1;min-width:0"><div style="font:900 14px system-ui">융합 촉매제</div><div class="k2" style="font-size:11px">1개에 +10% · 보유 ${have}</div></div>''',
    '''<div class="fzc">${CH_CAT_I(32)}<div style="flex:1"></div>''')
rep('<span style="font:900 15px system-ui">성공 확률</span>', '<span style="font:900 15px system-ui;margin-right:8px;white-space:nowrap">성공 확률</span>')
rep('<span><span class="k2" style="margin-right:6px">기본', '<span style="white-space:nowrap"><span class="k2" style="margin-right:5px;font-size:12px">기본')
pathlib.Path('c1467_patch.py').write_text('C1467_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
