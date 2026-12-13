# Infographics for this post. Run from repo root: python3 _blog-tools/posts/<slug>.images.py
import sys; sys.path.insert(0, '_blog-tools'); import illus as I
P = 'assets/blog/grev-ai-'
I.save(P+'cover', I.cover('Google reviews and AI search', 'Reviews that tell AI what you do and where',
    ['Specific reviews beat vague praise', 'Asked the right way, by Google\'s rules', 'Replies and a steady flow over time'],
    chat=[('in', 'Which cleaner in NW Calgary is good with pets and allergies?'),
          ('out', 'Reviewers often mention one company for removing dog hair and using fragrance-free products in Tuscany and Royal Oak...')]))
I.save(P+'vague-vs-specific', I.compare('What an AI tool can learn from a review', ['Review says', 'Service', 'Area', 'Detail'], [
    ['"Amazing job!!"', '-Unknown', '-Unknown', '-None'],
    ['"Great service, 5 stars"', '-Unknown', '-Unknown', '-None'],
    ['"Our move-out clean in Bowness got our full deposit back"', '+Move-out', '+Bowness', '+Deposit back'],
    ['"They handle our two huskies\' hair every second Friday"', '+Biweekly clean', '~Not stated', '+Pet hair'],
    ['"Same two cleaners each visit to Dad\'s condo in Varsity"', '+Regular clean', '+Varsity', '+Same crew']],
    kicker='Invented reviews for illustration'))
I.save(P+'rules', I.compare('Asking for reviews: what Google allows', ['What you do', 'OK?', 'Why'], [
    ['Ask every customer after a job', '+Yes', '+Fair to happy and unhappy alike'],
    ['Send your Google link or a QR code', '+Yes', '+Google suggests both'],
    ['Ask an open question about the visit', '+Yes', '+Gets specific, honest detail'],
    ['Only ask customers you know loved it', '-No', '-Selective soliciting is banned'],
    ['$20 off the next clean for a review', '-No', '-Incentives are prohibited'],
    ['Staff or family post reviews', '-No', '-Conflict of interest'],
    ['Give cleaners a monthly review quota', '-No', '-Named in Google\'s policy']],
    kicker='Based on Google\'s Maps contributed content policy'))
I.save(P+'ai-answer', I.chat('How review details can show up in an answer', [
    ('in', 'I need a deep clean before my in-laws visit. Anyone good in Kensington or Hillhurst?'),
    ('out', 'Northbank Home Cleaning has many Google reviews from Kensington and Hillhurst customers.'),
    ('out', 'Reviewers often mention deep cleans before guests arrive, kitchens and baseboards, and the owner replies to most reviews.'),
    ('in', 'Perfect. Do they have a booking link?')],
    side_note=('What the answer drew on', ['Service named in reviews', 'Neighbourhoods named in reviews', 'Owner replies over time']),
    kicker='Invented company and answer'))
I.save(P+'weekly-routine', I.steps('A weekly review routine that fits a cleaning business', [
    ('Ask after every job', 'Same day, by text or email.'),
    ('Ask one open question', 'What did we clean? What stood out?'),
    ('Reply to every review', 'Within a few days, short and real.'),
    ('Fix what comes up', 'Act on complaints, not just reply.'),
    ('Check monthly', 'Count, themes, and an AI test.')], kicker='About 20 minutes a week'))
print('images done')
