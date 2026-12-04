# Infographics for this post. Run from repo root: python3 _blog-tools/posts/<slug>.images.py
import sys; sys.path.insert(0, '_blog-tools'); import illus as I
P = 'assets/blog/ai-receptionist-vs-answering-service-'
I.save(P+'cover', I.cover('Compare your options', 'AI receptionist, answering service or hiring staff?',
    ['What each one covers', 'What each one cannot do', 'How each one is billed'],
    chat=[('in', 'Do you do weekly cleans in Tuscany? Two storey, 4 bed.'), ('out', 'Yes, we clean in Tuscany. Which day of the week suits you?'),
          ('in', 'Thursdays. Also need a quote for a carpet clean.'), ('out', 'Thursday works. I will ask Dana in our office to send the carpet quote.')]))
I.save(P+'comparison', I.compare('AI receptionist vs answering service vs hiring staff',
    ['', 'AI receptionist', 'Answering service', 'Your own receptionist'], [
    ['Hours covered', '+24/7', '~Depends on plan', '~Their shift'],
    ['Phone calls', '~On voice plans', '+Yes, live people', '+Yes'],
    ['Texts, chat and social messages', '+Yes, one inbox', '~Often extra or not offered', '~During shift'],
    ['Books into your calendar', '+Yes, if connected', '~Some, often messages only', '+Yes'],
    ['Knows your services in depth', '~What you teach it', '-Script only', '+Once trained'],
    ['How it is billed', 'Monthly plan + usage', 'Minutes or calls + overage', 'Wage + payroll costs']],
    kicker='Side by side'))
I.save(P+'how-each-is-billed', I.stat_row('How each option is billed', [
    ('Monthly plan', 'AI receptionist: tiered by channels, plus phone and text usage'),
    ('Minutes', 'Answering service: monthly bundle of minutes or calls, plus overage'),
    ('Hourly wage', 'Your own receptionist: plus CPP, EI, vacation and stat pay')],
    kicker='Cost structure', note='Compare quotes against your real monthly call and message volume.'))
I.save(P+'decision-guide', I.steps('Which option fits your cleaning company?', [
    ('Solo owner', 'AI receptionist or missed call text-back plus chat.'),
    ('2 to 5 cleaners', 'AI receptionist that books into your calendar.'),
    ('6 to 15 staff', 'Part-time office person plus AI after hours.'),
    ('Commercial', 'A person for walkthroughs, AI for the first reply.')], kicker='Decision guide'))
I.save(P+'hand-off-example', I.chat('AI first reply, person for the custom quote', [
    ('in', 'Hi, we just finished a basement reno. Can you clean up the dust before we move back in?'),
    ('out', 'We can help. Roughly how many square feet, and what day would you like?'),
    ('in', 'About 900 sq ft. Ideally next Monday.'),
    ('out', 'Thanks. Post-renovation cleans are quoted by our office manager. I have passed on your details and she will text you today.')],
    side_note=('Hand-off rules', ['Complaints and damage go to the owner', 'Custom and commercial quotes go to the office',
                                 'Regular cleans in your area get booked', 'Unsure? Pass it on with the details']), kicker='Combine them'))
print('images done')
