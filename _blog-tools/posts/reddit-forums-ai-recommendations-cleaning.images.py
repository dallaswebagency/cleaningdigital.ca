# Infographics for this post. Run from repo root: python3 _blog-tools/posts/<slug>.images.py
import sys; sys.path.insert(0, '_blog-tools'); import illus as I
P = 'assets/blog/reddit-forums-'
I.save(P+'cover', I.cover('Reddit, forums and AI search', 'What people say about you in public threads counts',
    ['AI tools read public discussions', 'Private groups mostly stay private', 'Helpful beats promotional'],
    chat=[('in', 'Anyone have a move-out cleaner they would use again?'),
          ('out', 'We used a local company in March. On time, and we got the full deposit back.'),
          ('in', 'Thanks, saving this.')]))
I.save(P+'semrush-figures', I.stat_row('What one study found about Reddit in AI answers', [
    ('Top 5', 'Reddit among the most-cited sites on ChatGPT search, Google AI Mode and Perplexity'),
    ('Over half', 'of the Reddit citations were question-and-answer threads'),
    ('80%', 'of the cited Reddit posts had fewer than 20 upvotes')],
    kicker='Semrush studies, July to October 2025',
    note='General prompts, not local cleaning searches. Results swing a lot from month to month.'))
I.save(P+'public-vs-private', I.compare('Public threads and private groups are not the same', ['', 'Public forum or group', 'Private group'], [
    ['Who can read it', 'Anyone, on or off the site', 'Members only'],
    ['AI search tools', '+Can find and quote it', '~Usually cannot see it'],
    ['Word of mouth', '+Yes', '+Yes, often very local'],
    ['A bad reply', '-Stays public for years', '~Spreads by screenshot']],
    kicker='Where your name can travel'))
I.save(P+'honest-vs-spam', I.checklist('How to take part without getting banned', [
    ('Read the rules first', 'Many local groups ban ads or limit them to one thread'),
    ('Say who you are', 'I own a cleaning company. Here is what we do.'),
    ('Answer the question asked', 'Tips first, your business only if it fits'),
    ('Never fake a customer', 'No sock puppets, no staff posing as fans')],
    kicker='Helpful, open and patient', cols=2))
I.save(P+'owner-chat', I.chat('Finding a thread that mentions you', [
    ('in', 'Someone on the city subreddit asked about us.'),
    ('out', 'Good or bad?'),
    ('in', 'Mixed. One person says we were late in March.'),
    ('out', 'Was that true?'),
    ('in', 'Yes, the van broke down. We never called her.'),
    ('out', 'Reply once, calmly, and fix how you warn clients.')],
    side_note=('What they did', ['Replied once, as the owner', 'Owned the late arrival', 'Added a delay text to bookings', 'Did not argue or post as a fan']),
    kicker='Invented company and conversation'))
print('images done')
