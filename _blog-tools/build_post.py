"""Publish one blog post on cleaningdigital.ca.

Run from the repo root:  python3 _blog-tools/build_post.py <slug>

Reads _blog-tools/posts/<slug>.json (metadata) and _blog-tools/posts/<slug>.html
(article body). Builds <slug>.html from the shell of an existing post, then:
  - adds the post card to the top of blog.html
  - adds the URL to sitemap.xml and a line to llms.txt (## Blog)
  - makes the OG image assets/og/<slug>.jpg from the cover infographic
  - refreshes the "series" link block in every published post of the same series
    and on the series' service page (internal links both ways)
Safe to re-run for the same slug (it replaces, never duplicates).

posts/<slug>.json fields:
  slug, title (the H1), seo_title (optional <title>, 50-65 chars), description (meta, 140-160 chars), card_text (1-2 sentences for cards),
  category (eyebrow, e.g. "AI Receptionist"), date (YYYY-MM-DD), series (e.g. "ai-receptionist"),
  cover: {"src": "assets/blog/<slug>-cover.webp", "alt": "..."},
  faqs: [["question", "answer html"], ...]   (5-7, answers may contain <a> links)
  keep_reading: ["other-post.html", "other-post-2.html"]   (must already be live)
Body html: everything inside <article> after the cover image. Put <!--FAQ--> where the
FAQ goes and <!--SERIES--> where the "more in this series" box goes.
"""
import json, re, sys, os, html, datetime
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
SITE = 'https://cleaningdigital.ca/'
BASE = 'how-to-list-your-cleaning-business-in-chatgpt.html'  # shell donor (header, footer, blog CSS)
SERIES = {
    'ai-receptionist': {
        'title': 'More on AI receptionists for cleaning companies',
        'service': 'ai-receptionist-for-cleaning-companies.html',
        'service_label': 'AI receptionist and lead chat service',
        'anchor': '<section class="faq-sec">',
        'guides_lead': 'Practical guides for cleaning company owners on answering every call, text and chat.',
    },
    'geo': {
        'title': 'More on AI search (GEO) for cleaning companies',
        'service': 'generative-engine-optimization-for-cleaning-companies.html',
        'service_label': 'Generative engine optimization (GEO) service',
        'anchor': '<section class="faq-sec">',
        'guides_lead': 'Practical guides for cleaning company owners on getting recommended by ChatGPT, Gemini, Perplexity, Copilot and Google AI answers.',
    },
    'booking': {
        'title': 'More on booking systems for cleaning companies',
        'service': 'booking-system-for-cleaning-companies.html',
        'service_label': 'Booking systems for cleaning companies',
        'anchor': '<section class="faq-sec">',
        'guides_lead': 'Practical guides for cleaning company owners on choosing, setting up and running online booking.',
    },
}
ICON = '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>'


def ea(x):
    return html.escape(x, quote=False).replace('"', '&quot;')


def et(x):
    return html.escape(x, quote=False)


def rd(p):
    return open(p, encoding='utf-8').read()


def wr(p, s):
    open(p, 'w', encoding='utf-8').write(s)


def strip(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()


def nice_date(d):
    dt = datetime.date.fromisoformat(d)
    return dt.strftime('%B ') + str(dt.day) + dt.strftime(', %Y')


def page_info(fn):
    s = rd(fn)
    h1 = re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S)
    desc = re.search(r'<meta name="description" content="([^"]*)"', s)
    return strip(h1.group(1)) if h1 else fn, html.unescape(desc.group(1)) if desc else ''


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + '</script>'


def card(fn, title=None, text=None):
    t, d = page_info(fn)
    return (f'<a class="card rv" href="{fn}"><div class="ico">{ICON}</div><h3>{et(title or t)}</h3>'
            f'<p>{et(text or d)}</p></a>')


def published(series):
    out = []
    for f in sorted(os.listdir('_blog-tools/posts')):
        if f.endswith('.json'):
            m = json.load(open('_blog-tools/posts/' + f))
            if m.get('series') == series and os.path.exists(m['slug'] + '.html') and m.get('published'):
                out.append(m)
    out.sort(key=lambda m: m['date'])
    return out


def series_block(series, current_slug):
    cfg = SERIES[series]
    items = [m for m in published(series) if m['slug'] != current_slug]
    lis = ''.join(f'<li><a href="{m["slug"]}.html">{et(m["title"])}</a></li>' for m in items)
    lis += f'<li><a href="{cfg["service"]}">{et(cfg["service_label"])}</a></li>'
    return (f'<div class="bl-series" data-series="{series}"><p class="bl-card-h"><strong>{et(cfg["title"])}</strong></p>'
            f'<ul>{lis}</ul></div>')


