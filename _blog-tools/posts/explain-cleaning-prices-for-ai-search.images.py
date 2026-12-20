# Infographics for this post. Run from repo root: python3 _blog-tools/posts/<slug>.images.py
import sys; sys.path.insert(0, '_blog-tools'); import illus as I
P = 'assets/blog/prices-'
I.save(P+'cover', I.cover('Cleaning prices and AI search', 'Explain your prices so AI can answer how much',
    ['Say what changes the price', 'Show ranges or starting prices', 'Name minimums, add-ons and fees'],
    chat=[('in', 'Roughly how much is a move-out clean for a two-bedroom condo in Calgary?'),
          ('out', 'The answer is built from pages that explain their prices. Is yours one of them?')]))
I.save(P+'three-ways', I.compare('Three ways to show prices on a cleaning website', ['', 'Exact prices', 'Ranges or "from"', 'How it is priced'], [
    ['Works best for', 'Standard and recurring cleans', 'Most home cleaning', 'Commercial and construction'],
    ['Customer knows', '+The full price', '+A fair ballpark', '~The method, not a number'],
    ['AI can answer', '+"It costs..."', '+"Usually between..."', '~"Priced by..."'],
    ['Risk', '~Must update often', '~Range too wide helps no one', '-Easy to sound vague']],
    kicker='Pick one per service. Any of them beats "call for a quote"'))
I.save(P+'price-factors', I.checklist('What changes the price of a cleaning job', [
    ('Size of the home', 'Square footage, bedrooms and bathrooms'),
    ('Type of clean', 'Standard, deep, move-out or post-construction'),
    ('Condition', 'When it was last cleaned, pets, clutter'),
    ('How often', 'Weekly, every two weeks, monthly or one-time'),
    ('Add-ons', 'Oven, fridge, inside windows, baseboards'),
    ('Location', 'Travel outside your main area, parking')],
    kicker='Name these on your site in plain words', cols=2))
I.save(P+'pricing-steps', I.steps('How to write a pricing section AI can quote', [
    ('Summary', 'One sentence on how you price this service.'),
    ('Included', 'What the base price covers.'),
    ('Numbers', 'Your ranges, starting prices or minimum.'),
    ('Extras', 'Add-ons, travel and any required fees.'),
    ('Quote', 'How to get an exact price, and how fast.')],
    kicker='Same five parts on every service page'))
I.save(P+'owner-chat', I.chat('From "call for a quote" to clear prices', [
    ('in', 'Three callers this month quoted a price they got from an AI tool. All too low.'),
    ('out', 'Where would it get a number? Our site never mentions price.'),
    ('in', 'Exactly. It must be pulling from somewhere else.'),
    ('out', 'Let us list what changes the price and give our starting prices.'),
    ('in', 'And the minimum, the oven add-on and the Okotoks travel charge.'),
    ('out', 'Same numbers on the website, the FAQ and Google. Then we test again.')],
    side_note=('What they changed', ['Pricing section on each service', 'Starting prices and a minimum', 'Add-ons with their prices', 'Tax and travel stated clearly', 'Same numbers everywhere']),
    kicker='Invented company and conversation'))
print('images done')
