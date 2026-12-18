# Infographics for this post. Run from repo root: python3 _blog-tools/posts/<slug>.images.py
import sys; sys.path.insert(0, '_blog-tools'); import illus as I
P = 'assets/blog/apple-'
I.save(P+'cover', I.cover('Apple Business Connect, now Apple Business', 'Siri and Apple Maps for cleaners',
    ['Free, and available in Canada', 'Claim the place card iPhone users see', 'Know the address rules first'],
    chat=[('in', 'Hey Siri, find a house cleaner near me'),
          ('out', 'Siri answers from Apple Maps. Is your company on it, and is it right?')]))
I.save(P+'where-it-shows', I.checklist('Where your Apple listing can show up', [
    ('Apple Maps', 'Search results and your place card.'),
    ('Siri', 'Spoken answers for places near me.'),
    ('Safari and Spotlight', 'Place cards when people search.'),
    ('Mail and Wallet', 'Your brand name and logo.')],
    kicker='Apple names these places in its Apple Business launch notes', cols=2))
I.save(P+'address-rule', I.compare('Can your cleaning company get a location?', ['', 'Office customers can visit', 'Home-based, you go to them'], [
    ['Apple location rule', '+Fits: customers can come in', '-Apple wants an address customers use'],
    ['Place card on Maps', '+Claim and fill it in', '~Owners report being declined'],
    ['Brand and logo', '+Yes', '+Yes, set up your brand'],
    ['What to do next', '+Complete every field', '~Fix the sources Apple reads']],
    kicker='Never invent an office or use a virtual address to get on the map'))
I.save(P+'claim-steps', I.steps('Claim your location in Apple Business', [
    ('Sign up', 'Free account with a company email.'),
    ('Verify', 'Company check, can take up to 5 business days.'),
    ('Find or add', 'Claim the old pin or add a new one.'),
    ('Fill it in', 'Name, category, hours, phone, photos.'),
    ('Ask Siri', 'Test on an iPhone after it is live.')],
    kicker='About an hour, plus Apple review time'))
I.save(P+'owner-chat', I.chat('Fixing our Apple Maps pin', [
    ('in', 'A client said Apple Maps sent her to our old rug drop-off on 17 Ave.'),
    ('out', 'We moved in the spring. Claim the pin and move it.'),
    ('in', 'Signed up. Apple wants two proofs for the company.'),
    ('out', 'Use the business licence and the new unit utility bill.'),
    ('in', 'Approved. Category, drop-off hours and real photos are in.'),
    ('out', 'Now ask Siri for rug cleaning in Calgary and check.')],
    side_note=('What they fixed', ['Claimed the existing pin', 'Moved it to the new unit', 'Matched name and phone to Google', 'Set drop-off hours', 'Added real job photos']),
    kicker='Invented company and conversation'))
print('images done')
