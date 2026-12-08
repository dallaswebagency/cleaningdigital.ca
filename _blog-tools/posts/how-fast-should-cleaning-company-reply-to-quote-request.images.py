# Infographics for this post. Run from repo root: python3 _blog-tools/posts/<slug>.images.py
import sys; sys.path.insert(0, '_blog-tools'); import illus as I
P = 'assets/blog/reply-speed-'
I.save(P+'cover', I.cover('Lead response time', 'How fast should you reply to a quote request?',
    ['First reply in minutes', 'Price or walkthrough the same day', 'Measure your real response time'],
    chat=[('in', 'Quote form: Biweekly clean, 2 storey house in Terwillegar, starting January.'),
          ('out', 'Thanks! Do you have pets, and is the basement finished? We will send a price today.'),
          ('in', 'One cat, basement is finished.')]))
I.save(P+'hbr-findings', I.stat_row('What a Harvard Business Review audit of 2,241 companies found', [
    ('37%', 'responded to a web enquiry within an hour'),
    ('42 hrs', 'average first response, among companies that replied within 30 days'),
    ('23%', 'never responded at all')],
    kicker='The research behind speed to lead',
    note='Source: Oldroyd, McElheran and Elkington, "The Short Life of Online Sales Leads", Harvard Business Review, March 2011. US companies, all industries.'))
I.save(P+'targets-by-channel', I.compare('Suggested reply targets by channel', ['Channel', 'First reply', 'Price or next step'], [
    ['Phone call', '+Live, or within 10 min', 'On the call if you can'],
    ['Text and web chat', '+5 to 15 min', '~Same day'],
    ['Facebook, Instagram, WhatsApp', '+5 to 15 min', '~Same day'],
    ['Quote form and email', '~Within 1 hour', '~Same day'],
    ['Commercial enquiry', '~Same day', 'Walkthrough within 1 business day']], kicker='Business hours, small cleaning teams'))
I.save(P+'daily-routine', I.steps('A daily reply routine for a small team', [
    ('Morning sweep', 'Answer overnight messages first.'),
    ('One owner', 'One name on new quotes each day.'),
    ('Check-in times', 'Fixed checks between jobs.'),
    ('Instant first reply', 'A tool covers the gaps.'),
    ('Zero open quotes', 'Nothing left unanswered at day end.')], kicker='Step by step'))
I.save(P+'tracking-checklist', I.checklist('What to log for every enquiry', [
    ('Time it arrived', 'Date, hour and minute.'),
    ('Channel', 'Call, text, chat, form, social, email.'),
    ('First reply time', 'From a person or a tool.'),
    ('Who replied', 'Name, or the tool that did.'),
    ('Price or walkthrough sent', 'When the real answer went out.'),
    ('Booked?', 'Yes, no or still waiting.')], kicker='Track it for two weeks', cols=3))
print('images done')
