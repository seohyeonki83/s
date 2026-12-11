"""뚝딱 공병대 — 폰 홈 화면용 껍데기(문지기 index.html · manifest · 아이콘) 만들기.  사용: python3 tools/make_shell.py
게임 본체는 app/game.html 하나. 문지기는 켤 때마다 game.html을 새로 받아 온다 (러닝데드 · 더 몬스터와 같은 방식)."""
import json, pathlib
from PIL import Image, ImageDraw
out = pathlib.Path(__file__).resolve().parent.parent / 'app'
NAME = '뚝딱 공병대'; BG = '#1f1f23'
game = (out / 'game.html').read_text(encoding='utf8')
head = game[:game.index('<title>')] + f'<title>{NAME}</title>\n<style>html, body {{ margin: 0; height: 100%; background: {BG}; }}</style>\n</head>\n<body>'
(out / 'index.html').write_text(head + """
<script>
fetch('game.html?t=' + Date.now(), { cache: 'no-store' }).then(function (r) { if (!r.ok) throw 0; return r.text(); })
  .then(function (t) { document.open(); document.write(t); document.close(); })
  .catch(function () { location.replace('game.html'); });
</script>
</body>
</html>
""", encoding='utf8')
(out / 'manifest.webmanifest').write_text(json.dumps({
    'name': NAME, 'short_name': NAME, 'start_url': './', 'scope': './', 'display': 'fullscreen', 'orientation': 'portrait',
    'background_color': BG, 'theme_color': BG,
    'icons': [{'src': 'icon-192.png', 'sizes': '192x192', 'type': 'image/png'}, {'src': 'icon-512.png', 'sizes': '512x512', 'type': 'image/png'}],
}, ensure_ascii=False, indent=2), encoding='utf8')
def icon(n):                       # 짙은 녹색 바탕에 노란 공병 안전모 + 망치 + 벽돌
    k = 4; S = n * k; im = Image.new('RGB', (S, S), (22, 32, 26)); d = ImageDraw.Draw(im)
    u = S / 100
    for r in range(3):             # 아래 벽돌 줄
        for c in range(-1, 6):
            x0 = c * 22 * u + (11 * u if r % 2 else 0) + 2 * u; y0 = (70 + r * 10) * u
            d.rectangle([x0, y0, x0 + 20 * u, y0 + 8 * u], fill=(150, 120, 90))
    d.pieslice([22 * u, 22 * u, 78 * u, 78 * u], 180, 360, fill=(240, 196, 40))     # 안전모
    d.rectangle([16 * u, 48 * u, 84 * u, 56 * u], fill=(220, 172, 28))
    d.rectangle([46 * u, 22 * u, 54 * u, 50 * u], fill=(255, 220, 90))
    d.polygon([(60 * u, 8 * u), (66 * u, 4 * u), (90 * u, 40 * u), (84 * u, 44 * u)], fill=(167, 122, 74))  # 망치 자루
    d.polygon([(52 * u, 14 * u), (70 * u, 2 * u), (76 * u, 11 * u), (58 * u, 23 * u)], fill=(190, 195, 205))  # 망치 머리
    return im.resize((n, n), Image.LANCZOS)
for n in (180, 192, 512): icon(n).save(out / f'icon-{n}.png')
ver = game.split("const VER = '")[1].split("'")[0]
(out / 'version.txt').write_text(ver + '\n')
print('app/', sorted(p.name for p in out.iterdir()), ver)
