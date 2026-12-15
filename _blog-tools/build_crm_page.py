"""Builds crm-and-automation-for-cleaning-companies.html from the AI receptionist page shell.
Run from the repo root: python3 _blog-tools/build_crm_page.py
"""
import json
import re
import html

SLUG = 'crm-and-automation-for-cleaning-companies'
SITE = 'https://cleaningdigital.ca/'
TITLE = 'CRM and Automation for Cleaning Companies | CleaningDigital'
DESC = ('A ready-made client growth system for Canadian cleaning companies: CRM, quote follow-up, '
        'review requests, recurring client campaigns, referrals and win-back, set up for your business.')
PHONE_HREF = 'tel:+15878125606'
PHONE = '+1 (587) 812-5606'

def svg(paths, size=24):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{paths}</svg>')

I = {
    'crm': '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M8 13h4M8 16h8"/>',
    'pipe': '<path d="M4 6h16M7 12h10M10 18h4"/>',
    'form': '<path d="M14 3H6a2 2 0 00-2 2v14a2 2 0 002 2h12a2 2 0 002-2V9z"/><path d="M14 3v6h6M8 13h8M8 17h5"/>',
    'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
    'star': '<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>',
    'cal': '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4M8 15l2.5 2.5L16 13"/>',
    'chat': '<path d="M21 12a8 8 0 01-11.6 7.1L4 20l1-4.6A8 8 0 1121 12z"/>',
    'gift': '<rect x="3" y="8" width="18" height="13" rx="2"/><path d="M12 8v13M3 12h18M12 8c-2-4-6-4-6-1s6 1 6 1zm0 0c2-4 6-4 6-1s-6 1-6 1z"/>',
    'redo': '<path d="M3 12a9 9 0 0115.5-6.2L21 8M21 3v5h-5M21 12a9 9 0 01-15.5 6.2L3 16M3 21v-5h5"/>',
    'home': '<path d="M3 11l9-7 9 7v9a1 1 0 01-1 1h-5v-6H9v6H4a1 1 0 01-1-1z"/>',
    'bldg': '<rect x="4" y="3" width="16" height="18" rx="1"/><path d="M9 7h2M13 7h2M9 11h2M13 11h2M9 15h2M13 15h2"/>',
    'key': '<circle cx="8" cy="15" r="4"/><path d="M10.8 12.2L20 3M16 7l3 3M14 9l2 2"/>',
    'tool': '<path d="M14.7 6.3a4 4 0 005 5L21 12.6 12.6 21a2.1 2.1 0 01-3-3L18 9.6"/><path d="M14.7 6.3L10 11l3 3"/>',
    'pin': '<path d="M12 21s7-6.2 7-11a7 7 0 10-14 0c0 4.8 7 11 7 11z"/><circle cx="12" cy="10" r="2.5"/>',
    'search': '<circle cx="11" cy="11" r="7"/><path d="M21 21l-4.3-4.3"/>',
    'bolt': '<path d="M13 2L4 14h7l-1 8 9-12h-7l1-8z"/>',
    'check': '<circle cx="12" cy="12" r="9"/><path d="M8 12.5l2.7 2.7L16 9.5"/>',
    'chart': '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
}

def card(icon, title, body, d):
    return (f'<div class="card rv d{d % 4}"><div class="ico">{svg(I[icon])}</div>\n'
            f'<h3>{title}</h3>\n<p>{body}</p></div>')

def checks(items):
    return '<ul class="checks">' + ''.join(f'\n<li>{x}</li>' for x in items) + '</ul>'

