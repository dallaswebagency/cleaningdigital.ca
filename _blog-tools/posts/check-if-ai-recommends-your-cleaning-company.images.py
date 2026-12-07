# Infographics for this post. Run from repo root: python3 _blog-tools/posts/<slug>.images.py
import sys; sys.path.insert(0, '_blog-tools'); import illus as I
P = 'assets/blog/ai-visibility-test-'
I.save(P+'cover', I.cover('AI search check', 'Does AI recommend your cleaning company?',
    ['Five real customer questions', 'Five AI tools, one spreadsheet', '15 minutes a month'],
    chat=[('in', 'I need a move-out clean in Mission, Calgary next week. Who should I call?'),
          ('out', 'Here are a few cleaning companies that offer move-out cleaning in Calgary...')]))
I.save(P+'five-questions', I.checklist('Five questions to ask every AI tool', [
    ('Broad service', 'Best house cleaners in Calgary?'),
    ('Service + area', 'Move-out clean in Mission next week?'),
    ('Trust', 'Insured cleaners with background checks?'),
    ('Price', 'What does a deep clean cost?'),
    ('Your name', 'What do you know about us?'),
    ('Your best work', 'Swap one in for the jobs you want.')], kicker='Ask like a customer', cols=3))
I.save(P+'15-minute-steps', I.steps('The 15-minute AI visibility test', [
    ('Set up', '2 min: a sheet, five questions, a private window.'),
    ('Ask', '8 min: ChatGPT, Gemini, Perplexity, Copilot, Google.'),
    ('Record', '3 min: named? right details? sources?'),
    ('Spot gaps', '2 min: circle the one or two that matter.')], kicker='Once a month'))
I.save(P+'scorecard', I.compare('Example scorecard: house cleaning question', ['Tool', 'Named?', 'Details right?', 'Sources cited'], [
    ['ChatGPT', '-No', '~n/a', 'Two local directories'],
    ['Gemini', '+Yes', '+Yes', 'Google Business Profile'],
    ['Perplexity', '-No', '~n/a', 'Directory, news article'],
    ['Copilot', '+Yes', '-Old phone number', 'Bing Places'],
    ['Google AI Overview', '+Yes', '+Yes', 'Company website']], kicker='Invented example to show the format'))
I.save(P+'what-results-mean', I.checklist('What your results mean', [
    ('Named, details right', 'Protect it and move to the next service.'),
    ('Named, details wrong', 'Fix the fact where it lives.'),
    ('Not named, others are', 'Copy what they have that you lack.'),
    ('Nobody named', 'An opening. Clear pages and listings win.')], kicker='Four results, four fixes', cols=2))
print('images done')
