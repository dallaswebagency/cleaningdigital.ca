# Infographics for this post. Run from repo root: python3 _blog-tools/posts/<slug>.images.py
import sys; sys.path.insert(0, '_blog-tools'); import illus as I
P = 'assets/blog/str-ai-'
I.save(P+'cover', I.cover('Short-term rental cleaning and AI search', 'When hosts ask AI to find a short-term rental cleaner',
    ['Write a turnover page, not a line on a list', 'Show timing, linens, restocking and photo reports',
     'Name the towns you cover and respect local rules']))
I.save(P+'host-chat', I.chat('What a host actually asks', [
    ('out', 'I have a 2-bed condo in Canmore on Airbnb. Who can do same-day turnovers between an 11 a.m. checkout and a 4 p.m. check-in?'),
    ('in', 'Look for a cleaner that lists turnover cleaning, covers Canmore, handles linens and restocking, and sends photos after each clean. Here are some options...'),
    ('out', 'Which of those can wash the linens and tell me when supplies run low?')],
    side_note=('What the answer looks for', ['Turnover cleaning named on its own page', 'Your towns listed in plain text',
                                            'Linen, restock and photo details', 'Reviews from hosts, not only homeowners']),
    kicker='Hosts ask in full sentences'))
I.save(P+'regular-vs-turnover', I.compare('A home clean and a turnover are different jobs', ['', 'Regular home clean', 'Short-term rental turnover'], [
    ['Timing', 'A booked day, flexible hours', 'Between checkout and check-in'],
    ['Linens', 'Usually the client\'s job', 'Strip, wash or swap, make beds'],
    ['Supplies', 'Client buys them', 'Restock and flag what is low'],
    ['Reporting', 'Often none', 'Photos, damage and lost items'],
    ['Who books', 'The homeowner', 'Host, co-host or manager']],
    kicker='Say this on your page'))
I.save(P+'turnover-steps', I.steps('One same-day turnover, start to finish', [
    ('Checkout', 'Guest leaves, you get the alert'),
    ('Strip and reset', 'Linens off, laundry on, garbage out'),
    ('Clean', 'Kitchen, baths, floors, hot tub if any'),
    ('Restock and check', 'Supplies, damage, lost items'),
    ('Report', 'Photos sent, unit ready for check-in')],
    kicker='Describe your process in these words'))
I.save(P+'page-checklist', I.checklist('What a turnover cleaning page should answer', [
    ('Towns and buildings', 'Canmore, Banff, Calgary, condo complexes'),
    ('Turnaround window', 'Same-day, back-to-back, holidays'),
    ('Linens and laundry', 'Washed, swapped or host-supplied'),
    ('Restocking', 'What you refill and how you charge'),
    ('Reports and photos', 'Damage, missing items, low supplies'),
    ('Booking and access', 'Calendar sync, lockbox, key codes')],
    kicker='Answer these and AI has something to quote', cols=2))
print('images done')