# ---------------------------------------------------------------- content
INCLUDED = [
    ('crm', 'A CRM built for cleaning', 'Every client, property and clean in one record. Properties and cleaning jobs are tracked separately, so you can see who lives where, what was cleaned and when.'),
    ('pipe', 'Sales pipelines', 'Separate pipelines for new home clients, commercial accounts and contractor referrals, so every quote has a clear next step and nothing sits forgotten.'),
    ('form', 'Ready-made enquiry forms', 'New client intake and quote request, commercial and property manager intake, post-construction cleaning request, vacation rental host intake and a client referral form.'),
    ('mail', 'Automatic email and text follow-up', 'A new client welcome series, a pre-clean reminder telling people what to expect, and a follow-up after the first clean.'),
    ('star', 'Review and feedback requests', 'Review requests and quick satisfaction surveys go out after a clean, with a polite follow-up if there is no reply.'),
    ('redo', 'Recurring client campaigns', 'A recurring cleaning invitation after the first visit, plus check-ins for clients who start to go quiet.'),
    ('gift', 'Referral program', 'A referral ask after the third clean, a share-the-clean invitation and a referral form, plus a nurture track for contractor and partner referrals.'),
    ('cal', 'Seasonal campaigns', 'Ready-to-send campaigns for spring cleaning, holiday prep, move season, January welcome back and Earth Day eco-friendly cleaning.'),
    ('chat', 'Website chat and one inbox', 'A chat widget for your website, with conversations, texts and emails saved against each contact so your team sees the full history.'),
]

PROBLEMS = [
    'A first clean goes well, then the client never books again because nobody asked',
    'Quotes go out and nobody follows up, so the job goes to whoever called back first',
    'Regular clients drift away quietly and you only notice months later',
    'Reviews only come in when you remember to ask, which is not often on a busy week',
    'Homeowners, offices, Airbnb hosts and builders all get the same generic reply',
    'Client details live in phones, notebooks and spreadsheets, so the team cannot see the whole picture',
    'Slow months arrive and there is nothing ready to send to past clients',
]

USES = [
    ('home', 'Residential and recurring cleaning',
     'Turn one-off cleans into bi-weekly or monthly regulars.',
     'A new client books a deep clean through your quote form. They get a welcome email and a pre-clean reminder, then a "how did we do?" message with a review link after the visit. A few days later they receive an invitation to keep the home this clean on a regular schedule, and after their third clean a referral invitation goes out.'),
    ('bldg', 'Commercial cleaning and property managers',
     'Follow up on every proposal without chasing it yourself.',
     'A property manager fills in the commercial intake form. The enquiry lands in the commercial pipeline, a welcome email explains how your program works, and a proposal follow-up goes out if they have not replied. Once they sign, a satisfaction check keeps the account healthy.'),
    ('key', 'Vacation rental turnovers',
     'Win hosts before peak season and keep them booked.',
     'A host fills in the vacation rental intake form and gets a host welcome email. Before the busy travel season, a turnover campaign reminds every host on your list to lock in their dates.'),
    ('tool', 'Post-construction cleaning',
     'Turn one big job into a builder relationship and a recurring home client.',
     'A builder sends a post-construction request. After the job, the homeowner gets a "keep it clean" follow-up offering regular cleaning, and the contractor gets a thank-you and partnership updates that encourage the next referral.'),
    ('pin', 'Companies with more than one location',
     'Run one system with location-tagged campaigns.',
     'Each client is tagged to the location that serves them, so win-back and seasonal messages come from the right local team instead of a generic head office message.'),
]

JOURNEY = [
    ('form', 'Enquiry', 'The right form for the job captures the details and adds the lead to the right pipeline.'),
    ('mail', 'Quote and follow-up', 'Your quote goes out and an automatic follow-up checks in if there is no reply.'),
    ('cal', 'First clean', 'A welcome message and pre-clean reminder set expectations before the visit.'),
    ('star', 'Review and feedback', 'A follow-up after the clean asks how it went and invites a review.'),
    ('redo', 'Recurring client', 'An invitation to book a regular schedule turns the first clean into ongoing work.'),
    ('gift', 'Referral and win-back', 'Referral asks after the third clean, and check-ins when a client goes quiet for 60 to 90 days or longer.'),
]

