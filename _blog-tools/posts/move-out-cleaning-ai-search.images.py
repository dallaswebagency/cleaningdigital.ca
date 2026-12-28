# Infographics for this post. Run from repo root: python3 _blog-tools/posts/<slug>.images.py
import sys; sys.path.insert(0, '_blog-tools'); import illus as I
P = 'assets/blog/moveout-ai-'
I.save(P+'cover', I.cover('Move-out cleaning and AI search', 'How renters and landlords ask AI for move-out cleaning',
    ['Answer the deposit and inspection questions', 'Write for tenants, landlords and property managers',
     'Show dates, scope and your re-clean policy']))
I.save(P+'deposit-rules', I.stat_row('Deposit rules your customers are asking about', [
    ('10 days', 'Alberta: deposit, or balance with a statement of account, after the tenant leaves'),
    ('15 days', 'BC: deposit back after the landlord gets the forwarding address, if no issues'),
    ('Rent only', 'Ontario: the deposit covers last month\'s rent, not damage or cleaning')],
    kicker='Provincial rules differ, so name your province',
    note='Sources: Government of Alberta, Government of BC, Ontario Landlord and Tenant Board. General information, not legal advice.'))
I.save(P+'who-asks', I.compare('Four people ask AI about the same move-out', ['Who is asking', 'What they type', 'What your page needs'], [
    ['Renter', 'Cleaner tomorrow, deposit back?', 'Inspection-ready list, re-clean policy'],
    ['Landlord', 'Clean between tenants this week', 'Fast turnaround, photos, invoice'],
    ['Property manager', 'Reliable turnover cleaner, many units', 'Volume, key handling, billing'],
    ['Realtor or seller', 'Clean before closing day', 'Empty-home scope, set dates']],
    kicker='Same job, different questions'))
I.save(P+'page-checklist', I.checklist('What a move-out cleaning page should answer', [
    ('What is included', 'Inside oven, fridge, cabinets, baseboards, blinds'),
    ('What is not', 'Carpet shampoo, wall repair, junk removal'),
    ('How the price works', 'Size, condition, add-ons, minimums'),
    ('Dates and timing', 'Month-end slots, same-day, key drop'),
    ('Your re-clean policy', 'What you redo if the inspection flags it'),
    ('Who you serve', 'Tenants, landlords, managers, your areas')],
    kicker='Answer these and AI has something to quote', cols=2))
I.save(P+'month-end', I.steps('A month-end move-out, start to finish', [
    ('Notice given', 'Tenant knows the last day'),
    ('Book early', 'Month-end slots fill first'),
    ('Empty unit', 'Clean after the movers leave'),
    ('Inspection', 'Landlord and tenant walk through'),
    ('Deposit', 'Returned or deductions listed')],
    kicker='Where your cleaning fits'))
print('images done')
