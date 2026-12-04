"""Infographic renderer for cleaningdigital.ca blog posts.

Usage (from repo root):
    import sys; sys.path.insert(0, '_blog-tools'); import illus as I
    I.save('assets/blog/my-slug-cover', I.cover(kicker, title, points))
Every template returns an HTML body. save() renders it at 1600x900 and writes
<path>.webp (quality 86). Brand: CleaningDigital red #C8102E, deep #1F1416.
Keep text short: these are infographics, not paragraphs.
"""
import html as _h
from playwright.sync_api import sync_playwright
from PIL import Image
import os, tempfile

W, H = 1600, 900
CSS = '''*{box-sizing:border-box;margin:0;padding:0}
body{width:1600px;height:900px;font-family:Inter,sans-serif;background:linear-gradient(135deg,#FBF1F3 0%,#fff 55%,#F6E9EC 100%);color:#1F1416;position:relative;overflow:hidden}
.k{font-weight:700;font-size:20px;letter-spacing:.12em;text-transform:uppercase;color:#8E0B21}
h1{font-family:Poppins,Inter,sans-serif;font-size:64px;line-height:1.08;font-weight:700;letter-spacing:-.01em}
h2{font-family:Poppins,Inter,sans-serif;font-size:46px;line-height:1.12;font-weight:700;letter-spacing:-.01em}
h3{font-family:Poppins,Inter,sans-serif;font-size:26px;line-height:1.2;font-weight:700}
p{font-size:21px;line-height:1.45;color:#4a3a3d}
.brand{position:absolute;bottom:30px;right:48px;font-size:19px;color:#8E0B21;font-weight:700;display:flex;align-items:center;gap:10px}
.brand i{width:14px;height:14px;border-radius:50%;background:#C8102E;display:block}
.wrap{position:absolute;inset:64px 72px 90px}
.wrap.c{display:flex;flex-direction:column;justify-content:center}
.card{background:#fff;border-radius:24px;box-shadow:0 40px 80px -40px rgba(31,20,22,.35),0 0 0 1px #eadfe1}
.num{width:64px;height:64px;border-radius:50%;background:#C8102E;color:#fff;font-weight:800;font-size:28px;display:grid;place-items:center;flex:none}
.pill{display:inline-flex;align-items:center;gap:10px;padding:10px 18px;border-radius:999px;background:#FBF1F3;color:#8E0B21;font-weight:700;font-size:18px}
.dark{background:#1F1416;color:#fff}.dark p{color:#F3DADF}
.red{color:#C8102E}
.bubble{padding:16px 22px;border-radius:22px;font-size:21px;line-height:1.4;max-width:560px}
.bin{background:#F2E9EB;border-bottom-left-radius:6px}
.bout{background:#C8102E;color:#fff;border-bottom-right-radius:6px;margin-left:auto}
.arrow{font-size:40px;color:#C8102E;font-weight:800}
table{border-collapse:separate;border-spacing:0;width:100%}
td,th{padding:20px 24px;font-size:24px;text-align:left;border-bottom:1px solid #eadfe1}
th{font-family:Poppins,Inter,sans-serif;font-size:22px;background:#1F1416;color:#fff}
th:first-child{border-top-left-radius:18px}th:last-child{border-top-right-radius:18px}
tr:last-child td{border-bottom:0}
.yes{color:#0F7A3D;font-weight:700}.no{color:#C8102E;font-weight:700}.mid{color:#8A5A00;font-weight:700}
'''
esc = lambda s: _h.escape(str(s))

def _page(body):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}<div class="brand"><i></i>cleaningdigital.ca</div></body></html>'

def save(path, body):
    """Render body to path+'.webp'. path has no extension."""
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    tmp = tempfile.mktemp(suffix='.png')
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': W, 'height': H})
        pg.set_content(_page(body)); pg.wait_for_timeout(250); pg.screenshot(path=tmp); b.close()
    Image.open(tmp).convert('RGB').save(path + '.webp', 'WEBP', quality=86)
    os.remove(tmp)
    return path + '.webp'

def cover(kicker, title, points, chat=None):
    """Hero image: kicker + big title + 3 short points, optional chat (list of (side,text), side 'in'/'out')."""
    pts = ''.join(f'<div style="display:flex;gap:14px;align-items:center;margin-top:18px"><span class="pill" style="padding:6px 12px">&#10003;</span><p style="font-size:24px;color:#1F1416;font-weight:600">{esc(t)}</p></div>' for t in points)
    right = ''
    if chat:
        msgs = ''.join(f'<div class="bubble {"bout" if s=="out" else "bin"}" style="margin-top:14px">{esc(t)}</div>' for s, t in chat)
        right = f'<div class="card" style="width:640px;flex:none;padding:28px 30px 34px"><div style="display:flex;align-items:center;gap:12px;padding-bottom:14px;border-bottom:1px solid #eadfe1"><span style="width:14px;height:14px;border-radius:50%;background:#16a34a;display:block"></span><b style="font-size:20px">Replying now</b><span style="margin-left:auto;color:#7a6a6d;font-size:18px">24/7</span></div>{msgs}</div>'
    width = '760px' if chat else '1300px'
    return f'<div class="wrap" style="display:flex;align-items:center;justify-content:space-between;gap:60px"><div style="width:{width}"><div class="k">{esc(kicker)}</div><h1 style="margin-top:20px">{esc(title)}</h1><div style="margin-top:26px">{pts}</div></div>{right}</div>'