SERIES_CSS = ('.bl-series{background:var(--tint);border-left:4px solid var(--accent);border-radius:14px;padding:18px 22px;margin:28px 0}'
              '.article .bl-series ul{margin:8px 0 0}.article .bl-series li{margin:6px 0}'
              '.article .bl-series .bl-card-h{font-family:var(--head);font-weight:700;color:var(--accent-dk);margin:0}')


def build(slug):
    m = json.load(open(f'_blog-tools/posts/{slug}.json'))
    body = rd(f'_blog-tools/posts/{slug}.html')
    assert m['slug'] == slug
    for k in ['title', 'description', 'card_text', 'category', 'date', 'series', 'cover', 'faqs', 'keep_reading']:
        assert k in m, 'missing ' + k
    for fn in m['keep_reading']:
        assert os.path.exists(fn), 'keep_reading target not live: ' + fn
    assert os.path.exists(m['cover']['src']), 'cover missing'
    assert '—' not in body + json.dumps(m), 'em dash found: use commas or full stops'
    url = SITE + slug
    title, desc = m['title'], m['description']
    seo_title = m.get('seo_title') or title
    te, de = ea(seo_title), ea(desc)
    words = len(strip(body).split()) + sum(len(strip(a).split()) + len(q.split()) for q, a in m['faqs'])
    mins = max(4, round(words / 230))
    date_n = nice_date(m['date'])

    # OG image 1200x630 from the cover
    os.makedirs('assets/og', exist_ok=True)
    im = Image.open(m['cover']['src']).convert('RGB')
    w, h = im.size
    th = int(w * 630 / 1200)
    im.crop((0, (h - th) // 2, w, (h - th) // 2 + th)).resize((1200, 630)).save(f'assets/og/{slug}.jpg', 'JPEG', quality=85)
    og = SITE + f'assets/og/{slug}.jpg'

    s = rd(BASE)
    old_slug = BASE[:-5]
    head, rest = s[:s.find('<body')], s[s.find('<body'):]
    head = re.sub(r'<title>.*?</title>', f'<title>{te}</title>', head, flags=re.S)
    head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{de}">', head)
    head = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{te}">', head)
    head = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{de}">', head)
    head = re.sub(r'<meta name="twitter:title" content="[^"]*">', f'<meta name="twitter:title" content="{te}">', head)
    head = re.sub(r'<meta name="twitter:description" content="[^"]*">', f'<meta name="twitter:description" content="{de}">', head)
    head = re.sub(r'<meta property="og:image" content="[^"]*">', f'<meta property="og:image" content="{og}">', head)
    head = re.sub(r'<meta name="twitter:image" content="[^"]*">', f'<meta name="twitter:image" content="{og}">', head)
    head = re.sub(r'<meta property="og:type" content="[^"]*">', '<meta property="og:type" content="article">', head)
    head = re.sub(re.escape(old_slug) + r'(?:\.html)?(?=["#<\s])', slug, head)
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": strip(q), "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in m['faqs']]}
    art_ld = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": title, "description": desc,
              "image": SITE + m['cover']['src'], "mainEntityOfPage": {"@type": "WebPage", "@id": url},
              "datePublished": m['date'], "dateModified": m['date'], "inLanguage": "en-CA",
              "articleSection": m['category'], "wordCount": words,
              "author": {"@id": SITE + "about#nakul-chandra"}, "publisher": {"@id": SITE + "#organization"}}
    bc_ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "blog"},
        {"@type": "ListItem", "position": 3, "name": title, "item": url}]}
    lds = list(re.finditer(r'<script type="application/ld\+json">.*?</script>\s*', head, re.S))
    head = head[:lds[0].start()] + ld(art_ld) + ld(faq_ld) + ld(bc_ld) + '\n' + head[lds[-1].end():]
    if 'bl-series{' not in head:
        head = head.replace('</style>', SERIES_CSS + '</style>', 1)

    # hero
    rest = re.sub(r'(<div class="crumbs"><a href="(?:index\.html|/)">Home</a> / <a href="blog(?:\.html)?">Blog</a> / )[^<]*(</div>)',
                  lambda x: x.group(1) + et(m['category']) + x.group(2), rest, count=1)
    rest = re.sub(r'<span class="eyebrow">[^<]*</span><h1 style="max-width:24ch">.*?</h1>',
                  lambda x: f'<span class="eyebrow">{et(m["category"])}</span><h1 style="max-width:24ch">{et(title)}</h1>', rest, count=1, flags=re.S)
    rest = re.sub(r'(Co-founder &amp; Chief Technical Officer &middot; )[^<]*(</p>)',
                  lambda x: x.group(1) + f'{date_n} &middot; {mins} min read' + x.group(2), rest, count=1)

    # article
    faq_html = '<h2 id="faq">Frequently Asked Questions</h2><div class="faq">' + ''.join(
        f'<details class="rv"><summary><span class="fq-q">{et(q)}</span></summary><p>{a}</p></details>' for q, a in m['faqs']) + '</div>'
    assert '<!--FAQ-->' in body, 'body needs <!--FAQ-->'
    body = body.replace('<!--FAQ-->', faq_html).replace('<!--SERIES-->', series_block(m['series'], slug))
    cov = m['cover']
    fig = (f'<figure class="post-fig bk-ill"><img alt="{ea(cov["alt"])}" title="{ea(cov["alt"])}" '
           f'src="{cov["src"]}" width="1600" height="900" decoding="async" fetchpriority="high"></figure>')
    rest = re.sub(r'<article class="article">.*?</article>', lambda x: f'<article class="article">{fig}{body}</article>', rest, count=1, flags=re.S)

    # keep reading
    kr = '<div class="grid g2">' + ''.join(card(f) for f in m['keep_reading']) + '</div>'
    rest = re.sub(r'(<div class="post-more"><h2>Keep reading</h2>)<div class="grid g2">.*?</a></div>',
                  lambda x: x.group(1) + kr, rest, count=1, flags=re.S)
    out = head + rest
    assert old_slug not in out.replace(old_slug + '.html"', '').replace(old_slug + '"', '') or slug == old_slug, 'shell leftovers'
    wr(slug + '.html', out)

    # mark published, then refresh series blocks everywhere
    m['published'] = True
    json.dump(m, open(f'_blog-tools/posts/{slug}.json', 'w'), indent=2, ensure_ascii=False)
    refresh_series(m['series'])

    # blog.html card
    b = rd('blog.html')
    b = re.sub(r'<a class="post rv d\d" href="' + re.escape(slug) + r'(?:\.html)?">.*?</a>', '', b, flags=re.S)
    cardhtml = (f'<a class="post rv d0" href="{slug}.html"><div class="cover"><img src="{cov["src"]}" alt="{ea(cov["alt"])}" '
                f'title="{ea(cov["alt"])}" loading="lazy" width="640" height="360"></div><div class="body"><span class="tag">{et(m["category"])}</span>'
                f'<h3>{et(title)}</h3><p>{et(m["card_text"])}</p><div class="meta">{date_n} &middot; {mins} min read</div></div></a>')
    i = b.find('<a class="post rv')
    b = b[:i] + cardhtml + b[i:]
    wr('blog.html', b)

    # sitemap
    sm = rd('sitemap.xml')
    sm = re.sub(r'<url><loc>' + re.escape(url) + r'</loc>.*?</url>\n?', '', sm)
    sm = sm.replace('</urlset>', f'<url><loc>{url}</loc><lastmod>{m["date"]}</lastmod><changefreq>monthly</changefreq><priority>0.7</priority></url>\n</urlset>')
    sm = re.sub(r'(<loc>' + re.escape(SITE + 'blog') + r'(?:\.html)?</loc><lastmod>)[^<]*', r'\g<1>' + m['date'], sm)
    wr('sitemap.xml', sm)

    # llms.txt
    t = rd('llms.txt')
    line = f'- [{title}]({url})'
    if url not in t:
        if '## Blog' not in t:
            t = t.rstrip('\n') + '\n\n## Blog\n'
        t = t.replace('## Blog\n', '## Blog\n' + line + '\n', 1)
        wr('llms.txt', t)
    import clean_urls
    clean_urls.run()
    print('built', slug, words, 'words', mins, 'min')