BENEFITS = [
    ('More first-time clients become regulars', 'Every new client is invited to book again at the right moment, instead of only when someone remembers.'),
    ('No more forgotten quotes', 'Pipelines show every open quote and the follow-up goes out on its own.'),
    ('A steady flow of reviews', 'Asking after every clean is automatic, which helps your Google Business Profile and how AI tools see your business.'),
    ('Fewer quiet slow months', 'Seasonal and win-back campaigns are ready to send to the clients you already have.'),
    ('Referrals that run themselves', 'Happy clients and contractor partners get a simple way to send work your way.'),
    ('One clear view of the business', 'Clients, properties, jobs and conversations in one place your whole team can see.'),
]

OFFER = [
    ('bolt', 'Client growth system setup', 'We set up the CRM, pipelines, forms, email and text templates and campaigns, customised with your services, areas, branding and tone. One-time setup.'),
    ('star', 'Review and reputation management', 'Automated review and feedback requests after each clean, review monitoring and reply support for your Google Business Profile.'),
    ('mail', 'Email and text campaign management', 'We write and send your seasonal, win-back and referral campaigns every month so past clients keep hearing from you.'),
    ('chat', 'AI receptionist and website chat', 'Answer calls, texts and chats around the clock and feed every enquiry straight into the CRM. <a class="link" href="ai-receptionist-for-cleaning-companies">See the AI receptionist</a>.'),
    ('cal', 'Booking system', 'Let clients book and pay online, with every booking added to their CRM record. <a class="link" href="booking-system-for-cleaning-companies">See the booking system</a>.'),
    ('chart', 'Monthly growth support', 'A monthly review of your pipelines, reviews and campaign results, with changes made for you and a plain-English summary.'),
]

GUIDE = [
    ('Who it suits', [
        'Residential cleaners who want more one-time clients to become recurring.',
        'Commercial and janitorial companies that send proposals and need consistent follow-up.',
        'Companies serving vacation rental hosts, builders or more than one location.',
        'Owners who want past clients contacted without writing every email themselves.']),
    ('What is included', [
        'CRM set up with properties and cleaning jobs.',
        'Pipelines for new clients, commercial accounts and contractor referrals.',
        'Enquiry forms, website chat and email and text templates.',
        'Review requests, follow-up, referral, seasonal and win-back campaigns.',
        'Training for you and your team.']),
    ('What is not included', [
        'Staff scheduling, payroll and job costing.',
        'Texting and messaging costs beyond the plan you choose.',
        'Paid advertising spend, which is quoted separately.']),
    ('What we need from you', [
        'Your services, service areas and how you price.',
        'Your logo, brand colours and the way you like to talk to clients.',
        'A list of past and current clients you are allowed to contact.',
        'Access to your website and Google Business Profile.']),
    ('How success is measured', [
        'How many first-time clients book a second or recurring clean.',
        'Quotes followed up and won.',
        'New reviews and feedback scores.',
        'Referrals received and past clients who come back.']),
    ('What affects timelines and results', [
        'How clean and complete your client list is.',
        'How many services and locations need their own messages.',
        'How quickly your team works the leads the system brings in.']),
]

FAQ = [
    ('What is a CRM for a cleaning company?',
     'A CRM is one place to keep every client, property, quote and conversation. Ours is set up for cleaning, so it tracks properties and cleaning jobs as well as contacts, and it runs the follow-up messages for you.'),
    ('Do I have to write all the emails and texts myself?',
     'No. The system comes with ready-made templates for welcome messages, pre-clean reminders, follow-ups, review requests, referral asks, seasonal promotions and win-back messages. We customise them with your services, prices and tone before anything goes out.'),
    ('Will it work for commercial cleaning, not just homes?',
     'Yes. There is a separate commercial pipeline, a commercial and property manager intake form, a commercial welcome email and proposal follow-up, so office and janitorial leads get messages that fit them.'),
    ('Can I use it for vacation rental and post-construction cleaning?',
     'Yes. There are dedicated intake forms and campaigns for vacation rental hosts and for post-construction jobs, including a contractor referral pipeline and partner nurture emails.'),
    ('How does it help me get more Google reviews?',
     'After a clean, the client gets a short message asking how it went with a link to leave a review, and a polite reminder if they do not reply. Asking every time, at the right moment, is what keeps reviews coming in.'),
    ('What does "win-back" mean?',
     'Win-back messages go to clients who have not booked in a while. The system checks in with clients who go quiet for 60 to 90 days and sends a win-back sequence to clients who have not booked for 180 days or more.'),
    ('Can it connect to my website and AI receptionist?',
     'Yes. The forms and chat sit on your website, and if you also use our AI receptionist, every call, text and chat lands in the same CRM.'),
    ('How much does it cost?',
     'It depends on how many services, locations and channels you need and whether you want us to manage the campaigns each month. Book a free call and we will recommend a setup and give you a clear price.'),
]

