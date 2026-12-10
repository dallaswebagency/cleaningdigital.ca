# Infographics for this post. Run from repo root: python3 _blog-tools/posts/<slug>.images.py
import sys; sys.path.insert(0, '_blog-tools'); import illus as I
P = 'assets/blog/aio-local-'
I.save(P+'cover', I.cover('Google AI search', 'AI Overviews and AI Mode for local cleaners',
    ['Same index, same core ranking systems', 'Your Business Profile still counts', 'Track it in Search Console'],
    chat=[('in', 'What does a move-out clean include, and who does them near me?'),
          ('out', 'A move-out clean usually covers inside appliances, cupboards and baseboards. Local companies that offer it include...')]))
I.save(P+'three-places', I.compare('Three places you can show up on Google', ['', 'Map pack', 'AI Overview', 'AI Mode'], [
    ['Where', 'Map with a few businesses', 'Summary at the top of results', 'Separate tab, chat style'],
    ['Feeds on', 'Business Profile, reviews', 'Web pages in the index', 'Many searches at once'],
    ['You appear as', 'A listing to tap', 'A supporting link', 'A named option or link'],
    ['Track it in', 'Business Profile', 'Search Console AI report', 'Search Console AI report']], kicker='Same search, different answers'))
I.save(P+'what-google-says', I.checklist('What Google says it takes', [
    ('Indexed', 'The page must be in Google Search.'),
    ('Snippet-eligible', 'No nosnippet blocking the text.'),
    ('Included', 'Search generative AI control left on.'),
    ('Normal SEO', 'Clear, helpful, people-first pages.'),
    ('Business Profile', 'Accurate services, areas and hours.'),
    ('Real images', 'Your own photos and video help.')], kicker='From Google Search Central', cols=3))
I.save(P+'search-console-report', I.stat_row('The Generative AI report in Search Console', [
    ('Clicks', 'Visits to your site from AI Overviews and AI Mode'),
    ('Impressions', 'Times a link to your site was shown in an AI answer'),
    ('CTR', 'Clicks divided by impressions'),
    ('Pages', 'Which pages AI answers linked, by country and device')],
    kicker='Performance, then Generative AI', note='Rolled out to all properties worldwide on August 31, 2026. Small sites may not see it until they have enough impressions.'))
I.save(P+'monthly-check', I.steps('A 20-minute Google AI check each month', [
    ('Search', 'Your top 5 customer questions.'),
    ('Note', 'AI Overview, map pack, AI Mode.'),
    ('Report', 'Open the Generative AI report.'),
    ('Profile', 'Fix services, areas, hours.'),
    ('Improve', 'Update one page, then recheck.')], kicker='Simple routine'))
print('images done')
