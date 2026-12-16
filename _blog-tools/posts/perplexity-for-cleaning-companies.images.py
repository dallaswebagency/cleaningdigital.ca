# Infographics for this post. Run from repo root: python3 _blog-tools/posts/<slug>.images.py
import sys; sys.path.insert(0, '_blog-tools'); import illus as I
P = 'assets/blog/pplx-'
I.save(P+'cover', I.cover('Perplexity for cleaning companies', 'How to get your cleaning company cited on Perplexity',
    ['Every answer shows numbered sources', 'Your website and listings both count', 'Read the citations, fix the gaps'],
    chat=[('in', 'Perplexity cited our old Yelp page with a phone number we dropped years ago. Why not our website?'),
          ('out', 'Claim and fix the Yelp page, then give your site a clear service page it can quote.')]))
I.save(P+'source-types', I.checklist('Where Perplexity finds local answers', [
    ('Business websites', 'The most common source in local AI answers.'),
    ('Listings and directories', 'Yelp often, plus sites like MapQuest.'),
    ('Social posts', 'Instagram and YouTube showed up too.'),
    ('Local articles and lists', 'News stories and "best of" roundups.')],
    kicker='From a small 2025 BrightLocal study of local AI searches', cols=2))
I.save(P+'six-steps', I.checklist('Six steps to get cited on Perplexity', [
    ('1. Let PerplexityBot in', 'Check robots.txt and firewall.'),
    ('2. Answer-first pages', 'One clear page per service.'),
    ('3. Claim listings', 'Yelp and the sites it cites.'),
    ('4. Match your details', 'Same name, phone and area.'),
    ('5. Specific reviews', 'Service and neighbourhood named.'),
    ('6. Post real work', 'Plain captions on Instagram, YouTube.')],
    kicker='Steps 1 and 2 decide if your website can be a source', cols=3))
I.save(P+'what-to-fix', I.compare('What the citations tell you', ['You see', 'What to do next'], [
    ["A competitor's service page", '+Make your page answer the same questions'],
    ['Yelp cited, you missing', '+Claim the listing and fill it in'],
    ['Old details on a listing', '-Correct it at the source first'],
    ['"Best of" lists everywhere', '~Optional. Website and listings first']],
    kicker='Look for patterns over 2-3 monthly tests'))
I.save(P+'owner-chat', I.chat('Reading our Perplexity results', [
    ('in', 'Yelp page cited twice for move-out cleaning. Still has the old number.'),
    ('out', 'We never claimed it. I will claim it today and fix the number.'),
    ('in', "The competitor's move-out page is cited every time. Ours never is."),
    ('out', "Ours has no checklist or areas. Let's write a proper move-out page."),
    ('in', 'And reviews?'),
    ('out', 'Ask move-out customers to name the service and neighbourhood.')],
    side_note=('What they planned', ['Claim and correct Yelp', 'Check PerplexityBot access', 'Write move-out and area pages', 'Ask for specific reviews']),
    kicker='Invented company and conversation'))
print('images done')
