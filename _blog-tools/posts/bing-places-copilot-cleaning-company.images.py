# Infographics for this post. Run from repo root: python3 _blog-tools/posts/<slug>.images.py
import sys; sys.path.insert(0, '_blog-tools'); import illus as I
P = 'assets/blog/bing-'
I.save(P+'cover', I.cover('Bing Places and Copilot', 'The listing Canadian cleaners forget',
    ['Free to claim at bing.com/forbusiness', 'Import your details from Google', 'Hide your address if you work from home'],
    chat=[('in', 'A client said Copilot gave her our old number. I have never even opened Bing.'),
          ('out', 'Claim the Bing listing, fix the number and match it to Google.')]))
I.save(P+'copilot-sources', I.checklist('Where Copilot finds local details', [
    ('Your Bing Places listing', 'Name, phone, hours, area.'),
    ('Your website', 'Crawled by Bing. Check Webmaster Tools.'),
    ('Reviews', 'Copilot has linked to Google ratings.'),
    ('Other listings', 'Directories and profiles that mention you.')],
    kicker='Microsoft has not published how Copilot ranks local businesses', cols=2))
I.save(P+'setup-steps', I.checklist('Set up Bing Places in six steps', [
    ('1. Sign in', 'Use a company Microsoft account.'),
    ('2. Search first', 'Claim an old listing, no duplicates.'),
    ('3. Import or build', 'Copy Google, then check each field.'),
    ('4. Verify', 'PIN by phone, email or mail.'),
    ('5. Hide your address', 'If you clean from home.'),
    ('6. Categories, photos', 'Real crews and real jobs.')],
    kicker='About half an hour with your Google profile open', cols=3))
I.save(P+'import-vs-manual', I.compare('Import from Google or build by hand?', ['', 'Import from Google', 'Build by hand'], [
    ['Speed', '+Fast, details copied for you', '~Slower, you type each field'],
    ['Verification', '+May verify if Google is verified', '~PIN by phone, email or mail'],
    ['Accuracy', '-Copies any Google mistakes', '+Start clean if Google is outdated'],
    ['Afterwards', '~Check categories and area', '~Match details to Google']],
    kicker='Either way, use one exact name, phone and website'))
I.save(P+'owner-chat', I.chat('Fixing our Bing listing', [
    ('in', 'Found it. Bing has us with the number we dropped years ago.'),
    ('out', 'Claim it with the company account, not your personal one.'),
    ('in', 'Done. PIN came by phone. Should I import from Google?'),
    ('out', 'Yes, Google is current. Then check the hours and area.'),
    ('in', 'Street address is showing. We have no office.'),
    ('out', 'Hide it. Show Calgary, Airdrie and Chestermere instead.')],
    side_note=('What they fixed', ['Claimed the old listing', 'Matched name, phone, site', 'Hid the address', 'Added crew photos', 'Submitted site to Webmaster Tools']),
    kicker='Invented company and conversation'))
print('images done')
