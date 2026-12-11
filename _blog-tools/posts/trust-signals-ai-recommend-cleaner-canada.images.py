# Infographics for this post. Run from repo root: python3 _blog-tools/posts/<slug>.images.py
import sys; sys.path.insert(0, '_blog-tools'); import illus as I
P = 'assets/blog/trust-ai-'
I.save(P+'cover', I.cover('Trust and AI search', 'The trust signals AI checks before it names a cleaner',
    ['Specific reviews it can repeat', 'Insurance and WCB in plain words', 'The same details everywhere'],
    chat=[('in', 'Which cleaners near me are insured and reliable?'),
          ('out', 'One company states liability insurance and WCB coverage on its site, and its reviews mention the same cleaner every visit...')]))
I.save(P+'signals', I.checklist('Six trust signals AI tools can find', [
    ('Specific reviews', 'Service, area, what went well.'),
    ('Insurance and WCB', 'Stated clearly, proof on request.'),
    ('A named owner', 'Real name, photo and story.'),
    ('Years in business', 'The year you started, in writing.'),
    ('Matching listings', 'Same name, phone and areas.'),
    ('Real photos', 'Your crew and your jobs.')], kicker='What a careful customer checks', cols=3))
I.save(P+'vague-vs-checkable', I.compare('Vague claims vs checkable ones', ['', 'Vague', 'Checkable'], [
    ['Insurance', '-"Fully insured"', '+Liability cover, certificate on request'],
    ['WCB', '-Not mentioned', '+WCB coverage, clearance letter on request'],
    ['Staff', '-"Trusted team"', '+Police checks, trained in-house'],
    ['Experience', '-"Years of experience"', '+Owner-run since a named year'],
    ['Reviews', '-"5 stars!"', '+Reviews naming service and area']], kicker='Say it so it can be checked'))
I.save(P+'chat-example', I.chat('What an AI answer can repeat', [
    ('in', 'I need an insured cleaner for my dad\'s condo in NW Calgary. Who can I trust with a key?'),
    ('out', 'Example Co. (invented) says it carries liability insurance and WCB coverage, and offers a clearance letter on request.'),
    ('out', 'Its reviews mention the same cleaner every visit and that they text when they leave.')],
    side_note=('Facts it could find', ['Coverage stated on the website', 'Proof offered on request', 'Reviews about reliability', 'Same details on every listing']),
    kicker='Invented example'))
I.save(P+'where-to-publish', I.steps('Where to publish your trust signals', [
    ('Website', 'A short "Why trust us" section.'),
    ('Service pages', 'One line on coverage each.'),
    ('Google profile', 'Description, photos, replies.'),
    ('Directories', 'HomeStars, Yelp, BBB, chamber.'),
    ('Schema', 'LocalBusiness that matches.')], kicker='One story, five places'))
print('images done')
