# Infographics for this post. Run from repo root: python3 _blog-tools/posts/<slug>.images.py
# Prices checked on each vendor's pricing page on 2026-12-10.
import sys; sys.path.insert(0, '_blog-tools'); import illus as I
P = 'assets/blog/bookingkoala-alt-'
I.save(P+'cover', I.cover('Booking software for cleaning companies', 'BookingKoala alternatives for Canadian cleaners',
    ['Compare the plan you would really use', 'Most prices are in US dollars', 'A simple custom flow can be enough']))
I.save(P+'price-compare', I.compare('BookingKoala and alternatives at a glance', ['Tool', 'Starts at (per month)', 'Text reminders', 'Watch for'], [
    ['BookingKoala', 'US$27 (5 providers)', '~From Growing, US$57', 'Plan limits by providers'],
    ['Jobber', 'US$29 yearly, US$49 monthly', '~Two-way texting on Grow', 'Priced per user'],
    ['ZenMaid', 'US$19 (40 appointments)', '~SMS bundles extra', 'No booking form on Starter'],
    ['Launch27', '$75, unlimited users', '~From Pro, $150', 'Card charging on Plus'],
    ['Custom flow on your site', 'Tools you already use', '+Set up to suit you', 'Needs proper setup']],
    kicker='Pricing pages checked December 10, 2026'))
I.save(P+'hidden-costs', I.checklist('Costs that do not show on the pricing page', [
    ('Exchange rate', 'USD price times the day\'s rate.'),
    ('Card fees', 'Foreign transaction fees, if any.'),
    ('Text messages', 'Included, or sold in bundles.'),
    ('Extra users', 'Cleaners, leads, office staff.'),
    ('Payment processing', 'A fee on every card payment.'),
    ('Setup time', 'Services, prices, areas, clients.')], kicker='Add these before you compare', cols=3))
I.save(P+'fit-by-size', I.compare('Which booking option fits?', ['Your company', 'Often a good fit', 'Why'], [
    ['New or solo', '+Form, calendar, payments', 'Low cost, easy to change later'],
    ['Residential, 2 to 15', '+BookingKoala, ZenMaid, Launch27', 'Built around home cleaning'],
    ['Several trades', '+Jobber', 'Quotes, jobs and invoices together'],
    ['Large team', '~Flat or per-provider pricing', 'Per-user costs add up'],
    ['Commercial', '~Walkthrough request path', 'Offices rarely book online']],
    kicker='No single best tool'))
I.save(P+'switch-steps', I.steps('Switch booking tools without losing clients', [
    ('Export first', 'Clients, history, schedules, notes.'),
    ('Rebuild pricing', 'Services, add-ons, areas.'),
    ('Move recurring', 'Check each schedule and card.'),
    ('Run both', 'A few weeks, in a quiet month.'),
    ('Update links', 'Website, Google, social, ads.')], kicker='Step by step'))
print('images done')
