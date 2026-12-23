# Infographics for this post. Run from repo root: python3 _blog-tools/posts/<slug>.images.py
import sys; sys.path.insert(0, '_blog-tools'); import illus as I
P = 'assets/blog/directories-'
I.save(P+'cover', I.cover('Directories and AI search in Canada', 'The few listings that matter for cleaners',
    ['Find the sites AI cites for your city', 'Claim and complete a short list', 'Skip bulk listing packages'],
    chat=[('in', 'Best move-out cleaners in Calgary?'),
          ('out', 'Here are a few options, with sources: Google, Yelp, HomeStars...'),
          ('in', 'So those are the listings I should fix first.')]))
I.save(P+'find-sources', I.steps('How to find the directories AI cites for your city', [
    ('Questions', 'Write five your customers really ask.'),
    ('Ask', 'Perplexity, ChatGPT, Copilot, AI Mode.'),
    ('Copy', 'Every source link into one sheet.'),
    ('Count', 'Which sites keep coming back?'),
    ('Fix', 'Claim and complete those first.')],
    kicker='About half an hour, once a month or two'))
I.save(P+'tiers', I.compare('Which directories matter for a Canadian cleaner', ['Listing', 'What to do', 'Why'], [
    ['Google, Bing, Apple', '+Must have', 'Maps, voice and AI answers'],
    ['HomeStars, Yelp', '+Claim and complete', 'Review sites AI often reads'],
    ['BBB, Facebook', '+Claim and correct', 'A profile may already exist'],
    ['Chamber, trade group', '~If you are a member', 'Hard-to-fake local proof'],
    ['Bulk listing packages', '-Skip', 'Rarely cited, hard to update'],
    ['Paid link directories', '-Skip', 'Google calls it link spam']],
    kicker='Your own AI test decides the order'))
I.save(P+'red-flags', I.checklist('Signs of a directory to skip', [
    ('Lists anyone who pays', 'No checks on who you are'),
    ('No reviews, no visitors', 'Customers in your city never use it'),
    ('Never in your AI tests', 'Not cited for any of your questions'),
    ('Sold by the hundred', 'Packages of links "for rankings"')],
    kicker='Quality over quantity', cols=2))
I.save(P+'owner-chat', I.chat('From 300 listings to six that match', [
    ('in', 'Someone wants to list us on 300 directories.'),
    ('out', 'First, which sites does AI cite for Calgary cleaners?'),
    ('in', 'Google, Yelp, HomeStars, Facebook. BBB twice.'),
    ('out', 'Your Yelp page has the old phone number.'),
    ('in', 'And BBB still shows our former name.'),
    ('out', 'Fix those, finish HomeStars, skip the package.')],
    side_note=('What they did', ['Tested 5 real questions', 'Claimed the Yelp page', 'Fixed the BBB profile', 'Completed HomeStars', 'Joined the chamber directory']),
    kicker='Invented company and conversation'))
print('images done')
