# Infographics for this post. Run from repo root: python3 _blog-tools/posts/<slug>.images.py
import sys; sys.path.insert(0, '_blog-tools'); import illus as I
P = 'assets/blog/faq-'
I.save(P+'cover', I.cover('FAQ sections for AI search', 'Write FAQ answers AI tools will quote',
    ['Real questions from calls and chats', 'One to three sentence answers', 'On every service page'],
    chat=[('in', 'Do house cleaners in Calgary bring their own supplies?'),
          ('out', 'Answers come from pages that say it plainly. Does yours?')]))
I.save(P+'schema-timeline', I.stat_row('What happened to FAQ rich results in Google', [
    ('2023', 'Limited to well-known government and health sites'),
    ('May 2026', 'No longer shown in Google Search at all'),
    ('June 2026', 'Dropped from Search Console reports and the Rich Results Test')],
    kicker='Your FAQ text still matters. The Google dropdowns are gone.',
    note='Sources: Google Search Central blog (August 2023) and Google\'s deprecation note, as reported by Search Engine Land (May 8, 2026).'))
I.save(P+'question-steps', I.steps('Build your FAQ from real customer questions', [
    ('Collect', 'Two weeks of calls, chats, emails and quote notes.'),
    ('Group', 'Merge questions that ask the same thing.'),
    ('Pick', 'Keep the ones that come up again and again.'),
    ('Answer', 'Direct first sentence, three sentences max.'),
    ('Place', 'Put each one on the page it belongs to.')],
    kicker='About an afternoon of work once the list is in'))
I.save(P+'weak-vs-strong', I.compare('The same question, two answers', ['', 'Vague answer', 'Answer AI can quote'], [
    ['First sentence', '-Great question! We pride ourselves...', '+Yes, we bring all supplies and equipment.'],
    ['Specific details', '-Call us for details', '+Vacuum, mops, cloths and products'],
    ['Exceptions', '~Not mentioned', '+Tell us about allergies before the visit'],
    ['Length', '-One long paragraph', '+Two short sentences']],
    kicker='Write the answer you would give on the phone'))
I.save(P+'owner-chat', I.chat('Turning calls into FAQ answers', [
    ('in', 'I kept tally marks by the phone for two weeks. Same eight questions every time.'),
    ('out', 'Which ones top the list?'),
    ('in', 'Do I need to be home, do you bring supplies, and is the oven included.'),
    ('out', 'None of those are on our FAQ. It only covers payment and insurance.'),
    ('in', 'I will write short answers tonight. Oven goes on the deep clean page.'),
    ('out', 'Then we ask ChatGPT and Perplexity the same questions next month.')],
    side_note=('What they changed', ['FAQ built from real calls', 'Answers of 1 to 3 sentences', 'Service questions on service pages', 'Policies on one FAQ page', 'Monthly AI check']),
    kicker='Invented company and conversation'))
print('images done')
