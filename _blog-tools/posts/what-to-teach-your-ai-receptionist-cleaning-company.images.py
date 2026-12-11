# Infographics for this post. Run from repo root: python3 _blog-tools/posts/<slug>.images.py
import sys; sys.path.insert(0, '_blog-tools'); import illus as I
P = 'assets/blog/ai-receptionist-setup-'
I.save(P+'cover', I.cover('AI receptionist setup', 'What to teach your AI receptionist',
    ['Services, areas and hours', 'Prices it may say, and the ones it may not', 'Clear rules for handing off'],
    chat=[('in', 'Hi, do you clean in Okotoks?'),
          ('out', 'We do, on Tuesdays only. How many bedrooms is the home?'),
          ('in', '3 bed, 2 bath. Every two weeks.'),
          ('out', 'Thanks! I can offer Tuesday the 5th. Want me to book it?')]))
I.save(P+'worksheet', I.checklist('The AI receptionist setup worksheet', [
    ('1. Services', 'What each includes, and what you do not do.'),
    ('2. Areas', 'Where you go, where you do not.'),
    ('3. Hours and lead times', 'Office, crews, holidays.'),
    ('4. Prices', 'Ranges it may say, jobs a person quotes.'),
    ('5. Policies', 'Cancelling, pets, keys, supplies, payment.'),
    ('6. Hand-off rules', 'Book it, call back, or a person now.'),
    ('7. Test questions', 'A dozen real, awkward ones.'),
    ('Then: keep it current', 'One owner, same-day updates.')], kicker='Seven parts to write down', cols=2))
I.save(P+'ai-vs-person', I.compare('What the AI says vs what a person confirms', ['Topic', 'AI receptionist', 'A person'], [
    ['Standard prices', '+Your written prices or ranges', 'Updates the list'],
    ['Custom jobs', '-No number, not even a guess', '+Quotes after a call or visit'],
    ['Dates', '+Open slots from the calendar', 'Confirms anything unusual'],
    ['Service area', '+Yes or no from your rules', 'Decides one-off exceptions'],
    ['Discounts and refunds', '-Never on its own', '+Owner decides'],
    ['Complaints and damage', '~Takes details, hands off', '+Calls back the same day']],
    kicker='Draw the line before launch'))
I.save(P+'hand-off-chat', I.chat('A complaint, handed off the right way', [
    ('in', 'Your cleaner broke a lamp in our living room yesterday.'),
    ('out', 'I am sorry to hear that. I will get the owner for you. Can I confirm your address and the date of the clean?'),
    ('in', '42 Maple Way, Tuesday afternoon.'),
    ('out', 'Thank you. I am connecting you now. If she cannot pick up, she will call you back within the hour.')],
    side_note=('What the AI did', ['Did not argue or promise a refund', 'Took the key facts', 'Passed it to the owner', 'Gave a fallback time']),
    kicker='Hand-off example'))
I.save(P+'first-month', I.steps('The first month after launch', [
    ('Week 1', 'Read every transcript you can.'),
    ('Fix the gaps', 'Add answers it did not have.'),
    ('Rest of month', 'Read a sample each week.'),
    ('Same-day updates', 'Prices, areas, staff, holidays.'),
    ('Every month', 'Review transcripts and the worksheet.')], kicker='Keep it current'))
print('images done')