GUIDE_LINKS = [
    ('how-to-get-more-google-reviews-for-your-cleaning-company', 'How to get more Google reviews for your cleaning company'),
    ('missed-calls-cleaning-company-how-to-catch-every-lead', 'How cleaning companies stop losing leads to missed calls'),
    ('answer-facebook-instagram-whatsapp-leads-one-inbox', 'How to answer Facebook, Instagram, WhatsApp and text leads from one inbox'),
]

# ---------------------------------------------------------------- build
shell = open('ai-receptionist-for-cleaning-companies.html', encoding='utf-8').read()
b = shell.find('<main'); e = shell.find('</main>')
old_main = shell[b:e]
hero_bg = re.search(r'<div class="ph-bg".*?</div>', old_main, re.S).group(0)
related_sec = re.search(r'<section class="alt"><div class="container"><div class="sec-head center"><span class="eyebrow rv">Related services</span>.*?</section>', old_main, re.S).group(0)
work_sec = re.search(r'<section class="alt work-strip">.*?</section>', old_main, re.S).group(0)
final_cta = old_main[old_main.rfind('<section>'):]

cta_btns = (f'<a class="btn btn-primary rv btn-pill" style="margin-top:16px" href="book-a-call">Book a discovery call</a>'
            f'<a class="btn btn-ghost btn-pill" style="margin-top:16px" href="{PHONE_HREF}">Call or text: {PHONE}</a>')

parts = []
parts.append(
    f'<main id="main"><section class="page-hero ph-photo">{hero_bg}<div class="container"><div class="crumbs"><a href="/">Home</a> / '
    f'<a href="services">Services</a> / CRM and automation</div><h1>Turn every first clean into a regular client.</h1>'
    f'<p class="lead">A ready-made client growth system for cleaning companies: a CRM built for cleaning, automatic quote follow-up, '
    f'review requests, recurring client invitations, referrals and win-back campaigns. We set it up with your services, areas and branding, '
    f'so it works for homes, offices, vacation rentals and post-construction jobs.</p>'
    f'<p style="margin-top:28px"><a class="btn btn-invert btn-pill" href="book-a-call">Book a discovery call</a>'
    f'<a class="btn btn-outline-light btn-pill" href="{PHONE_HREF}">Call or text: {PHONE}</a></p></div></section>')

parts.append('<section><div class="container"><div class="sec-head center"><span class="eyebrow rv">What is included</span>\n'
             '<h2 class="rv">Everything a cleaning company needs to keep clients coming back</h2></div><div class="grid g3">'
             + ''.join(card(*c, d) for d, c in enumerate(INCLUDED)) + '</div></div></section>')

parts.append('<section class="alt"><div class="container split"><div>\n'
             '<h2 class="rv">The problem: most cleaning companies lose clients after the first clean</h2>\n'
             '<p class="lead rv" style="margin:16px 0">Winning a new client costs time and money. Keeping them is where a cleaning company becomes profitable, '
             'but follow-up is the first thing that slips when crews are busy.</p>\n'
             '<ul class="checks rv">' + ''.join(f'\n<li>{x}</li>' for x in PROBLEMS) + '</ul>' + cta_btns +
             '</div><div class="svc-art rv d1" style="background-image:url(assets/svc/crm-and-automation-for-cleaning-companies-calgary-service.webp)" '
             'role="img" aria-label="Example client journey for a cleaning company: enquiry, quote, first clean and regular bi-weekly client, with welcome email, '
             'review request, recurring invitation and referral ask" title="CRM and automation for cleaning companies">'
             f'<span class="sv-ic">{svg(I["redo"], 28)}</span></div></div></section>')

