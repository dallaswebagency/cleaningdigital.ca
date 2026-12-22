# Infographics for this post. Run from repo root: python3 _blog-tools/posts/<slug>.images.py
import sys; sys.path.insert(0, '_blog-tools'); import illus as I
P = 'assets/blog/entity-seo-'
I.save(P+'cover', I.cover('Entity SEO for cleaning companies', 'Help Google and AI know who you are',
    ['One exact business name everywhere', 'An About page with real facts', 'Schema and profiles that link together'],
    chat=[('in', 'Tell me about Juniper Lane Cleaning in Calgary.'),
          ('out', 'Founded in 2011, serving the Okanagan, offers duct cleaning...'),
          ('in', 'That is a different company. We started in 2019, in Calgary.')]))
I.save(P+'why-mixed-up', I.checklist('Why AI tools mix up cleaning companies', [
    ('Look-alike names', 'Shine, Sparkle, Maid, Fresh: the same words everywhere'),
    ('Three spellings', 'Your name written differently on each profile'),
    ('No About facts', 'No owner, no start year, no home city'),
    ('Old trails', 'Profiles still under a former name or address')],
    kicker='Small gaps, big mix-ups', cols=2))
I.save(P+'signals', I.steps('Five signals that tell Google and AI who you are', [
    ('One name', 'Spelled the same on every profile.'),
    ('About', 'Owner, start year, city, services.'),
    ('Owner bio', 'A real person tied to the business.'),
    ('Schema', 'Organization markup with sameAs.'),
    ('Links back', 'Each profile points to your site.')],
    kicker='A weekend of work for most companies'))
I.save(P+'sameas', I.compare('What belongs in your sameAs list', ['Profile', 'Add it?', 'Why'], [
    ['Google Business Profile', '+Yes', 'Your main local listing'],
    ['Facebook and Instagram', '+Yes', 'If active and under your name'],
    ['LinkedIn company page', '+Yes', 'If you keep one up to date'],
    ['HomeStars, Yelp or BBB', '+Yes', 'Profiles you have claimed'],
    ['Old profile, former name', '-Not yet', 'Update or close it first'],
    ['A page you do not control', '-No', 'Not an official profile']],
    kicker='Official, active and matching profiles only'))
I.save(P+'owner-chat', I.chat('From three spellings to one clear business', [
    ('in', 'ChatGPT thinks we do duct cleaning in Kelowna.'),
    ('out', 'Your name is written three ways online. Let us pick one.'),
    ('in', 'Juniper Lane Cleaning. Same as the van.'),
    ('out', 'About page next: you, 2019, Calgary, what you do.'),
    ('in', 'Old Facebook page is still under our first name.'),
    ('out', 'Rename it, then add all five profiles to sameAs.')],
    side_note=('What they changed', ['One name on every profile', 'About page with real facts', 'Owner named, with a bio', 'Schema with sameAs links', 'Profiles link back to the site']),
    kicker='Invented company and conversation'))
print('images done')
