# Infographics for this post. Run from repo root: python3 _blog-tools/posts/<slug>.images.py
import sys; sys.path.insert(0, '_blog-tools'); import illus as I
P = 'assets/blog/missed-calls-cleaning-company-'
I.save(P+'cover', I.cover('AI receptionist guide', 'Stop losing leads while your crew is on the job',
    ['Missed call text-back in seconds', 'Chat that answers after hours', 'Every lead in one inbox'],
    chat=[('in', 'Hi, do you do move-out cleans in Airdrie this Friday?'), ('out', 'Yes, we clean in Airdrie. How many bedrooms is the home?'),
          ('in', '3 bed, 2 bath. Empty unit.'), ('out', 'Thanks! Friday 9 am is open. Want me to book it?')]))
I.save(P+'when-calls-get-missed', I.steps('When do cleaning companies miss calls?', [
    ('Driving', 'Between homes and offices, hands on the wheel.'), ('On site', 'Gloves on, vacuum running, client present.'),
    ('Between jobs', 'Loading the van, quick lunch, supply run.'), ('After hours', 'Customers search in the evening after work.'),
    ('Weekends', 'Move-outs and Airbnb turnovers do not wait.')], kicker='A typical day'))
I.save(P+'text-back-example', I.chat('Missed call text-back in action', [
    ('out', 'Hi, this is Sparkle Clean Calgary. Sorry we missed your call, we are on a job. What type of cleaning do you need?'),
    ('in', 'Deep clean for a 2 bedroom condo in Kensington.'), ('out', 'Great. What day works best for you?'),
    ('in', 'Next Tuesday if possible.'), ('out', 'Got it. Our team will confirm a time within the hour.')],
    side_note=('Why it works', ['The caller knows you saw the call', 'They can reply by text, no phone tag',
                                'You get the job details before calling back', 'The lead does not move on to a competitor']), kicker='Example'))
I.save(P+'details-to-collect', I.checklist('6 details to collect before you call back', [
    ('Type of cleaning', 'Regular, deep, move-out, office, carpet'), ('Address or area', 'Confirms it is in your service area'),
    ('Size of the space', 'Bedrooms, bathrooms or square footage'), ('Preferred date', 'And how flexible they are'),
    ('Pets or special requests', 'Allergies, products, access notes'), ('Best way to reach them', 'Call, text or email')], kicker='Quote checklist'))
I.save(P+'voicemail-vs-answering-service-vs-ai', I.compare('Voicemail vs answering service vs AI receptionist',
    ['', 'Voicemail', 'Answering service', 'AI receptionist'], [
    ['Talks to the caller live', '-No', '+Yes', '+Yes'], ['Texts back missed callers', '-No', '~Sometimes', '+Yes'],
    ['Replies to chat and social messages', '-No', '~Rarely', '+Yes'], ['Books into your calendar', '-No', '~Depends', '+Yes'],
    ['Knows your services and areas', '~Greeting only', '~From a script', '+From your setup'], ['Works 24/7', '+Yes, passively', '~Depends on plan', '+Yes']],
    kicker='Compare your options'))
print('images done')
