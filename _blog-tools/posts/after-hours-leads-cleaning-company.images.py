# Infographics for this post. Run from repo root: python3 _blog-tools/posts/<slug>.images.py
import sys; sys.path.insert(0, '_blog-tools'); import illus as I
P = 'assets/blog/after-hours-leads-'
I.save(P+'cover', I.cover('After-hours leads', 'How to win the 9 pm cleaning quote request',
    ['Instant, useful reply at night', 'A person follows up first thing', 'Custom prices wait for the morning'],
    chat=[('in', 'Hi, need a move-out clean for a 2 bed apartment. Keys go back on the 31st.'),
          ('out', 'Thanks! Is the place empty, and what time do you hand back the keys? We will call you by 8:30 tomorrow.'),
          ('in', 'Empty by the 30th. Keys at noon.')]))
I.save(P+'automate-vs-morning', I.compare('Tonight vs tomorrow morning', ['Enquiry', 'Tonight (automated)', 'Tomorrow morning (a person)'], [
    ['Standard home clean', '+Reply, details, book a set-price slot', 'Confirm the booking'],
    ['Move-out clean', '+Reply, ask date and key time', '~Call first, offer a slot'],
    ['Airbnb turnover', '+Reply, ask checkout date and linens', '~Call first, confirm the window'],
    ['Post-reno or heavy clean', '~Reply and ask questions only', 'Quote or walkthrough time'],
    ['Commercial or complaint', '-No pricing, no promises', 'Owner replies the same morning']],
    kicker='What to automate after hours'))
I.save(P+'turnover-chat', I.chat('An after-hours turnover enquiry, answered', [
    ('in', 'Sunday 9:22 pm: My cleaner just quit. Do you do Airbnb turnovers?'),
    ('out', 'Yes, we do turnovers. How many bedrooms, and are linens washed on site?'),
    ('in', '2 bed condo, washer in the unit. Next checkout Tuesday at 10.'),
    ('out', 'Thanks! We will call you at 8:15 tomorrow to confirm Tuesday.'),
    ('in', 'Perfect, talk then.')],
    side_note=('What the reply did', ['Answered in about a minute', 'Asked only what is needed', 'Named a time for a person', 'Left the price for the call']),
    kicker='Short-term rental example'))
I.save(P+'details-checklist', I.checklist('What the after-hours reply should collect', [
    ('Type of clean', 'Regular, deep, move-out, turnover.'),
    ('Home size', 'Bedrooms, bathrooms, basement.'),
    ('Date and time', 'Move-out keys or next checkout.'),
    ('Area', 'Neighbourhood or postal code.'),
    ('Access and extras', 'Pets, linens, parking, empty or not.'),
    ('Best callback time', 'And their preferred channel.')], kicker='Six questions, one reply', cols=3))
I.save(P+'setup-steps', I.steps('Set up after-hours coverage in one evening', [
    ('Check timestamps', 'When do enquiries really arrive?'),
    ('One reply per channel', 'Form, social, missed calls.'),
    ('Decide what books', 'Set-price jobs only.'),
    ('One inbox', 'Nothing missed in the morning.'),
    ('Morning 30 minutes', 'Overnight leads before jobs.')], kicker='Step by step'))
print('images done')
