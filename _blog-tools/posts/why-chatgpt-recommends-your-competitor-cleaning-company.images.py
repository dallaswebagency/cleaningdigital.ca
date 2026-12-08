# Infographics for this post. Run from repo root: python3 _blog-tools/posts/<slug>.images.py
import sys; sys.path.insert(0, '_blog-tools'); import illus as I
P = 'assets/blog/chatgpt-competitor-'
I.save(P+'cover', I.cover('AI search diagnosis', 'Why ChatGPT names your competitor',
    ['Five common causes', 'How to spot each one', 'The fix, in the right order'],
    chat=[('in', 'Who does post-construction cleaning in Calgary for a new build?'),
          ('out', 'A few companies that list post-construction cleaning in Calgary are...')]))
I.save(P+'five-causes', I.checklist('Five reasons AI picks the other company', [
    ('Thin service pages', 'One "Services" page says little about each job.'),
    ('Mixed-up details', 'Old phone, old name or different areas online.'),
    ('Vague reviews', '"Great job!" says nothing AI can repeat.'),
    ('Missing from sources', 'Not on the sites AI tools quote.'),
    ('Blocked crawlers', 'Your site turns away AI search bots.'),
    ('Start here', 'Find which one fits you before fixing.')], kicker='The usual suspects', cols=3))
I.save(P+'symptom-table', I.compare('What you see, and what it usually means', ['What you see', 'Likely cause', 'First fix'], [
    ['Named for one service only', 'Thin pages for the others', 'One page per service'],
    ['Wrong phone or area in answers', 'Mixed-up listings', 'Fix the source listing'],
    ['Rival quoted for "insured"', 'Proof not stated', 'Say it on your site'],
    ['Same two sites cited each time', 'You are not on them', 'Get listed, accurately'],
    ['Never named, even by name', 'Crawlers may be blocked', 'Check robots.txt']], kicker='Quick diagnosis'))
I.save(P+'ai-crawlers', I.compare('OpenAI crawlers, in plain words', ['Crawler', 'What it is for', 'If you block it'], [
    ['OAI-SearchBot', 'Finds pages for ChatGPT search', '~Not shown in search answers'],
    ['GPTBot', 'Collects pages for AI training', '+Search is not affected'],
    ['ChatGPT-User', 'Visits a page a user asked about', '~Robots rules may not apply']], kicker='Source: OpenAI crawler documentation'))
I.save(P+'fix-order', I.steps('Fix it in this order', [
    ('Unblock', 'Make sure search crawlers can read your site.'),
    ('Match', 'Same name, phone and areas everywhere.'),
    ('Explain', 'A clear page for each service you want.'),
    ('Prove', 'Specific reviews and stated insurance.'),
    ('Retest', 'Same questions, one month later.')], kicker='Cheapest and quickest first'))
print('images done')
