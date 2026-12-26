# Infographics for this post. Run from repo root: python3 _blog-tools/posts/<slug>.images.py
import sys; sys.path.insert(0, '_blog-tools'); import illus as I
P = 'assets/blog/cleaning-videos-'
I.save(P+'cover', I.cover('YouTube, Google and AI search', 'Short videos for cleaning companies',
    ['Film the questions customers already ask', 'Put each video on the matching service page',
     'Write the words around it, because AI reads them']))
I.save(P+'brightedge-figures', I.stat_row('What one study found about YouTube in AI answers', [
    ('#1', 'YouTube was the most-cited website in Google AI Overviews in the study'),
    ('29.5%', 'of AI Overviews in the sample cited YouTube'),
    ('How-to', 'Tutorials, demos, pricing and reviews were cited most often')],
    kicker='BrightEdge data, May 2024 to September 2025',
    note='An SEO vendor\'s own query set, not local cleaning searches. Shares changed week to week.'))
I.save(P+'video-ideas', I.checklist('Six cleaning videos worth filming first', [
    ('What a deep clean includes', 'A room-by-room walk-through, 2 to 4 minutes'),
    ('One task, before and after', 'An oven, a range hood or a shower door'),
    ('How to get ready for us', 'Pets, parking, valuables, what to leave out'),
    ('Move-out checklist', 'What landlords tend to look at, in order'),
    ('Meet the owner', 'Who you are, where you clean, what you stand for'),
    ('One common question', 'Do you bring supplies? Are you insured?')],
    kicker='Simple ideas, no studio needed', cols=2))
I.save(P+'where-videos-go', I.compare('Where each kind of cleaning video works', ['', 'YouTube Short', 'YouTube video', 'Business Profile'], [
    ['Length', 'Up to 3 minutes', 'Longer, 2 to 5 minutes is plenty', 'Up to 30 seconds'],
    ['Shape', 'Vertical or square', 'Horizontal', 'Phone clip is fine'],
    ['Best for', 'One quick tip or result', 'Walk-throughs and FAQs', 'Proof you do real work'],
    ['On your website', '~Possible, less common', '+Embed on service pages', '-Stays on Google']],
    kicker='Same footage, three places'))
I.save(P+'film-to-page', I.steps('From phone clip to a page AI can read', [
    ('Film', 'Steady phone, good light, client permission'),
    ('Upload', 'Plain title, real description, fixed captions'),
    ('Embed', 'On the matching service page, near the text'),
    ('Summarize', 'A few lines under the video saying what it shows'),
    ('Share', 'Short clip on your Business Profile')],
    kicker='The same five steps for every video'))
print('images done')
