# Infographics for this post. Run from repo root: python3 _blog-tools/posts/<slug>.images.py
import sys; sys.path.insert(0, '_blog-tools'); import illus as I
P = 'assets/blog/aibots-'
I.save(P+'cover', I.cover('AI crawlers and robots.txt', 'Which AI bots should your cleaning website allow?',
    ['Search crawlers can show you in answers', 'Training crawlers are a separate choice', 'Hidden blocks live in firewalls too'],
    chat=[('in', 'Does our website block ChatGPT or Perplexity?'),
          ('out', 'robots.txt allows OAI-SearchBot and PerplexityBot. GPTBot is blocked, which only affects training. Firewall settings checked too.')]))
I.save(P+'crawler-table', I.compare('AI crawlers in plain words', ['Crawler', 'Its job', 'If you block it'], [
    ['OAI-SearchBot', 'ChatGPT search results', '-Not shown in ChatGPT search answers'],
    ['GPTBot', 'OpenAI model training', '+Not used for training, search unaffected'],
    ['ChatGPT-User', 'Visits a page a user asked for', '~robots.txt may not apply'],
    ['PerplexityBot', 'Perplexity search results', '-Can drop out of Perplexity results'],
    ['Perplexity-User', 'Fetches a page a user asked for', '~Generally ignores robots.txt'],
    ['Google-Extended', 'Gemini training, non-Search grounding', '+No effect on Google Search ranking']],
    kicker='Summarized from OpenAI, Perplexity and Google docs'))
I.save(P+'three-choices', I.compare('Three choices for a cleaning company website', ['Your choice', 'ChatGPT and Perplexity search', 'AI training', 'Google Search'], [
    ['Allow everything', '+Can show you', '~Allowed', '+Unaffected'],
    ['Allow search, block training', '+Can show you', '+Opted out', '+Unaffected'],
    ['Block all AI crawlers', '-Likely left out', '+Opted out', '+Unaffected'],
    ['Block Googlebot too', '-Likely left out', '+Opted out', '-Removed from Google']],
    kicker='Most cleaning companies should pick one of the first two'))
I.save(P+'check-steps', I.steps('A 15-minute AI crawler check', [
    ('Open the file', 'Type /robots.txt after your domain.'),
    ('Find AI names', 'Disallow under OAI-SearchBot or PerplexityBot?'),
    ('Check the * rule', 'Disallow: / blocks nearly everyone.'),
    ('Ask your host', 'Firewall, CDN and plugin bot settings.'),
    ('Retest later', 'Wait a few days, then run an AI test.')], kicker='No technical skills needed for steps 1 to 3'))
I.save(P+'owner-chat', I.chat('Finding a hidden block', [
    ('in', 'ChatGPT never mentions us, even by name. Are we blocking it?'),
    ('out', 'Found two things. Our copied block list includes OAI-SearchBot and PerplexityBot.'),
    ('out', 'And Cloudflare has AI crawlers set to blocked.'),
    ('in', 'Keep GPTBot blocked, open the two search bots.'),
    ('out', 'Done. I will check again Friday.')],
    side_note=('What was blocking the site', ['A copied robots.txt list', 'A CDN AI crawler setting', 'Google was fine, so nobody noticed']),
    kicker='Invented company and conversation'))
print('images done')
