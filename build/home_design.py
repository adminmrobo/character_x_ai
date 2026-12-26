"""첫 화면(index*.html 7개 언어)에 표지·편 카드 디자인을 입힌다.
글은 새로 쓰지 않고 페이지에 있던 문장을 그대로 옮긴다. 이미 바뀐 페이지는 건너뛴다.
쓰는 법: python3 build/home_design.py <두 트랙 저장소가 있는 폴더> <Galmuri11-Bold.ttf>
"""
import re, sys, html
from pathlib import Path
from PIL import Image
from fontTools.ttLib import TTFont
from fontTools import subset
ROOT = Path(__file__).resolve().parent.parent
SRC, FONT = Path(sys.argv[1]), sys.argv[2]
OUT = ROOT / 'assets/home'
BASE = 'https://adminmrobo.github.io/character_x_ai/'
def pic(src, name, w):
    im = Image.open(src).convert('RGB')
    im.resize((w, w * 9 // 16), Image.LANCZOS).save(OUT / name, quality=84, method=6)
C, G = SRC / 'character_x_ai_classify/assets/img', SRC / 'character_x_ai_generate/assets/img'
pic(C / 'c1/cover_track.webp', 'track_c.webp', 1200); pic(G / 'g1/cover_track.webp', 'track_g.webp', 1200)
pic(G / 'g5/cover_p7.webp', 'ending.webp', 1000)
for i in range(6):
    pic(C / f'c{i}/cover_index.webp', f'c{i}.webp', 800); pic(G / f'g{i}/cover_index.webp', f'g{i}.webp', 800)
og = Image.new('RGB', (1200, 630), 'white')   # 공유 미리보기: 두 트랙 표지의 가운데를 반씩
for k, f in enumerate((C / 'c1/cover_track.webp', G / 'g1/cover_track.webp')):
    im = Image.open(f).convert('RGB'); s = 630 / im.height; im = im.resize((round(im.width * s), 630), Image.LANCZOS)
    x = (im.width - 596) // 2; og.paste(im.crop((x, 0, x + 596, 630)), (k * 604, 0))
og.save(OUT / 'og.jpg', quality=86)

pages = sorted(ROOT.glob('index*.html'))
cmap = TTFont(FONT).getBestCmap()
used = set('0123456789')
for p in pages:
    s = p.read_text(encoding='utf-8')
    title = html.unescape(re.search(r'<h1>(.*?)</h1>', s)[1])
    pixel = all(ord(c) in cmap for c in title)
    if pixel: used |= set(title)
    if '<div class="tracks">' not in s: print('건너뜀', p.name); continue
    m = re.search(r'<div class="tracks">.*?</ol></div>\n</div>\n<p class="note">(.*?)</p>', s, re.S)
    heads = re.findall(r'<h3><a href="(.*?)">(.*?)</a><span class="badge">(.*?)</span></h3><p>(.*?)</p>', m[0])
    lis = [(u, *t.split(' — ', 1)) for u, t in re.findall(r'<li><a href="(.*?)">(.*?)</a></li>', m[0])]
    assert len(heads) == 2 and len(lis) == 12, p.name
    # '분류 0 → 생성 0'에서 트랙 짧은 이름을 가져온다
    order = re.split(r'[:：]', m[1], maxsplit=1)[1].split('→')
    short = [re.sub(r'\s*0\s*$', '', x).strip() for x in order[:2]]
    short = [x[0].upper() + x[1:] for x in short]
    hero = '<div class="duo">' + ''.join(
        f'<a class="trk {k}" href="{u}"><img src="assets/home/track_{k}.webp" width="1200" height="675" alt=""><span class="trk-t"><b>{t}</b><i>{b}</i></span><span class="trk-d">{d}</span></a>'
        for k, (u, t, b, d) in zip('cg', heads)) + '</div>'
    rows = ''
    for i in range(6):
        a, b = lis[i], lis[i + 6]
        assert a[1] == b[1], (p.name, a, b)
        cards = ''.join(f'<a class="ep {k}" href="{x[0]}"><img src="assets/home/{k}{i}.webp" width="800" height="450" loading="lazy" alt=""><span class="ep-t"><em>{n} {i}</em><b>{x[2]}</b></span></a>'
                        for k, x, n in zip('cg', (a, b), short))
        rows += f'<li><h3><span class="num">{i}</span>{a[1]}</h3><div class="pair">{cards}</div></li>\n'
    s = s.replace(m[0], f'<p class="order">{m[1]}</p>\n<ol class="eps" start="0">\n{rows}</ol>')
    s = s.replace('</div></header>', hero + '\n</div></header>', 1)
    s = s.replace('<main class="wrap">\n<p>', '<main class="wrap">\n<p class="lead">', 1)
    # 결말: 그림을 옆에 놓는다
    e = re.search(r'(<div class="out" id="demoA-out".*?</p>\n)(<h2>.*?</h2>)\n(<p>.*?</p>\n<p>.*?</p>)\n<table.*?>\n(.*?)</table>', s, re.S)
    tb = re.sub(r' style="[^"]*"', '', e[4])
    s = s.replace(e[0], f'{e[1]}{e[2]}\n<div class="end"><img src="assets/home/ending.webp" width="1000" height="562" loading="lazy" alt=""><div>{e[3]}</div></div>\n<div class="tbl"><table>\n{tb}</table></div>')
    s = re.sub(r'(<style>\n:root\{--ink.*?</style>)', '<link rel="stylesheet" href="assets/home/home.css">', s, count=1, flags=re.S)
    t, d = (re.search(x, s)[1] for x in (r'<h1>(.*?)</h1>', r'<p class="sub">(.*?)</p>'))
    q = lambda x: x.replace('"', '&quot;')
    s = s.replace('<!-- lab-kg:head -->', f'<meta name="description" content="{q(d)}">\n<meta property="og:type" content="website">\n<meta property="og:title" content="{q(t)}">\n<meta property="og:description" content="{q(d)}">\n<meta property="og:image" content="{BASE}assets/home/og.jpg">\n<meta property="og:url" content="{BASE}{"" if p.name == "index.html" else p.name}">\n<meta name="twitter:card" content="summary_large_image">\n\n<!-- lab-kg:head -->', 1)
    if pixel: s = s.replace('<h1>', '<h1 class="px">', 1)
    p.write_text(s, encoding='utf-8'); print('바꿈', p.name, short, '픽셀 제목' if pixel else '기본 제목')
o = subset.Options(); o.flavor = 'woff2'; f = subset.load_font(FONT, o)
z = subset.Subsetter(o); z.populate(unicodes=[ord(c) for c in used]); z.subset(f)
subset.save_font(f, str(OUT / 'title.woff2'), o)