parts.append('<section><div class="container"><div class="sec-head center"><span class="eyebrow rv">How it works</span>\n'
             '<h2 class="rv">How a client moves through the system</h2></div>'
             '<div class="pr-grid" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:24px">'
             + ''.join(f'\n<article class="pr svc-pr"><div class="pr-ic">{svg(I[i], 30)}</div>\n<h3>{t}</h3>\n<p>{p}</p></article>' for i, t, p in JOURNEY)
             + '</div></div></section>')

uses_html = ''.join(
    f'\n<article class="card rv"><div class="ico">{svg(I[i])}</div>\n<h3>{t}</h3>\n<p><b>{lead}</b></p>\n<p><b>Example:</b> {ex}</p></article>'
    for i, t, lead, ex in USES)
parts.append('<section class="alt"><div class="container"><div class="sec-head"><span class="eyebrow rv">Use cases</span>\n'
             '<h2 class="rv">Built for every kind of cleaning company</h2>\n'
             '<p class="lead rv">The same system adapts to the work you do. Here is how it plays out for different types of cleaning business.</p></div>'
             '<div class="grid g2 sg-grid">' + uses_html + '</div></div></section>')

ben_html = ''.join(card('check', t, p, d) for d, (t, p) in enumerate(BENEFITS))
parts.append('<section><div class="container"><div class="sec-head center"><span class="eyebrow rv">Benefits</span>\n'
             '<h2 class="rv">What changes for your cleaning company</h2></div><div class="grid g3">' + ben_html + '</div></div></section>')

offer_html = ''.join(card(i, t, p, d) for d, (i, t, p) in enumerate(OFFER))
parts.append('<section class="alt" id="services-offered"><div class="container"><div class="sec-head center"><span class="eyebrow rv">Services and products</span>\n'
             '<h2 class="rv">What we can set up and run for you</h2>\n'
             '<p class="lead rv">Start with the client growth system, then add the pieces that fit your business. We recommend a setup on a free call.</p></div>'
             '<div class="grid g3">' + offer_html + '</div><p class="center" style="margin-top:28px;text-align:center">'
             '<a class="btn btn-primary btn-pill" href="book-a-call">Book a discovery call</a>'
             '<a class="btn btn-ghost btn-pill" href="pricing">See pricing</a></p></div></section>')

guide_cards = ''.join(f'\n<article class="card rv">\n<h3>{t}</h3>\n{checks(items)}</article>' for t, items in GUIDE)
guide_links = ''.join(f'\n<li><a href="{u}">{t}</a></li>' for u, t in GUIDE_LINKS)
parts.append('<section><div class="container"><div class="sec-head"><span class="eyebrow rv">Service guide</span>\n'
             '<h2 class="rv">What to expect from CRM and automation</h2>\n'
             '<p class="lead rv">The practical details cleaning company owners usually ask before they start.</p></div>'
             '<div class="grid g2 sg-grid">' + guide_cards + '</div><div class="grid g2 sg-grid" style="margin-top:24px">'
             '\n<article class="card rv">\n<h3>How it works with other services</h3>\n<ul class="sg-links">'
             '\n<li><a href="ai-receptionist-for-cleaning-companies">AI receptionist</a>. Every call, text and chat lands in the same CRM.</li>'
             '\n<li><a href="booking-system-for-cleaning-companies">Booking system</a>. Online bookings are added to each client record.</li>'
             '\n<li><a href="google-business-profile-for-cleaning-companies">Google Business Profile</a>. Steady review requests strengthen your Maps listing.</li></ul></article>'
             '\n<article class="card rv">\n<h3>Helpful guides</h3>\n<ul class="sg-links">' + guide_links + '</ul></article></div></div></section>')

