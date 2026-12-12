# Infographics for this post. Run from repo root: python3 _blog-tools/posts/<slug>.images.py
import sys; sys.path.insert(0, '_blog-tools'); import illus as I
P = 'assets/blog/nap-ai-'
I.save(P+'cover', I.cover('NAP and AI search', 'Name, address and phone: one version, everywhere',
    ['One master record for your details', 'Old numbers and names cleaned up', 'A one-hour audit you can repeat'],
    chat=[('in', 'What is the phone number for a house cleaner in south Calgary?'),
          ('out', 'I found two different numbers for this company. You may want to check its website before calling...')]))
I.save(P+'five-versions', I.compare('One business, five different stories', ['Where', 'Name', 'Phone', 'Area'], [
    ['Website', '+Prairie Polish Cleaning', '+403 main line', '+Calgary and Okotoks'],
    ['Google', '+Prairie Polish Cleaning', '~Call tracking number', '+Calgary and Okotoks'],
    ['Yelp', '-Sue\'s Tidy Team', '-Old cell number', '-Okotoks only'],
    ['BBB', '-1234567 Alberta Ltd.', '+403 main line', '~No area listed'],
    ['Facebook', '~Prairie Polish YYC', '-Old cell number', '~Not filled in']],
    kicker='Invented example: spot the mismatches'))
I.save(P+'master-record', I.checklist('What goes in your master record', [
    ('Business name', 'The name customers know.'),
    ('Main phone', 'One number you control.'),
    ('Address or base', 'Shown or hidden, decided once.'),
    ('Website', 'One address, https, no typos.'),
    ('Service areas', 'Cities and neighbourhoods.'),
    ('Hours and services', 'Same wording everywhere.')], kicker='Write it once, copy it everywhere', cols=3))
I.save(P+'audit-steps', I.steps('The one-hour NAP audit', [
    ('Master record', 'Write the one true version.'),
    ('Your website', 'Header, footer, contact, schema.'),
    ('Big profiles', 'Google, Bing, Apple, Facebook.'),
    ('Old details', 'Search old numbers and names.'),
    ('Directories', 'Fix, merge or close listings.')], kicker='About ten minutes each'))
I.save(P+'ai-confused', I.chat('When details disagree, AI hedges', [
    ('in', 'Can you give me the number for Prairie Polish Cleaning in Calgary?'),
    ('out', 'I found two numbers for Prairie Polish Cleaning. One is on its website, the other on an older directory listing.'),
    ('out', 'Some listings also use the name Sue\'s Tidy Team. It may be best to confirm on the company\'s site.'),
    ('in', 'Not sure which is right. Who else cleans houses in south Calgary?')],
    side_note=('What the customer sees', ['Two phone numbers', 'Two business names', 'A reason to call someone else']),
    kicker='Invented example'))
print('images done')
