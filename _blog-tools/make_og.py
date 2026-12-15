"""Make branded 1200x630 social preview images (og:image / twitter:image) for every page.
Usage: python3 _blog-tools/make_og.py [page.html ...]   (no args = all pages)
Writes assets/og/<slug>.jpg and points each page's og:image and twitter:image at it."""
import re, glob, os, sys, base64, html, http.server, threading, functools
from PIL import Image
from playwright.sync_api import sync_playwright

SITE = 'https://cleaningdigital.ca/'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = '/tmp/fnt/node_modules/@fontsource/'
SKIP = {'googlef9831efd9bc9cebc.html'}

def fontcss():
    out = ''
    for fam, d, ws in (('Plus Jakarta Sans', 'plus-jakarta-sans', (600, 700, 800)), ('Inter', 'inter', (400, 500, 600))):
        for w in ws:
            p = F + f'{d}/files/{d}-latin-{w}-normal.woff2'
            if os.path.exists(p):
                out += "@font-face{font-family:'%s';font-weight:%d;src:url(data:font/woff2;base64,%s) format('woff2')}" % (fam, w, base64.b64encode(open(p, 'rb').read()).decode())
    return out

def meta(s, prop):
    m = re.search(r'<meta (?:property|name)="%s" content="([^"]*)"' % re.escape(prop), s)
    return html.unescape(m.group(1)) if m else ''

def info(f, s):
    slug = f[:-5]
    title = meta(s, 'og:title') or re.sub(r'<[^>]+>', '', re.search(r'<title>(.*?)</title>', s, re.S).group(1))
    parts = [p.strip() for p in title.split(' | ')]
    parts = [p for p in parts if p.lower() != 'cleaningdigital'] or parts
    title = parts[0] if slug != 'index' else 'Cleaning company marketing agency in Canada'
    desc = meta(s, 'og:description') or meta(s, 'description')
    blog = '"BlogPosting"' in s
    img = None
    m = re.search(r'class="svc-art[^"]*"[^>]*background-image:url\(([^)]+)\)', s) or re.search(r'background-image:url\((assets/svc/[^)]+)\)', s[:120000])
    if m and not blog: img = m.group(1)
    if not img and blog:
        m = re.search(r'src="(assets/blog/[^"]+-cover\.webp)"', s); img = m.group(1) if m else None
    if not img:
        m = re.search(r'class="ph-s on" src="([^"]+)"', s); img = m.group(1) if m else None
    img = img or 'assets/hero/cleaning-company-marketing-agency-calgary.webp'
    eyebrow = 'Guide for cleaning company owners' if blog else 'Marketing for cleaning companies'
    return slug, title, desc, img, eyebrow

TPL = """<!doctype html><html><head><meta charset="utf-8"><style>%(fonts)s
*{box-sizing:border-box;margin:0}
body{width:1200px;height:630px;background:#fff;font-family:Inter,sans-serif;overflow:hidden;position:relative}
.wrap{position:absolute;inset:0;display:grid;grid-template-columns:1fr 430px;gap:44px;padding:52px 52px 60px 64px}
.l{display:flex;flex-direction:column;min-width:0}
.logo{height:56px;width:auto;align-self:flex-start}
.eb{margin-top:auto;font:700 17px Inter;letter-spacing:.12em;text-transform:uppercase;color:#C8102E}
h1{margin-top:14px;font:800 %(tsize)dpx/1.08 'Plus Jakarta Sans';color:#111;letter-spacing:-.02em;display:-webkit-box;-webkit-line-clamp:4;-webkit-box-orient:vertical;overflow:hidden}
p{margin-top:18px;font:400 22px/1.45 Inter;color:#5c5254;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.ft{margin-top:auto;padding-top:26px;display:flex;align-items:center;gap:22px}
.pill{background:#C8102E;color:#fff;font:700 20px 'Plus Jakarta Sans';padding:14px 26px;border-radius:99px}
.url{font:600 20px Inter;color:#1F1416}
.r{position:relative;border-radius:28px;overflow:hidden;background:%(bg)s url('%(img)s') center/%(fit)s no-repeat}
.r:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(200,16,46,0) 55%%,rgba(142,11,33,.35))}
.bar{position:absolute;left:0;right:0;bottom:0;height:10px;background:linear-gradient(90deg,#C8102E,#8E0B21)}
.dots{position:absolute;right:-60px;top:-60px;width:220px;height:220px;border-radius:50%%;background:#FAF0F1;z-index:-1}
</style></head><body><div class="dots"></div><div class="wrap"><div class="l">
<img class="logo" src="/assets/logo.png" alt="">
<div class="eb">%(eyebrow)s</div><h1>%(title)s</h1><p>%(desc)s</p>
<div class="ft"><span class="pill">Book a free call</span><span class="url">cleaningdigital.ca</span></div>
</div><div class="r"></div></div><div class="bar"></div></body></html>"""

def tsize(t):
    n = len(t)
    return 58 if n <= 34 else 52 if n <= 50 else 46 if n <= 68 else 40

def set_tags(s, url):
    s = re.sub(r'(<meta property="og:image" content=")[^"]*(")', r'\g<1>%s\2' % url, s)
    s = re.sub(r'(<meta name="twitter:image" content=")[^"]*(")', r'\g<1>%s\2' % url, s)
    if 'property="og:image"' not in s:
        s = s.replace('</head>', f'<meta property="og:image" content="{url}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">\n</head>', 1)
    if 'name="twitter:image"' not in s:
        s = s.replace('</head>', f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{url}">\n</head>', 1)
    return s

def run(files=None, port=8790):
    os.chdir(ROOT)
    files = files or sorted(glob.glob('*.html'))
    files = [f for f in files if f not in SKIP]
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    H = functools.partial(Q, directory=ROOT)
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', port), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    fonts = fontcss(); os.makedirs('assets/og', exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(channel='chrome')
        pg = b.new_page(viewport={'width': 1200, 'height': 630})
        pg.route('**/*', lambda r: r.abort() if '127.0.0.1' not in r.request.url else r.continue_())
        for f in files:
            s = open(f).read()
            slug, title, desc, img, eb = info(f, s)
            px = Image.open(img).convert('RGB').getpixel((4, 4))
            art = px[0] > 140 and px[1] < 70 and px[2] < 90
            doc = TPL % dict(bg='rgb%s' % (px,) if art else '#FAF0F1', fit='contain' if art else 'cover', fonts=fonts, title=html.escape(title), desc=html.escape(desc), img='/' + img, eyebrow=eb, tsize=tsize(title))
            open('_og_tmp.html', 'w').write(doc)
            pg.goto(f'http://127.0.0.1:{port}/_og_tmp.html'); pg.wait_for_load_state('networkidle')
            pg.screenshot(path=f'assets/og/{slug}.jpg', type='jpeg', quality=86)
            open(f, 'w').write(set_tags(s, SITE + f'assets/og/{slug}.jpg'))
            print('og', slug)
        b.close()
    os.remove('_og_tmp.html'); srv.shutdown()

if __name__ == '__main__':
    run(sys.argv[1:] or None)
