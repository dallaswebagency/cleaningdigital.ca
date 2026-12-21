# Infographics for this post. Run from repo root: python3 _blog-tools/posts/<slug>.images.py
import sys; sys.path.insert(0, '_blog-tools'); import illus as I
P = 'assets/blog/service-area-'
I.save(P+'cover', I.cover('Service areas and AI search', 'Tell AI exactly where your cleaners go',
    ['Name real cities and neighbourhoods', 'Say where you stop and what travel costs', 'Use the same list on Google and Bing'],
    chat=[('in', 'Is there a biweekly house cleaner that comes out to Chestermere?'),
          ('out', 'Answers name companies whose pages say Chestermere in plain words. "Surrounding areas" is not a place.')]))
I.save(P+'what-to-say', I.checklist('What a clear service area section says', [
    ('Cities and towns', 'Each one by name, in plain text'),
    ('Neighbourhoods', 'Where you clean most often'),
    ('Where you stop', 'The edges of your area, said plainly'),
    ('Travel fees', 'Which places cost extra, and how much'),
    ('Service limits', 'Services you only offer in some areas'),
    ('Not sure?', 'How a customer can check their address')],
    kicker='Six things to write down before anything else', cols=2))
I.save(P+'steps', I.steps('How to write your service area so AI can repeat it', [
    ('List', 'Every city and town where you have real clients.'),
    ('Group', 'Core area, nearby towns, by request.'),
    ('Edges', 'Where you stop and where travel fees start.'),
    ('Match', 'Same areas on Google and Bing.'),
    ('Markup', 'Add the same places to your schema.')],
    kicker='One afternoon, then check it twice a year'))
I.save(P+'where-it-goes', I.compare('Where your service area needs to show up', ['', 'What to put there', 'Keep it matching?'], [
    ['Service area page', 'Full list, groups, edges, travel fees', '+Main source'],
    ['Each service page', 'One line on where that service is offered', '+Yes'],
    ['Google Business Profile', 'Up to 20 cities, postal codes or areas', '+Yes'],
    ['Bing Places', 'The same areas as Google', '+Yes'],
    ['Schema (areaServed)', 'The cities you list on the page', '+Yes'],
    ['Footer only', '"Calgary and surrounding areas"', '-Not enough']],
    kicker='One list of places, used everywhere'))
I.save(P+'owner-chat', I.chat('From "surrounding areas" to real place names', [
    ('in', 'We have six regulars in Chestermere and our site never says the word.'),
    ('out', 'Our footer just says Calgary and surrounding areas.'),
    ('in', 'And our Google profile just says Calgary, nothing else.'),
    ('out', 'Google takes up to 20 areas. Let us list the real towns.'),
    ('in', 'Chestermere, Airdrie, Langdon. Strathmore only on request.'),
    ('out', 'Same list on the site, Google and Bing. Travel fee stated.')],
    side_note=('What they changed', ['One service area page', 'Towns and neighbourhoods named', 'Edges and travel fee stated', 'Same list on every listing', 'Schema updated to match']),
    kicker='Invented company and conversation'))
print('images done')
