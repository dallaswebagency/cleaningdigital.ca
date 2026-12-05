# Infographics for this post. Run from repo root: python3 _blog-tools/posts/<slug>.images.py
import sys; sys.path.insert(0, '_blog-tools'); import illus as I
P = 'assets/blog/missed-call-text-back-'
I.save(P+'cover', I.cover('Missed call text-back', 'Turn a missed call into a text conversation',
    ['How it works', '5 sample texts to copy', 'CASL basics for Canada'],
    chat=[('out', 'Hi, it\'s Prairie Sparkle Cleaning. Sorry we missed your call, we\'re on a job. What can we help with?'),
          ('in', 'Need a deep clean before family visits Saturday. 3 bed in Airdrie.'),
          ('out', 'We can help. Is Friday morning okay?')]))
I.save(P+'how-it-works', I.steps('How missed call text-back works', [
    ('Customer calls', 'They call your business number while your team is busy.'),
    ('No answer', 'The call rings out or goes to voicemail.'),
    ('Text in seconds', 'An automatic text goes out from your business number.'),
    ('Reply lands in your inbox', 'Your team or an AI receptionist carries on and books it.')], kicker='Step by step'))
I.save(P+'sample-conversation', I.chat('From missed call to booked move-out clean', [
    ('out', 'Hi, it\'s Prairie Sparkle Cleaning. Sorry we missed you, busy move-out week! Is this for a move-in or move-out clean?'),
    ('in', 'Move-out. 2 bed apartment, keys back on the 31st.'),
    ('out', 'Got it. We have the 30th open. Can we call you in 10 minutes to confirm?'),
    ('in', 'Yes please')],
    side_note=('A good text-back message', ['Names your business first', 'Says why you missed the call',
                                            'Asks one easy question', 'Stays short']), kicker='Example'))
I.save(P+'callback-timeline', I.steps('When to follow up after a missed call', [
    ('Seconds', 'Automatic text goes out.'),
    ('Minutes', 'Answer any text reply.'),
    ('Within the hour', 'Call if the job needs a conversation.'),
    ('Same day', 'Call once if there was no reply.'),
    ('Next day', 'One last follow-up, then leave it.')], kicker='Callback routine'))
I.save(P+'casl-checklist', I.checklist('CASL basics for text-back in Canada', [
    ('Reply to enquiries only', 'Text people who just called you, not cold lists.'),
    ('Name your business', 'Identify who is texting in every message.'),
    ('Offer an opt-out', 'For example: Reply STOP to opt out.'),
    ('Honour STOP fast', 'The CRTC limit is 10 business days.'),
    ('Ask before promotions', 'Get express consent for offers later on.'),
    ('Mind the time limit', 'Implied consent from an enquiry lasts 6 months.')], kicker='General information, not legal advice', cols=3))
print('images done')
