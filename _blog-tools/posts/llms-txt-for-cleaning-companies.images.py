# Infographics for this post. Run from repo root: python3 _blog-tools/posts/<slug>.images.py
import sys; sys.path.insert(0, '_blog-tools'); import illus as I
P = 'assets/blog/llmstxt-'
I.save(P+'cover', I.cover('llms.txt explained', 'Does your cleaning company need an llms.txt file?',
    ['A short Markdown summary of your site', 'Google Search says it ignores it', 'Fine to have, never a priority'],
    chat=[('in', 'An agency says we failed an AI scan because we have no llms.txt. Is that urgent?'),
          ('out', 'No. Google Search ignores it. It is cheap to add, but fix crawler access, service pages and reviews first.')]))
I.save(P+'three-files', I.compare('Three files, three different jobs', ['File', 'What it does', 'Who reads it'], [
    ['robots.txt', 'Says which crawlers may visit', '+Google, Bing, AI crawlers'],
    ['sitemap.xml', 'Lists the pages you want found', '+Google, Bing and others'],
    ['llms.txt', 'Plain summary of your site and links', '~Some AI tools and agents, maybe']],
    kicker='Only the first two are long-established standards'))
I.save(P+'what-to-include', I.checklist('What goes in a cleaning company llms.txt', [
    ('Business name', 'One H1 line, the same name as on Google.'),
    ('One-line summary', 'What you clean and where.'),
    ('Service pages', 'One link per service, with a short note.'),
    ('Service area', 'Cities and neighbourhoods you cover.'),
    ('How pricing works', 'Link to the page, no numbers that go stale.'),
    ('Contact and booking', 'Phone, quote form, hours.')], kicker='Keep it short, true and matching your website', cols=3))
I.save(P+'add-steps', I.steps('Adding llms.txt in under an hour', [
    ('Do basics first', 'Crawlers allowed, pages clear.'),
    ('Write the file', 'Plain text, Markdown headings.'),
    ('Upload to root', 'The top level of your domain.'),
    ('Test the link', 'Loads as text, no error page.'),
    ('Update it', 'When services or areas change.')], kicker='Skip it if your website builder will not let you upload it'))
I.save(P+'owner-chat', I.chat('Checking an "AI readiness" pitch', [
    ('in', 'Got an email saying our site fails an AI readiness scan. No llms.txt. Should we pay them?'),
    ('out', 'Google says Search ignores llms.txt. It will not move rankings either way.'),
    ('out', 'I can add a simple one in 20 minutes. More useful: our move-out page has no checklist yet.'),
    ('in', 'Do both. Move-out page first.')],
    side_note=('What they decided', ['Did not buy the package', 'Added a free, simple file', 'Spent the time on service pages']),
    kicker='Invented company and conversation'))
print('images done')