def refresh_series(series):
    cfg = SERIES[series]
    for m in published(series):
        fn = m['slug'] + '.html'
        s = rd(fn)
        s = re.sub(r'<div class="bl-series" data-series="' + series + r'">.*?</ul></div>', lambda x: series_block(series, m['slug']), s, flags=re.S)
        wr(fn, s)
    # service page section
    sp = rd(cfg['service'])
    pubs = published(series)
    cards = ''.join(card(p['slug'] + '.html', p['title'], p['card_text']) for p in pubs[::-1][:6])
    sec = (f'<section id="guides" data-series="{series}"><div class="container"><div class="sec-head"><span class="eyebrow rv">Guides</span>'
           f'<h2 class="rv">Learn more before you decide.</h2><p class="lead rv" style="margin-top:12px">{et(cfg["guides_lead"])}</p></div>'
           f'<div class="grid g3">{cards}</div><div class="center rv" style="margin-top:32px"><a class="btn btn-ghost" href="blog.html">See all articles</a></div></div></section>')
    if f'<section id="guides" data-series="{series}">' in sp:
        sp = re.sub(r'<section id="guides" data-series="' + series + r'">.*?</section>', lambda x: sec, sp, flags=re.S)
    else:
        sp = sp.replace(cfg['anchor'], sec + cfg['anchor'], 1)
    wr(cfg['service'], sp)


if __name__ == '__main__':
    build(sys.argv[1])
