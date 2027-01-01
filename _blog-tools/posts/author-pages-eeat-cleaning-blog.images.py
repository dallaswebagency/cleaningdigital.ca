# Infographics for this post. Run from repo root: python3 _blog-tools/posts/<slug>.images.py
import sys; sys.path.insert(0, '_blog-tools'); import illus as I
P = 'assets/blog/eeat-'
I.save(P+'cover', I.cover('Showing real expertise', 'Author pages and E-E-A-T for cleaning company websites',
    ['Put a real name on every post', 'Give each writer a short author page',
     'Show photos and tips from real jobs']))
I.save(P+'four-parts', I.compare('E-E-A-T for a cleaning company, in plain words', ['Part', 'The question behind it', 'What shows it on your site'], [
    ['Experience', 'Have you done this work?', 'Tips and photos from real jobs'],
    ['Expertise', 'Do you know it well?', 'Training, methods, honest detail'],
    ['Authority', 'Do others point to you?', 'Reviews, directories, local mentions'],
    ['Trust', '+Can people rely on you?', '+Real names, insurance, WCB, clear prices']],
    kicker='Google says trust matters most'))
I.save(P+'author-page', I.checklist('What goes on a cleaning company author page', [
    ('Real name and photo', 'No stock faces, no made-up names'),
    ('Your role and years', 'Owner since 2016, crew lead for 5 years'),
    ('What you know best', 'The services and areas you work in'),
    ('Real training', 'Only courses and certificates you hold'),
    ('How you work', 'One or two honest details'),
    ('Links that check out', 'Posts you wrote, About page, profiles')],
    kicker='Short, true and easy to check', cols=2))
I.save(P+'job-to-page', I.steps('How to turn a real job into first-hand content', [
    ('Notice', 'A question a customer asked, or a problem you solved'),
    ('Capture', 'Photos with permission, quick notes on the method'),
    ('Write', 'What you did, why, and what you would not do'),
    ('Sign it', 'Add the byline, a date and a link to the service')],
    kicker='Ten minutes on site, one useful page'))
I.save(P+'generic-vs-real', I.compare('Generic content vs first-hand content', ['On the page', 'Generic', 'First-hand'], [
    ['Who wrote it', '-Admin, or no name', '+The owner, with a bio'],
    ['Photos', '-Stock photo of a smiling cleaner', '+Your crew in a real kitchen'],
    ['Tips', '-Could be about any city', '+Hard water, grit, winter salt'],
    ['Proof', '-Best service guaranteed!', '+Insured, WCB clearance on request'],
    ['Tone', '-Passionate professionals', '+What we do, and what we skip']],
    kicker='Readers and AI can tell the difference'))
print('images done')
