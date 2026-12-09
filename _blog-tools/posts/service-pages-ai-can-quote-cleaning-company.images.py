# Infographics for this post. Run from repo root: python3 _blog-tools/posts/<slug>.images.py
import sys; sys.path.insert(0, '_blog-tools'); import illus as I
P = 'assets/blog/ai-quotable-pages-'
I.save(P+'cover', I.cover('AI search content', 'Service pages AI tools can quote',
    ['Answer the question first', 'Say what is included, and what is not', 'Areas, pricing, proof and FAQs'],
    chat=[('in', 'What does a move-out clean include in Calgary?'),
          ('out', 'A typical move-out clean covers the inside of the fridge, oven and cupboards, baseboards and window tracks...')]))
I.save(P+'building-blocks', I.checklist('What every service page needs', [
    ('Direct answer', 'What it is, who it suits, where.'),
    ('Included / not', 'Real tasks, room by room.'),
    ('Who it is for', 'Renters, landlords, families, offices.'),
    ('Where you work', 'Cities, neighbourhoods, travel fee.'),
    ('Pricing and booking', 'What changes the price, how quotes work.'),
    ('Proof and FAQs', 'Real photos, reviews, insurance, WCB.')], kicker='Six building blocks', cols=3))
I.save(P+'before-after', I.compare('One deep cleaning page, before and after', ['Section', 'Before', 'After'], [
    ['Opening', '-"Make your home shine!"', '+What, who and where in 2 lines'],
    ['Included', '-Not listed', '+Room-by-room list'],
    ['Areas', '-"Serving the region"', '+Calgary, Airdrie, Cochrane'],
    ['Pricing', '-"Call for a quote"', '+What changes the price'],
    ['Proof', '-One stock photo', '+Job photos, reviews, WCB'],
    ['FAQs', '-None', '+Five real customer questions']], kicker='Same service, rewritten'))
I.save(P+'rewrite-steps', I.steps('Rewrite one service page this week', [
    ('Pick one', 'The job you want more of.'),
    ('Collect', 'Real questions from calls and texts.'),
    ('Answer', 'Opening lines, then the task list.'),
    ('Prove', 'Own photos, reviews, insurance.'),
    ('Retest', 'Ask AI tools a few weeks later.')], kicker='One afternoon of work'))
I.save(P+'vague-vs-quotable', I.compare('Vague lines vs lines AI can quote', ['Topic', 'Vague', 'Quotable'], [
    ['Service', '-"We go above and beyond"', '+"We clean inside the oven and fridge"'],
    ['Area', '-"Serving the region"', '+"Calgary, Airdrie and Cochrane"'],
    ['Pricing', '-"Affordable rates"', '+"Price depends on size and condition"'],
    ['Trust', '-"Fully trusted team"', '+"Insured, with WCB coverage"']], kicker='Specific beats clever'))
print('images done')