def steps(title, items, kicker=''):
    """Horizontal flow of 3-5 steps: items = [(heading, short text)]."""
    n = len(items)
    cells = []
    for i, (hd, tx) in enumerate(items):
        cells.append(f'<div class="card" style="flex:1;padding:30px 26px;min-height:400px"><div class="num">{i+1}</div><h3 style="margin-top:26px;font-size:30px">{esc(hd)}</h3><p style="margin-top:14px;font-size:23px">{esc(tx)}</p></div>')
        if i < n - 1:
            cells.append('<div class="arrow" style="align-self:center">&rarr;</div>')
    return f'<div class="wrap c"><div class="k">{esc(kicker)}</div><h2 style="margin-top:12px;max-width:1300px">{esc(title)}</h2><div style="display:flex;gap:18px;margin-top:48px">{"".join(cells)}</div></div>'

def compare(title, cols, rows, kicker=''):
    """Comparison table. cols = header labels (first is the row label column). rows = [[label, v1, v2...]].
    Prefix a value with '+', '-' or '~' to colour it green, red or amber (prefix is removed)."""
    def cell(v):
        v = str(v)
        cls = {'+': 'yes', '-': 'no', '~': 'mid'}.get(v[:1])
        return f'<td class="{cls}">{esc(v[1:])}</td>' if cls else f'<td>{esc(v)}</td>'
    head = ''.join(f'<th>{esc(c)}</th>' for c in cols)
    body = ''.join('<tr><td style="font-weight:700">' + esc(r[0]) + '</td>' + ''.join(cell(v) for v in r[1:]) + '</tr>' for r in rows)
    return f'<div class="wrap c"><div class="k">{esc(kicker)}</div><h2 style="margin-top:12px">{esc(title)}</h2><div class="card" style="margin-top:34px;overflow:hidden"><table><tr>{head}</tr>{body}</table></div></div>'

def checklist(title, items, kicker='', cols=2):
    """Grid of checklist cards: items = [(heading, short text)]."""
    cards = ''.join(f'<div class="card" style="padding:32px 30px;display:flex;gap:20px;align-items:flex-start"><span class="num" style="width:54px;height:54px;font-size:24px">&#10003;</span><div><h3 style="font-size:28px">{esc(h)}</h3><p style="margin-top:8px;font-size:22px">{esc(t)}</p></div></div>' for h, t in items)
    return f'<div class="wrap c"><div class="k">{esc(kicker)}</div><h2 style="margin-top:12px">{esc(title)}</h2><div style="display:grid;grid-template-columns:repeat({cols},1fr);gap:20px;margin-top:40px">{cards}</div></div>'

def chat(title, messages, side_note=None, kicker=''):
    """Phone-style conversation. messages = [('in'|'out', text)]. side_note = (heading, [bullets])."""
    msgs = ''.join(f'<div class="bubble {"bout" if s=="out" else "bin"}" style="margin-top:14px;max-width:470px">{esc(t)}</div>' for s, t in messages)
    note = ''
    if side_note:
        hd, bl = side_note
        lis = ''.join(f'<div style="display:flex;gap:12px;margin-top:16px"><span class="red" style="font-weight:800;font-size:22px">&#10003;</span><p style="color:#1F1416;font-size:26px">{esc(b)}</p></div>' for b in bl)
        note = f'<div style="position:absolute;left:0;top:250px;width:700px"><h3 style="font-size:34px">{esc(hd)}</h3>{lis}</div>'
    return (f'<div class="wrap"><div class="k">{esc(kicker)}</div><h2 style="margin-top:12px;max-width:760px">{esc(title)}</h2>{note}'
            f'<div class="card" style="position:absolute;right:20px;top:0;width:600px;height:760px;padding:26px;border-radius:40px;box-shadow:0 40px 80px -40px rgba(31,20,22,.45),0 0 0 10px #1F1416">'
            f'<div style="text-align:center;font-weight:700;font-size:19px;padding-bottom:12px;border-bottom:1px solid #eadfe1">Messages</div>{msgs}</div></div>')

def stat_row(title, stats, kicker='', note=''):
    """Big numbers or short labels: stats = [(big, small)]. Only use real figures you can source, or plain labels."""
    cells = ''.join(f'<div class="card" style="flex:1;padding:34px 30px"><div style="font-family:Poppins,Inter;font-size:56px;font-weight:700;color:#C8102E;line-height:1">{esc(b)}</div><p style="margin-top:16px;font-size:22px;color:#1F1416">{esc(s)}</p></div>' for b, s in stats)
    nt = f'<p style="margin-top:26px;font-size:18px">{esc(note)}</p>' if note else ''
    return f'<div class="wrap c"><div class="k">{esc(kicker)}</div><h2 style="margin-top:12px">{esc(title)}</h2><div style="display:flex;gap:20px;margin-top:44px">{cells}</div>{nt}</div>'
