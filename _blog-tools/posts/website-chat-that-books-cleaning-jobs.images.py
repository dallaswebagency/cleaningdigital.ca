# Infographics for this post. Run from repo root: python3 _blog-tools/posts/<slug>.images.py
import sys; sys.path.insert(0, '_blog-tools'); import illus as I
P = 'assets/blog/website-chat-'
I.save(P+'cover', I.cover('Website chat for cleaning companies', 'Set up a chat that actually books jobs',
    ['A specific first message', 'One question at a time', 'Every chat ends with a next step'],
    chat=[('in', 'How much for a 3 bed house every two weeks?'),
          ('out', 'Happy to help! How many bathrooms, and which neighbourhood are you in?'),
          ('in', '2.5 baths, Varsity.'),
          ('out', 'Thanks! Here is our range, and our next start date is Tuesday. Want me to hold it?')]))
I.save(P+'dead-end-vs-booking', I.compare('Dead-end chat vs booking chat', ['', 'Dead-end chat', 'Chat that books'], [
    ['First message', '-"How can we help?"', '+Names what it can do on this page'],
    ['Questions', '-Email address first', '+Job details first, contact last'],
    ['Prices', '-Guesses, or none at all', '+Your written ranges for standard jobs'],
    ['Next step', '-"We will be in touch"', '+Booked slot or booked call time'],
    ['Tricky questions', '~Waits in an inbox', '+Handed to a named person']],
    kicker='Same software, different setup'))
I.save(P+'questions-checklist', I.checklist('Six questions, in this order', [
    ('1. Type of clean', 'Regular, deep or move-out.'),
    ('2. Size', 'Bedrooms, bathrooms, basement.'),
    ('3. Date or frequency', 'Move-out date or how often.'),
    ('4. Area', 'Neighbourhood or postal code.'),
    ('5. Extras', 'Pets, oven, fridge, windows.'),
    ('6. Contact', 'Name and best way to reach.')], kicker='What the chat should ask', cols=3))
I.save(P+'move-out-chat', I.chat('A website chat that books a move-out clean', [
    ('out', 'Moving out this month? Tell me your date and I will check our open slots.'),
    ('in', 'keys due back the 31st, 1 bed condo'),
    ('out', 'Thanks! Will the unit be empty, and do you need the oven and fridge done?'),
    ('in', 'empty yes, oven + fridge too'),
    ('out', 'We have the 30th at 9 am open. Want me to book it?')],
    side_note=('What the chat did', ['Opened with the date question', 'Asked one thing at a time', 'Offered a real slot', 'Left contact details for last']),
    kicker='Move-out example'))
I.save(P+'test-steps', I.steps('Test the chat before customers do', [
    ('Real questions', 'A dozen from past enquiries, typos and all.'),
    ('Try to make it guess', 'Services, towns and discounts you do not offer.'),
    ('Finish 3 bookings', 'Check the calendar and confirmation.'),
    ('Trigger hand-offs', 'Who gets told, and how fast?'),
    ('Repeat on a phone', 'On mobile data, normal screen.')], kicker='One hour before launch'))
print('images done')
