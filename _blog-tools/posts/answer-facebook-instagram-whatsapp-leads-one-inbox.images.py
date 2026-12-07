# Infographics for this post. Run from repo root: python3 _blog-tools/posts/<slug>.images.py
import sys; sys.path.insert(0, '_blog-tools'); import illus as I
P = 'assets/blog/one-inbox-'
I.save(P+'cover', I.cover('Social media leads', 'Answer every message from one inbox',
    ['Facebook, Instagram, WhatsApp and texts', 'Tags, owners and saved replies', 'Full history for every customer'],
    chat=[('in', 'Instagram: Do you do move-out cleans in St. Albert?'),
          ('out', 'We do! How many bedrooms, and what is your move-out date?'),
          ('in', 'WhatsApp: Can we move Friday\'s clean to Monday?')]))
I.save(P+'scattered-vs-shared', I.compare('Five apps vs one shared inbox', ['', 'Scattered apps', 'One shared inbox'], [
    ['Where messages land', '-5 apps, 3 phones', '+One screen'],
    ['Who is replying', '-Nobody knows', '+Assigned owner'],
    ['Customer history', '-Spread across apps', '+One contact record'],
    ['Replies to common questions', '~Typed each time', '+Saved replies'],
    ['Staff leaves', '-Messages leave too', '+History stays']], kicker='Why it matters'))
I.save(P+'setup-steps', I.steps('Set up one inbox in an afternoon', [
    ('List channels', 'Every place a lead can message you.'),
    ('Use business accounts', 'Off personal phones and profiles.'),
    ('Connect them', 'Chat, texts, Facebook, Instagram, WhatsApp.'),
    ('Set the rules', 'Owners, tags and saved replies.'),
    ('Test each one', 'Send a message from your own phone.')], kicker='Step by step'))
I.save(P+'tags-checklist', I.checklist('Six tags a cleaning company needs', [
    ('New quote', 'Not answered with a price yet.'),
    ('Waiting on customer', 'You replied, ball is in their court.'),
    ('Booked', 'On the calendar. Close the thread.'),
    ('Recurring client', 'Reschedules, keys, special notes.'),
    ('Commercial', 'Offices and buildings, needs a walkthrough.'),
    ('Issue', 'Complaint or damage. Owner replies.')], kicker='Keep the list short', cols=3))
I.save(P+'reply-windows', I.stat_row('How long Meta lets businesses reply', [
    ('24 hrs', 'Standard window to reply on Messenger and Instagram after a person messages you'),
    ('7 days', 'Separate window for a human to reply on Messenger, using Meta\'s Human Agent tag'),
    ('24 hrs', 'WhatsApp customer service window. After that, only approved templates')],
    kicker='For tools connected to Meta\'s business messaging platform',
    note='Source: Meta for Developers, Messenger Platform and IG Messaging API policy, and WhatsApp service messages documentation.'))
print('images done')
