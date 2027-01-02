# Infographics for this post. Run from repo root: python3 _blog-tools/posts/<slug>.images.py
import sys; sys.path.insert(0, '_blog-tools'); import illus as I
P = 'assets/blog/cmp-'
I.save(P+'cover', I.cover('Comparison content for AI search', 'Deep clean vs standard, flat rate vs hourly: write the answer yourself',
    ['Compare your own services, in your own words',
     'Say who each option is for, not just what it costs',
     'Keep the same answer on every page']))
I.save(P+'deep-vs-standard', I.compare('Deep clean vs standard clean: a sample split', ['Part of the home', 'Standard clean', 'Deep clean'], [
    ['Kitchen', 'Counters, sink, outside of appliances', '+Adds cabinet fronts, inside microwave'],
    ['Bathrooms', 'Toilet, tub, sink, mirrors', '+Adds scale, grout lines, fixtures'],
    ['Dusting', 'Surfaces you can reach', '+Adds baseboards, frames, switches'],
    ['Floors', 'Vacuum and mop open areas', '+Adds edges and under light furniture'],
    ['Best for', '~Regular visits', '~First visit, spring, after a reno']],
    kicker='An example: your own list will differ'))
I.save(P+'flat-vs-hourly', I.compare('Flat rate vs hourly: what the customer should know', ['Question', 'Flat rate', 'Hourly'], [
    ['Price known up front?', '+Yes, a set total', '~An estimate, then actual time'],
    ['If the job runs long', '+Your risk, not theirs', '-The bill goes up'],
    ['If the home is tidier', '~Same price', '+Pays for less time'],
    ['What you need from them', 'Size, rooms, condition, extras', 'Rough size and a time cap'],
    ['Say on the page', 'What the total includes', 'Crew size, rate, minimum, cap']],
    kicker='Neither is better: say how yours works'))
I.save(P+'fair-steps', I.steps('How to write a fair comparison', [
    ('Define both', 'One plain sentence for each option'),
    ('Show the overlap', 'What both include, so the gap is clear'),
    ('Show the gap', 'What changes: tasks, time, price method'),
    ('Say who fits', 'When you would suggest the cheaper one')],
    kicker='Four parts, in this order'))
I.save(P+'topics', I.checklist('Comparisons cleaning customers actually ask about', [
    ('Deep clean vs standard', 'Usually the first one to write'),
    ('Move-out vs deep clean', 'Empty home, inside cupboards'),
    ('Flat rate vs hourly', 'How the price is worked out'),
    ('One-time vs recurring', 'Price, scheduling, same crew'),
    ('Our supplies vs yours', 'Products, pets, allergies'),
    ('Nightly vs periodic', 'For offices and commercial space')],
    kicker='Pick the two or three you hear most', cols=2))
print('images done')
