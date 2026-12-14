"""Clean URLs for cleaningdigital.ca: links, canonicals, schema, sitemap and llms.txt
point to /page instead of /page.html (GitHub Pages serves page.html for /page).
Files on disk keep their .html names. Safe to run any number of times.

Run from the repo root:  python3 _blog-tools/clean_urls.py
build_post.py calls run() at the end of every build.
"""
import glob
import re

SITE = 'https://cleaningdigital.ca/'

# relative links in href/action/src-like attributes: about.html, about.html#x, thank-you.html?x
REL = re.compile(r'(\b(?:href|action|data-href)=")(?![a-zA-Z][a-zA-Z0-9+.-]*:|//|#)([^"#?]*?)\.html(?=[#?"])')
# absolute links on this site
ABS = re.compile(r'(https://cleaningdigital\.ca/)([^"\'<>\s#?)]*?)\.html(?=[#?"\'<>\s)]|$)')
# plain string literals in our own JS: 'book-a-call.html', 'thank-you.html?from=contact'
JS = re.compile(r"(['\"])([a-z0-9][a-z0-9_/-]*)\.html(?=[?#'\"])")


def _rel(m):
    path = m.group(2)
    if path in ('index', '/index', './index'):
        return m.group(1) + '/'
    return m.group(1) + path


def _abs(m):
    path = m.group(2)
    return m.group(1) if path in ('index', '') else m.group(1) + path


def clean_html(s):
    return ABS.sub(_abs, REL.sub(_rel, s))


def clean_js(s):
    return ABS.sub(_abs, JS.sub(lambda m: m.group(1) + ('/' if m.group(2) == 'index' else m.group(2)), s))


def run(verbose=False):
    changed = 0
    for fn in glob.glob('*.html'):
        s = open(fn, encoding='utf-8').read()
        t = clean_html(s)
        if t != s:
            open(fn, 'w', encoding='utf-8').write(t)
            changed += 1
    for fn in ['sitemap.xml', 'llms.txt']:
        s = open(fn, encoding='utf-8').read()
        t = ABS.sub(_abs, s)
        if t != s:
            open(fn, 'w', encoding='utf-8').write(t)
            changed += 1
    for fn in glob.glob('assets/*.js'):
        s = open(fn, encoding='utf-8').read()
        t = clean_js(s)
        if t != s:
            open(fn, 'w', encoding='utf-8').write(t)
            changed += 1
    if verbose:
        print('clean_urls: files changed', changed)
    return changed


if __name__ == '__main__':
    run(verbose=True)