faq_items = ''.join(f'\n<details class="rv"><summary><span class="fq-q">{q}</span></summary>\n<p>{a}</p></details>' for q, a in FAQ)
parts.append('<section class="faq-sec"><div class="container faq-grid"><div class="faq-side"><span class="eyebrow rv">FAQ</span>'
             '<h2 class="rv">CRM and automation questions answered</h2><p class="lead rv">Straight answers for cleaning company owners.</p>'
             '<div class="faq-help rv"><b>Still have a question?</b><p>Ask our team directly on a free discovery call. No pressure, just honest advice.</p>'
             '<a class="btn btn-primary btn-pill" href="book-a-call">Book a discovery call</a></div></div><div class="faq">' + faq_items + '</div></div></section>')

parts.append(related_sec)
parts.append(work_sec)
parts.append(final_cta)
new_main = ''.join(parts)
new_main = new_main.replace('the right next step for an AI receptionist', 'the right next step for a client growth system')
air = open('ai-receptionist-for-cleaning-companies.html', encoding='utf-8').read()
gads_card = re.search(r'<a class="card rv" href="google-ads-for-cleaning-companies">.*?</a>', new_main, re.S)
if gads_card:
    ai_card = ('<a class="card rv" href="ai-receptionist-for-cleaning-companies"><div class="ico">' + svg(I['chat']) + '</div><h3>AI receptionist</h3>'
               '<p>Answer every call, text and chat and send each enquiry straight into your CRM.</p><span class="sv-link">Learn more <i aria-hidden="true">&rarr;</i></span></a>')
    new_main = new_main.replace(gads_card.group(0), ai_card)

out = shell[:b] + new_main + shell[e:]
out = out.replace('<a href="booking-system-for-cleaning-companies">Booking system</a></li><li><a href="crm-and-automation-for-cleaning-companies">CRM and automation</a></li>',
                  '<a href="booking-system-for-cleaning-companies">Booking system</a></li><li><a href="ai-receptionist-for-cleaning-companies">AI receptionist</a></li><li><a href="crm-and-automation-for-cleaning-companies">CRM and automation</a></li>')

# head
out = re.sub(r'<title>[^<]*</title>', f'<title>{TITLE}</title>', out, count=1)
for attr in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
    out = re.sub(r'(<meta ' + re.escape(attr) + r' content=")[^"]*(")', lambda m: m.group(1) + html.escape(DESC, quote=True) + m.group(2), out, count=1)
for attr in ('property="og:title"', 'name="twitter:title"'):
    out = re.sub(r'(<meta ' + re.escape(attr) + r' content=")[^"]*(")', lambda m: m.group(1) + TITLE + m.group(2), out, count=1)
out = out.replace(SITE + 'ai-receptionist-for-cleaning-companies"', SITE + SLUG + '"')

service = {"@context": "https://schema.org", "@type": "Service", "name": "CRM and Automation for Cleaning Companies",
           "serviceType": "CRM, client retention and marketing automation for cleaning companies",
           "description": DESC, "areaServed": {"@type": "Country", "name": "Canada"},
           "provider": {"@id": SITE + "#organization"}, "url": SITE + SLUG,
           "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Services and products",
                               "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": re.sub('<[^>]+>', '', t)}} for _, t, _ in OFFER]}}
faq = {"@context": "https://schema.org", "@type": "FAQPage",
       "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
    {"@type": "ListItem", "position": 2, "name": "Services", "item": SITE + "services"},
    {"@type": "ListItem", "position": 3, "name": "CRM and automation", "item": SITE + SLUG}]}
lds = re.findall(r'<script type="application/ld\+json">.*?</script>', out, re.S)
head_lds = [x for x in lds if '"@type": "Service"' in x or '"FAQPage"' in x or '"BreadcrumbList"' in x]
for i, (old, new) in enumerate(zip(head_lds, [service, faq, crumbs])):
    out = out.replace(old, '<script type="application/ld+json">' + json.dumps(new, ensure_ascii=False) + '</script>', 1)
assert len(head_lds) == 3, len(head_lds)

open(SLUG + '.html', 'w', encoding='utf-8').write(out)
print('written', SLUG + '.html', len(out))
