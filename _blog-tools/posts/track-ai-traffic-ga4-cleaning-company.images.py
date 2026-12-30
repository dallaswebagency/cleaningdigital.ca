# Infographics for this post. Run from repo root: python3 _blog-tools/posts/<slug>.images.py
import sys; sys.path.insert(0, '_blog-tools'); import illus as I
P = 'assets/blog/ai-ga4-'
I.save(P+'cover', I.cover('Measuring AI search', 'Track visits from ChatGPT, Perplexity and Copilot in GA4',
    ['Find the AI tools in your traffic sources', 'Save one simple report for a monthly check',
     'Tie those visits to quote requests and calls']))
I.save(P+'where-ai-visits-land', I.compare('Where AI visits usually land in GA4', ['', 'Where it tends to show', 'What to do'], [
    ['ChatGPT links', 'AI Assistant, Referral or Unassigned', 'Filter by source, not channel'],
    ['Perplexity, Claude', 'Often Referral', 'Add them to your AI filter'],
    ['AI Overviews, AI Mode', 'Organic Search (google)', 'Check Search Console'],
    ['Apps with no referrer', 'Direct', 'Ask how they found you'],
    ['Saw your name, then searched', 'Organic, Maps or Direct', 'Watch branded searches']],
    kicker='One AI visit, many possible labels'))
I.save(P+'exploration-steps', I.steps('Build a saved AI traffic report', [
    ('Open Explore', 'Start a blank Free form'),
    ('Add dimensions', 'Session source / medium, landing page'),
    ('Add metrics', 'Sessions, engaged sessions, key events'),
    ('Filter source', 'Match the AI tool names'),
    ('Save and compare', 'Same report, every month')],
    kicker='About 15 minutes, once'))
I.save(P+'tie-to-quotes', I.checklist('Tie AI visits to real cleaning jobs', [
    ('Quote form as a key event', 'Count requests, not just visits'),
    ('Phone and email clicks', 'Track taps on your number'),
    ('A how-did-you-hear field', 'Add an AI tool option'),
    ('Ask on every call', 'Note the answer in your CRM'),
    ('Landing pages', 'See which pages AI sends people to'),
    ('Monthly AI test', 'Compare with what AI says about you')],
    kicker='Visits are a clue, jobs are the answer', cols=2))
I.save(P+'what-to-expect', I.stat_row('What to expect from AI traffic for a local cleaner', [
    ('Small', 'Usually a thin slice of your visits'),
    ('Lumpy', 'Some visits one month, none the next'),
    ('Partial', 'Apps, calls and AI Overviews hide some of it')],
    kicker='Read it as a trend', note='Judge it by quote requests and booked jobs, not by visit counts.'))
print('images done')
