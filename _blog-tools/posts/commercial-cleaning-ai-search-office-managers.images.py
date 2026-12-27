# Infographics for this post. Run from repo root: python3 _blog-tools/posts/<slug>.images.py
import sys; sys.path.insert(0, '_blog-tools'); import illus as I
P = 'assets/blog/office-ai-shortlist-'
I.save(P+'cover', I.cover('Commercial cleaning and AI search', 'How office managers use AI to shortlist janitorial companies',
    ['Answer the security, insurance and schedule questions', 'Show proof from real commercial clients',
     'Make a walkthrough easy to request']))
I.save(P+'g2-survey', I.stat_row('What one survey found about business buyers and AI chat', [
    ('Half', 'said they now start the buying journey in an AI chatbot, not Google Search'),
    ('87%', 'said AI chatbots are changing the way they research'),
    ('#1', 'AI chat was their top source for building a shortlist')],
    kicker='G2 survey of 1,000+ B2B software buyers, Oct 2025',
    note='Software buyers, not cleaning buyers, and not Canada-specific. A direction, not a forecast.'))
I.save(P+'buyer-questions', I.checklist('Six questions office managers ask before shortlisting', [
    ('Who has our keys?', 'Key, fob and alarm code handling, staff checks'),
    ('Are you insured?', 'Liability coverage and WCB in good standing'),
    ('Can you clean after hours?', 'Evenings, overnight, weekends, same crew'),
    ('Who supplies what?', 'Products, paper, soap, equipment, WHMIS'),
    ('How do you check quality?', 'Inspections, one contact, fast fixes'),
    ('What are the terms?', 'Contract length, notice, what changes the price')],
    kicker='The risk questions behind the shortlist', cols=2))
I.save(P+'pages-map', I.compare('Which page answers each buyer question', ['Buyer question', 'Where to answer it', 'Proof to add'], [
    ['Security and keys', 'How we work page', 'Written key and alarm policy'],
    ['Insurance and WCB', 'Trust or About section', 'Certificate and clearance on request'],
    ['After-hours schedule', 'Each commercial service page', 'Days, times, how issues are reported'],
    ['Contracts and pricing', 'Pricing section and FAQ', 'What changes the price, notice period']],
    kicker='One clear home for each answer'))
I.save(P+'path', I.steps('How a commercial cleaning shortlist often forms', [
    ('Ask AI', 'A few names for the city and building type'),
    ('Read sites', 'Do they answer our questions?'),
    ('Check proof', 'Reviews from other businesses'),
    ('Invite in', 'Two or three walkthroughs'),
    ('Compare', 'Written scope, quote and terms')],
    kicker='You can drop off at any step'))
print('images done')
