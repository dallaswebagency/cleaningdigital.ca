# Infographics for this post. Run from repo root: python3 _blog-tools/posts/<slug>.images.py
import sys; sys.path.insert(0, '_blog-tools'); import illus as I
P = 'assets/blog/geo-vs-seo-'
I.save(P+'cover', I.cover('GEO for cleaning companies', 'GEO vs SEO: when customers ask AI who to hire',
    ['SEO gets you on the list', 'GEO gets you named in the answer', 'Most of the work overlaps'],
    chat=[('in', 'Which companies in Calgary do evening office cleaning?'),
          ('out', 'Here are three options: Prairie Shine Cleaning does after-hours offices in the Beltline and...')]))
I.save(P+'comparison', I.compare('SEO vs GEO for a cleaning company', ['', 'SEO', 'GEO'], [
    ['Where customers see you', 'Search results and map pack', 'Inside an AI-written answer'],
    ['What the customer types', 'house cleaning Calgary', 'A full question with details'],
    ['The goal', 'A click to your website', 'Being named and cited'],
    ['What helps most', 'Rankings, reviews, a fast site', 'Clear facts, reviews, mentions'],
    ['How you check', 'Search Console, rankings', 'Asking the AI tools monthly']], kicker='Same customer, two screens'))
I.save(P+'what-ai-looks-for', I.checklist('What AI tools look for before naming a cleaner', [
    ('Clear service pages', 'One page per main service.'),
    ('Stated service area', 'Cities written out, not just a map.'),
    ('How pricing works', 'What changes the price.'),
    ('Specific reviews', 'Service and area mentioned.'),
    ('Consistent details', 'Same name and phone everywhere.'),
    ('Trusted mentions', 'Directories, news, associations.')], kicker='No tricks needed', cols=3))
I.save(P+'first-steps', I.steps('Five GEO steps for a cleaning company', [
    ('Check AI answers', 'Ask the tools what customers ask.'),
    ('Allow crawlers', 'Let AI search bots read your site.'),
    ('Fix your facts', 'Same details on every listing.'),
    ('Answer first', 'Service pages that say it plainly.'),
    ('Earn mentions', 'Specific reviews and local sites.')], kicker='Start here'))
print('images done')
