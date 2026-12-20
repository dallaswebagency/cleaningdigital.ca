# Infographics for this post. Run from repo root: python3 _blog-tools/posts/<slug>.images.py
# Prices checked on each vendor's pricing page on 2026-12-20.
import sys; sys.path.insert(0, '_blog-tools'); import illus as I
P = 'assets/blog/booking-app-'
I.save(P+'cover', I.cover('Booking app for cleaning business', 'The best booking app for your cleaning business',
    ['6 apps compared on real prices', 'Limits, cleaner apps and payments', 'Canadian costs to add first'],
    chat=[('in', 'Biweekly clean, 3 bed 2 bath in Airdrie. Can I book for Friday?'), ('out', 'Yes! Your price is shown before you book. Friday 9 am is open.'), ('in', 'Booked and paid. Thanks!')]))
I.save(P+'must-do', I.checklist('What a cleaning booking app must do', [
    ('Instant prices', 'By rooms, size, extras and frequency.'),
    ('Recurring visits', 'Weekly, biweekly, monthly. Skip in seconds.'),
    ('Cleaner phone app', 'Jobs, addresses, notes, checklists.'),
    ('Card payments', 'Saved at booking, charged after the clean.'),
    ('Reminders', 'A message the day before each visit.'),
    ('Reviews and rebooking', 'Ask happy clients, win back quiet ones.')], kicker='Booking app checklist', cols=3))
I.save(P+'compare', I.compare('Cleaning booking apps at a glance', ['App', 'Starts at (per month)', 'Limit to watch', 'Cleaner app'], [
    ['Jobber', 'US$29 yearly, US$49 monthly', '~1 user, +US$29 each', '+Yes'],
    ['ZenMaid', 'US$19 + US$4 per user', '~40 appointments on Starter', '+Yes'],
    ['BookingKoala', 'US$27', '~5 providers on Starter', '+Yes'],
    ['Launch27', '$75', '~Cleaner apps on Plus, $299', '~Top plan'],
    ['Maidily', 'Free, then $29', '~10 jobs free, 50 on Start', '+Yes'],
    ['Cleaning Digital', 'US$24.50 (50% off)', '+Unlimited cleaners', '+Yes']],
    kicker='Pricing pages checked December 20, 2026'))
I.save(P+'real-cost', I.checklist('Work out the real monthly cost', [
    ('The plan you need', 'Texts and branding included?'),
    ('Everyone who logs in', 'Cleaners, leads, office.'),
    ('Job or appointment caps', '25 biweekly clients = 50 cleans.'),
    ('Exchange rate', 'Most prices are in US dollars.'),
    ('Card processing', 'A fee on every payment.'),
    ('Setup time and tax', 'GST or HST, and your hours.')], kicker='Before you compare', cols=3))
I.save(P+'fit', I.compare('Which booking app fits your business?', ['Your business', 'Look for', 'Why'], [
    ['Solo or new', '+Free or low flat price', 'Room to grow without a cap'],
    ['Residential team', '+Unlimited cleaners, recurring', 'Bill stays steady as you hire'],
    ['Carpet or windows', '+Price by rooms or panes', 'One-off jobs, priced by measure'],
    ['Commercial', '~Quote request path', 'Offices book after a walkthrough']],
    kicker='Start from how customers buy'))
I.save(P+'trial-steps', I.steps('Test a booking app in 14 days', [
    ('Real prices', 'Your services, add-ons, minimum.'),
    ('Book yourself', 'On your phone, on mobile data.'),
    ('One cleaner', 'A week of real jobs.'),
    ('Real payment', 'Charge, refund, check payout.'),
    ('Reschedule', 'Move, skip and cancel a visit.')], kicker='Free trial plan'))
print('images done')
