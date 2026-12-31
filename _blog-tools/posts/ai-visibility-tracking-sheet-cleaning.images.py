# Infographics for this post. Run from repo root: python3 _blog-tools/posts/<slug>.images.py
import sys; sys.path.insert(0, '_blog-tools'); import illus as I
P = 'assets/blog/ai-log-'
I.save(P+'cover', I.cover('Measuring AI search', 'A simple monthly AI visibility log for cleaning companies',
    ['Ask the same questions every month', 'Score each answer from 0 to 3',
     'Watch how often you are named over 3 to 6 months']))
I.save(P+'columns', I.compare('The columns in your monthly AI visibility log', ['Column', 'What to write', 'Example'], [
    ['Date and run', 'The day, and run 1 or 2', 'Jan 4, run 2'],
    ['Tool', 'Which AI tool you asked', 'Copilot'],
    ['Question', 'A short label for the question', 'Move-out in Mission'],
    ['Score', '0, 1, 2 or 3', '2'],
    ['Others named', 'Other cleaners in the answer', '3 companies'],
    ['Sources cited', 'Sites the tool linked to', 'A local directory'],
    ['Notes', 'Anything wrong or odd', 'Old phone number']],
    kicker='The Answers tab, one row per answer'))
I.save(P+'score', I.compare('Score every AI answer from 0 to 3', ['Score', 'What it means', 'What to do'], [
    ['0', '-You were not named', 'See who was named and why'],
    ['1', '~Named, but details are wrong', 'Fix the source of the wrong fact'],
    ['2', '+Named, details are right', 'Protect it: reviews, current listings'],
    ['3', '+Named, and your site or listing cited', 'Keep that page up to date']],
    kicker='Position is ignored on purpose'))
I.save(P+'summary', I.checklist('What goes on the monthly summary tab', [
    ('Mention rate', 'Share of answers that name you'),
    ('By tool and question', 'Where you win and where you do not'),
    ('Wrong details', 'How many 1 scores, and what was wrong'),
    ('Top sources cited', 'The sites worth your time'),
    ('Competitors named', 'Who shows up instead of you'),
    ('What you changed', 'One line per fix this month')],
    kicker='One column per month', cols=2))
I.save(P+'trend', I.stat_row('How to read your log over time', [
    ('Month 1', 'Your baseline, no verdict yet'),
    ('Month 3', 'First average and first pattern'),
    ('Month 6', 'Judge whether your fixes are working')],
    kicker='Patience beats reacting', note='Compare three-month averages, not one month against the next, and line them up with your change log.'))
print('images done')
