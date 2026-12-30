"""Builds the two listing service pages from the Google Business Profile page shell:
  apple-maps-listing-for-cleaning-companies.html
  chatgpt-business-listing-for-cleaning-companies.html
and wires them into the menu, footer, services page, sitemap and llms.txt.
Safe to re-run. Run from the repo root: python3 _blog-tools/build_listing_pages.py
"""
import glob
import html
import json
import re

SITE = 'https://cleaningdigital.ca/'
SHELL = 'google-business-profile-for-cleaning-companies'
A = 'apple-maps-listing-for-cleaning-companies'
C = 'chatgpt-business-listing-for-cleaning-companies'
TODAY = '2026-12-30'
CALL = '<a class="btn btn-ghost btn-pill" href="tel:+15878125606">Call or text: +1 (587) 812-5606</a>'

I = {
    'pin': '<path d="M12 21s7-6.2 7-11a7 7 0 10-14 0c0 4.8 7 11 7 11z"/><circle cx="12" cy="10" r="2.5"/>',
    'search': '<circle cx="11" cy="11" r="7"/><path d="M21 21l-4.3-4.3"/>',
    'check': '<circle cx="12" cy="12" r="9"/><path d="M8 12.5l2.7 2.7L16 9.5"/>',
    'shield': '<path d="M12 3l7 3v5c0 5-3.2 8.4-7 10-3.8-1.6-7-5-7-10V6z"/><path d="M9 12l2 2 4-4"/>',
    'edit': '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13 7l4 4"/>',
    'photo': '<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="9" cy="10" r="1.8"/><path d="M4 18l5-5 4 4 3-3 5 4"/>',
    'phone': '<rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11 18h2"/>',
    'chat': '<path d="M21 12a8 8 0 01-11.6 7.1L4 20l1-4.6A8 8 0 1121 12z"/>',
    'chart': '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
    'web': '<rect x="3" y="4" width="18" height="14" rx="2"/><path d="M8 21h8M12 18v3"/>',
    'link': '<path d="M9 15l6-6M10 6l2-2a4 4 0 016 6l-2 2M14 18l-2 2a4 4 0 01-6-6l2-2"/>',
}


def svg(n, s=24):
    return (f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[n]}</svg>')


NO_CSS = ('<style>.checks.no li::before{background:#C8102E url("data:image/svg+xml,%3Csvg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 24 24\' fill=\'none\' '
          'stroke=\'white\' stroke-width=\'3\' stroke-linecap=\'round\'%3E%3Cpath d=\'M8 8l8 8M16 8l-8 8\'/%3E%3C/svg%3E") center/14px no-repeat!important;content:""!important}</style>')


def ul(items, title=''):
    no = title in ('Usually not eligible', 'What is not included')
    return f'<ul class="checks{" no" if no else ""}">' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'


PAGES = {
    A: dict(
        crumb='Apple Maps listing', menu='Apple Maps listing',
        title='Apple Maps Listing Setup for Cleaning Companies | Canada',
        desc='Apple Maps listing setup for cleaning companies in Canada. We check if you qualify, claim or fix your place card in Apple Business and match it to Google.',
        service='Apple Maps listing setup (Apple Business)',
        h1='Apple Maps listing setup for cleaning companies.',
        lead='When someone with an iPhone asks Siri for a cleaner or looks you up in Apple Maps, they see Apple\'s information, not Google\'s. We check whether your company qualifies for a listing, then claim it, correct it and keep it matched to the rest of your business details.',
        inc_h='What we set up on your Apple listing',
        inc=[('shield', 'Eligibility check first', 'Before you pay for setup, we compare your business address with Apple\'s location rules and tell you plainly if a listing is realistic.'),
             ('search', 'Find what Apple already shows', 'Apple may already have a pin for your company. We look for old, duplicate or wrong listings before adding anything new.'),
             ('check', 'Claim and verification', 'We guide you through signing up for Apple Business, the free platform that replaced Apple Business Connect, and get your proof of business ready.'),
             ('edit', 'Complete place card', 'Business name, category, hours, phone, website and map pin filled in properly, so customers get the right details the first time.'),
             ('photo', 'Logo and real photos', 'Your logo, cover image and genuine photos of your team, counter or finished work, sized and chosen for the card.'),
             ('phone', 'iPhone and Siri test', 'Once Apple approves the listing, we check it in Maps, Siri, Safari and Spotlight and fix anything that looks wrong.')],
        fit_h='Does your cleaning company qualify?',
        fit_lead='Apple is stricter than Google about who gets a pin on the map. Its <a class="link" href="https://business.apple.com/docs/api/v1/guidance/location_eligibility" target="_blank" rel="noopener">location guidance</a> is written for places the public can visit.',
        fit=[('Good fit', ['An office where clients can come in', 'A rug, drapery or upholstery drop-off counter', 'A shop or commercial unit with posted hours', 'A company Apple already lists with old or wrong details']),
             ('Usually not eligible', ['A business run from a home address', 'A mobile crew with no place customers can visit', 'A mailbox, virtual office or borrowed address', 'An online-only business'])],
        fit_note='<b>Run your company from home?</b> We will tell you on the first call, and we will not invent an address to get around the rule. Your effort is better spent on a <a href="google-business-profile-for-cleaning-companies">Google Business Profile</a>, which does support service area businesses with a hidden address.',
        prob_h='Wrong details on Apple Maps cost you calls you never hear about',
        prob_lead='Updating Google does not update Apple. Many cleaning companies have moved, changed numbers or rebranded without knowing Apple still shows the old version.',
        prob=['An old address or phone number still showing on iPhones', 'A pin on the wrong building, or two pins for one company', 'Hours that say open when nobody is there', 'No logo, no photos and a category that does not match your work', 'Siri calling a different business with a similar name'],
        art=('assets/svc/apple-maps-listing-for-cleaning-companies.webp', 'Example map listing for an invented cleaning company, showing its category, opening hours, and call, website and directions buttons', 'pin'),
        steps_h='From first check to live listing',
        steps=[('search', 'Check', 'We review your address, your current Apple listing and how your details appear elsewhere.'),
               ('shield', 'Claim', 'You sign up with a company email and verify the business. We prepare the details and stay with you through each step.'),
               ('edit', 'Complete', 'We fill in the place card, add your brand and photos, and send it to Apple for review.'),
               ('phone', 'Test', 'We check the live listing on an iPhone, then hand you a short list of what to update when things change.')],
        guide_h='What to expect from Apple listing setup',
        guide=[('What is included', ['Eligibility check and a clear yes, no or maybe', 'Search for existing and duplicate listings', 'Help with Apple Business sign-up and verification', 'Place card, brand, hours, category and photos', 'A match check against your website and Google profile']),
               ('What is not included', ['Any promise that Apple will approve the listing', 'Any promise of position in Maps or Siri results', 'Made-up, virtual or borrowed addresses', 'Ads on Apple Maps, where home services are restricted by Apple\'s ad policy']),
               ('What we need from you', ['A company email address, not a personal Apple Account', 'Proof of business, such as a licence or utility bill', 'Your address and the hours customers can visit', 'Your logo and a few real photos']),
               ('What affects timing', ['Apple says organization checks can take up to five business days', 'Whether an old listing needs correcting first', 'How quickly you can supply documents', 'Whether Apple asks for more information'])],
        article='<h2>Is Apple Business Connect the same thing?</h2><p>Yes, with a new name. Apple replaced Apple Business Connect with Apple Business on April 14, 2026, and existing claimed locations moved over. If you set up a listing before then, you do not need to start again, but it is worth signing in to check that everything came across correctly.</p>'
                '<h2>Does Apple charge for a listing?</h2><p>No. Claiming and managing a location in Apple Business is free. What you pay us for is the checking, set-up, corrections and testing. If you would rather do it yourself, our <a href="apple-business-connect-cleaning-company">step-by-step Apple Business guide</a> covers the whole process.</p>'
                '<h2>Where Apple fits beside Google</h2><p>Google should still come first for most cleaning companies. Apple is the next listing to get right if you have a location customers can visit. We explain how to choose in <a href="apple-maps-vs-google-business-profile-cleaning-company">Apple Maps vs Google Business Profile</a>.</p>'
                '<h2>You keep control of the account</h2><p>The Apple Business account belongs to your company. You decide what access to share with us and you can remove it at any time. If we stop working together, the listing stays with you.</p>',
        price='<b>A clear price after the check.</b> Every company starts from a different place: some have no listing, some have two wrong ones. We check your eligibility first, then give you a fixed price in CAD before any work begins. If Apple\'s rules rule you out, we will say so.',
        faq=[('Can a home-based cleaning business get on Apple Maps?', 'Usually not. Apple\'s location guidance says a listing must not be created for a residential address, a mobile business or a place the public cannot visit. Google Business Profile is the better choice, because it lets you hide your address and show a service area.'),
             ('Is an Apple Maps listing free?', 'Yes. Apple does not charge to claim or manage a location in Apple Business. Our fee covers the eligibility check, set-up, corrections and testing.'),
             ('What happened to Apple Business Connect?', 'Apple replaced it with Apple Business on April 14, 2026. Claimed locations and place card details moved across automatically.'),
             ('How long does it take?', 'Apple says verifying your organization can take up to five business days. Location reviews and corrections can add time, so we do not promise a fixed date.'),
             ('Will my Google changes show on Apple Maps?', 'No. They are separate listings. If you change your phone number, hours or address, both need updating.'),
             ('Can you guarantee that Siri will recommend my company?', 'No. Nobody can. We can make sure the information Apple holds is accurate and complete, which is the part you control.'),
             ('Can you fix a listing that shows the wrong address?', 'Often, yes. We help you claim the existing pin, verify the company and submit the correction. Apple makes the final decision.'),
             ('How much does Apple listing setup cost?', 'It depends on whether you have a listing already and what needs fixing. Book a free call and we will check it, then give you a fixed price in CAD.')],
        rel=[(SHELL, 'pin', 'Google Business Profile', 'The first listing to get right, with support for service area businesses.'),
             (C, 'chat', 'ChatGPT business listing', 'Find and claim your profile in ChatGPT, where it is available.'),
             ('local-seo-for-cleaning-companies', 'search', 'Local and organic SEO', 'Service pages, city pages and citations on your website and beyond.')],
        cta='Book a free call and we will look up your company on Apple Maps with you and tell you whether you qualify.',
    ),
    C: dict(
        crumb='ChatGPT business listing', menu='ChatGPT business listing',
        title='ChatGPT Business Listing for Cleaning Companies | Canada',
        desc='ChatGPT business listing help for cleaning companies in Canada. We check if your profile can be claimed, guide verification and fix the details AI tools read.',
        service='ChatGPT business listing setup',
        h1='ChatGPT business listing help for cleaning companies.',
        lead='Customers now ask ChatGPT who to hire, and OpenAI has started letting businesses claim their profile. We find out whether yours can be claimed, guide you through verification, and correct the business details ChatGPT and other AI tools pick up about you.',
        inc_h='What we do for your ChatGPT listing',
        inc=[('search', 'Listing search', 'We look for your company in ChatGPT Business Hub and check that any match is really you, not a similar name in another city.'),
             ('shield', 'Claim and verification', 'If your listing can be claimed, we guide you through the options OpenAI offers, such as business phone, business email or website domain.'),
             ('edit', 'Accurate profile', 'Your name, services, website and contact details written clearly and matched to what the rest of the web says about you.'),
             ('link', 'Fix the sources', 'We correct mismatched details on your website, Google, Bing and directories, which matters whether or not you can claim yet.'),
             ('web', 'AI-ready website basics', 'We check that OpenAI\'s search crawler can reach your site and that your services, areas and contact details are easy to read.'),
             ('chart', 'Before and after check', 'We record how ChatGPT describes your company at the start, then ask the same questions again after the work.')],
        fit_h='Can your company be claimed today?',
        fit_lead='ChatGPT Business Hub opened in beta on November 10, 2026, and the rules are still changing. <a class="link" href="https://help.openai.com/en/articles/20001635-setting-up-your-business-on-chatgpt" target="_blank" rel="noopener">OpenAI\'s help page</a> says availability depends on location and business type.',
        fit=[('If your company is listed', ['We confirm it is the right business and city', 'You claim it with the method OpenAI offers', 'You complete the identity check if asked', 'We complete the profile and check the result']),
             ('If it is not listed yet', ['OpenAI generally does not let local businesses add a new listing', 'We do not create duplicates or list you as an online business', 'We strengthen your website, Google, Bing and directory details', 'We check again as access opens up in Canada'])],
        fit_note='<b>The honest position for Canada:</b> only some local listings outside the United States can be claimed right now. We check yours first, for free on a call, so you never pay for a claim that is not possible.',
        prob_h='ChatGPT may already be describing your company, and getting it wrong',
        prob_lead='AI tools put together answers from many places. When those places disagree, the answer can be out of date, incomplete or about somebody else.',
        prob=['An old phone number or address repeated as fact', 'Services you stopped offering, or key ones left out', 'Your company confused with a similar name elsewhere', 'Competitors named while you are not mentioned', 'No idea what AI tools say, because nobody has checked'],
        art=('assets/svc/chatgpt-business-listing-for-cleaning-companies.webp', 'Example AI chat where a customer asks for a move-out cleaner in Calgary and sees a business profile card for an invented cleaning company', 'chat'),
        steps_h='How we handle your ChatGPT listing',
        steps=[('search', 'Look', 'We search Business Hub and ask ChatGPT real customer questions about cleaners in your area.'),
               ('shield', 'Claim', 'If a claim is open to you, you verify with your own account while we guide each step.'),
               ('edit', 'Correct', 'We complete the profile and fix conflicting details on your website and main listings.'),
               ('chart', 'Recheck', 'We repeat the same questions, show you what changed and note what to watch next.')],
        guide_h='What to expect from ChatGPT listing help',
        guide=[('What is included', ['A Business Hub search and eligibility check', 'Guided claiming and verification where available', 'Profile details written and checked', 'Fixes to conflicting details on your main listings', 'A simple before and after record of ChatGPT\'s answers']),
               ('What is not included', ['Any promise that OpenAI will approve a claim', 'Any promise that ChatGPT will recommend you', 'Creating duplicate or misleading listings', 'ChatGPT advertising']),
               ('What we need from you', ['Someone with authority to represent the company', 'Access to your business phone, email or website domain', 'Identity or registration documents, given directly to the checker and never to us', 'Your current services, areas and contact details']),
               ('What affects results', ['Whether a listing for your company exists', 'OpenAI\'s rules for your location and business type', 'How consistent your details are across the web', 'Your reviews, website content and local reputation'])],
        article='<h2>A listing and a recommendation are different things</h2><p>Claiming a profile helps you correct what ChatGPT shows about your company. It does not make ChatGPT recommend you. Recommendations depend on what the wider web says: your service pages, reviews, directory details and local mentions. That longer job is our <a href="generative-engine-optimization-for-cleaning-companies">GEO service</a>.</p>'
                '<h2>Do you need to pay OpenAI?</h2><p>No. Claiming does not require an ads account or a paid business agreement with OpenAI. If someone tells you they can buy you a place in ChatGPT\'s answers, be careful.</p>'
                '<h2>Want to try it yourself first?</h2><p>Our guide on <a href="how-to-list-your-cleaning-business-in-chatgpt">how to list your cleaning business in ChatGPT</a> shows every step with screenshots. You can also run our <a href="check-if-ai-recommends-your-cleaning-company">15-minute AI visibility test</a> to see what the main tools say about you today.</p>'
                '<h2>Your account stays yours</h2><p>The person who represents your company claims the profile with their own ChatGPT account. After that, OpenAI lets the business give an agency access. You never need to share a password with us, and you can remove our access whenever you like.</p>',
        price='<b>A clear price after a free check.</b> We look up your company first. Then you get a fixed price in CAD that covers either claiming and completing your profile, or improving the sources ChatGPT reads if claiming is not open to you yet.',
        faq=[('Can a Canadian cleaning company get listed in ChatGPT?', 'Sometimes. OpenAI says some listings outside the United States can be claimed with a business phone number or website domain. Whether yours can be claimed depends on whether it already exists and what OpenAI offers for it.'),
             ('Can you create a new ChatGPT listing for my business?', 'Usually not at the moment. OpenAI generally does not let local businesses add a new listing. If yours is missing, we improve the website and listings AI tools read, and check again as access changes.'),
             ('Is claiming a ChatGPT listing free?', 'Yes. OpenAI does not require an ads account or a paid agreement to claim. Our fee covers the checking, guidance, corrections and follow-up.'),
             ('Will ChatGPT recommend my company after I claim it?', 'Claiming does not guarantee a recommendation, and nobody can promise one. It gives you a way to correct your details, while reviews, service pages and mentions do the rest.'),
             ('How does verification work?', 'OpenAI may offer a code by business phone or email, or a record added to your website domain. A separate identity check is needed before you can publish profile changes.'),
             ('Do I need to give you my ChatGPT password?', 'No. You claim the profile with your own account, then give us access as an agency if you want us to manage it.'),
             ('Is this the same as GEO or AI SEO?', 'No. This service covers the profile and your basic business details. GEO works on earning mentions across AI tools, and AI SEO improves the pages on your website.'),
             ('How much does it cost?', 'We check your listing for free on a call, then give you a fixed price in CAD based on what is possible and what needs fixing.')],
        rel=[('generative-engine-optimization-for-cleaning-companies', 'chart', 'GEO (AI search)', 'Earn mentions when customers ask AI tools who to hire.'),
             (A, 'pin', 'Apple Maps listing', 'Claim or fix the details iPhone users see in Maps and Siri.'),
             (SHELL, 'pin', 'Google Business Profile', 'The listing most local customers still check before they call.')],
        cta='Book a free call and we will look up your company in ChatGPT with you and explain what can be claimed today.',
    ),
}

shell = open(SHELL + '.html', encoding='utf-8').read()
b, e = shell.find('<main'), shell.find('</main>')
old = shell[b:e]
hero_bg = re.search(r'<div class="ph-bg".*?</div>', old, re.S).group(0)
work = re.search(r'<section class="alt work-strip">.*?</section>', old, re.S).group(0)
final = old[old.rfind('<section>'):]


def build(slug, p):
    m = [f'<main id="main"><section class="page-hero ph-photo">{hero_bg}<div class="container"><div class="crumbs"><a href="/">Home</a> / <a href="services">Services</a> / {p["crumb"]}</div>'
         f'<h1>{p["h1"]}</h1><p class="lead">{p["lead"]}</p><div class="hero-ctas" style="display:flex;gap:12px;flex-wrap:wrap;justify-content:center;margin-top:24px">'
         f'<a class="btn btn-primary btn-pill" href="book-a-call">Book a call</a>{CALL}<a class="btn btn-ghost" href="mailto:karen@cleaningdigital.ca">Email us</a></div></div></section>']
    fit = ''.join(f'<article class="card rv"><h3>{t}</h3>{ul(x, t)}</article>' for t, x in p['fit'])
    m.append(f'<section><div class="container"><div class="sec-head center"><span class="eyebrow rv">Check first</span><h2 class="rv">{p["fit_h"]}</h2><p class="lead rv">{p["fit_lead"]}</p></div>'
             f'<div class="grid g2 sg-grid">{fit}</div><div class="callout rv" style="margin-top:24px"><p>{p["fit_note"]}</p></div></div></section>')
    src, alt, ic = p['art']
    m.append(f'<section class="alt"><div class="container split"><div><h2 class="rv">{p["prob_h"]}</h2><p class="lead rv" style="margin:16px 0">{p["prob_lead"]}</p>'
             f'<ul class="checks rv">{"".join(f"<li>{x}</li>" for x in p["prob"])}</ul><a class="btn btn-primary rv btn-pill" style="margin-top:16px" href="book-a-call">Check my listing</a></div>'
             f'<div class="svc-art rv d1" style="background-image:url({src})" role="img" aria-label="{alt}" title="{p["service"]} for cleaning companies"></div></div></section>')
    inc = ''.join(f'<div class="card rv d{n % 4}"><div class="ico">{svg(i)}</div><h3>{t}</h3><p>{x}</p></div>' for n, (i, t, x) in enumerate(p['inc']))
    m.append(f'<section><div class="container"><div class="sec-head center"><span class="eyebrow rv">What is included</span><h2 class="rv">{p["inc_h"]}</h2></div><div class="grid g3">{inc}</div></div></section>')
    st = ''.join(f'<article class="pr svc-pr"><div class="pr-ic">{svg(i, 30)}</div><h3>{t}</h3><p>{x}</p></article>' for i, t, x in p['steps'])
    m.append(f'<section class="alt"><div class="container"><div class="sec-head center"><span class="eyebrow rv">How it works</span><h2 class="rv">{p["steps_h"]}</h2></div>'
             f'<div class="pr-grid" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:24px">{st}</div></div></section>')
    m.append('<section class="cta-mid" data-cta="mid"><div class="container"><div class="cta-mid-in"><div><b>Not sure if you qualify?</b><span>Ask us. The first check is free and takes one short call.</span></div>'
             '<div class="cta-mid-btns"><a class="btn btn-primary btn-pill" href="book-a-call">Book a call</a><a class="btn btn-ghost" href="mailto:karen@cleaningdigital.ca">Email us</a></div></div></div></section>')
    g = ''.join(f'<article class="card rv"><h3>{t}</h3>{ul(x, t)}</article>' for t, x in p['guide'])
    m.append(f'<section><div class="container"><div class="sec-head"><span class="eyebrow rv">Service guide</span><h2 class="rv">{p["guide_h"]}</h2></div><div class="grid g2 sg-grid">{g}</div></div></section>')
    m.append(f'<section class="alt"><div class="container"><article class="article lf">{p["article"]}</article></div></section>')
    m.append(f'<section><div class="container"><div class="callout rv"><p>{p["price"]}</p><p>Next steps: <a href="book-a-call">book a free call</a>, see <a href="pricing">our packages</a> or browse <a href="services">all services</a>.</p></div></div></section>')
    fq = ''.join(f'<details class="rv"><summary><span class="fq-q">{q}</span></summary><p>{a}</p></details>' for q, a in p['faq'])
    m.append(f'<section class="faq-sec"><div class="container faq-grid"><div class="faq-side"><span class="eyebrow rv">FAQ</span><h2 class="rv">{p["crumb"]} questions from cleaning company owners</h2>'
             '<div class="faq-help rv"><b>Still have a question?</b><p>Ask our team directly on a free discovery call. No pressure, no sales script.</p><a class="btn btn-primary btn-pill" href="book-a-call">Book a discovery call</a></div></div>'
             f'<div class="faq">{fq}</div></div></section>')
    rel = ''.join(f'<a class="card rv" href="{h}"><div class="ico">{svg(i)}</div><h3>{t}</h3><p>{x}</p><span class="sv-link">Learn more <i aria-hidden="true">&rarr;</i></span></a>' for h, i, t, x in p['rel'])
    m.append(f'<section class="alt"><div class="container"><div class="sec-head center"><span class="eyebrow rv">Related services</span><h2 class="rv">More ways to get found</h2></div><div class="grid g3">{rel}</div></div></section>')
    m += [work, re.sub(r'(<h2>[^<]*</h2><p>)[^<]*(</p>)', lambda x: x.group(1) + p['cta'] + x.group(2), final, count=1)]

    head = shell[:b].replace(SITE + SHELL, SITE + slug).replace('assets/og/' + SHELL, 'assets/og/' + slug)
    head = re.sub(r'<title>[^<]*</title>', f'<title>{p["title"]}</title>', head, count=1)
    d = html.escape(p['desc'], quote=True)
    for a in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
        head = re.sub('(<meta ' + a + ' content=")[^"]*', lambda x: x.group(1) + d, head, count=1)
    for a in ('property="og:title"', 'name="twitter:title"'):
        head = re.sub('(<meta ' + a + ' content=")[^"]*', lambda x: x.group(1) + p['title'], head, count=1)
    lds = [
        {"@context": "https://schema.org", "@type": "Service", "name": p['service'] + ' for cleaning companies', "serviceType": p['service'], "description": p['desc'],
         "url": SITE + slug, "provider": {"@id": SITE + "#organization"}, "areaServed": [{"@type": "Country", "name": "Canada"}]},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p['faq']]},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": n, "name": t, "item": SITE + u} for n, (t, u) in enumerate([('Home', ''), ('Services', 'services'), (p['crumb'], slug)], 1)]}]
    f = list(re.finditer(r'<script type="application/ld\+json">.*?</script>', head, re.S))
    assert len(f) == 3
    for x, o in reversed(list(zip(f, lds))):
        head = head[:x.start()] + '<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False) + '</script>' + head[x.end():]
    out = head.replace('</head>', NO_CSS + '</head>', 1) + ''.join(m) + shell[e:]
    # menu: this page is current, not the Google page
    out = out.replace(f'href="{SHELL}" aria-current="page"', f'href="{SHELL}"')
    out = out.replace(f'<a href="{slug}">{p["menu"]}</a>', f'<a href="{slug}" aria-current="page">{p["menu"]}</a>', 1)
    assert '\u2014' not in ''.join(m), 'em dash'
    open(slug + '.html', 'w', encoding='utf-8').write(out)


def nav():
    for fn in glob.glob('*.html'):
        s = t = open(fn, encoding='utf-8').read()
        cur = lambda x: ' aria-current="page"' if fn == x + '.html' else ''
        if f'>Apple Maps listing</a><a href="google-ads' not in t:
            t = t.replace('>Google Business Profile</a><a href="google-ads', f'>Google Business Profile</a><a href="{A}"{cur(A)}>Apple Maps listing</a><a href="google-ads')
            t = re.sub(r'(>GEO \(AI search\)</a>)(?=</div>)', lambda x: x.group(1) + f'<a href="{C}"{cur(C)}>ChatGPT business listing</a>', t)
            t = t.replace('>Google Business Profile</a></li><li><a href="google-ads', f'>Google Business Profile</a></li><li><a href="{A}">Apple Maps listing</a></li><li><a href="google-ads')
            t = t.replace('>GEO</a></li><li><a href="booking-system', f'>GEO</a></li><li><a href="{C}">ChatGPT business listing</a></li><li><a href="booking-system')
        if t != s:
            open(fn, 'w', encoding='utf-8').write(t)


def services():
    s = open('services.html', encoding='utf-8').read()
    if 'id="applemaps"' in s:
        return

    def art(aid, slug, ic, title, text, suits, items, label):
        src, alt, _ = PAGES[slug]['art']
        return (f'<article class="sv svx rv" id="{aid}"><div class="sv-img" style="background-image:url({src})" role="img" aria-label="{alt}" title="{title} for cleaning companies"><span class="sv-ic">{svg(ic, 26)}</span></div>'
                f'<div class="sv-body"><h3>{title}</h3><p>{text}</p><p><b>Suits:</b> {suits}</p><ul class="checks svx-list">{"".join(f"<li>{x}</li>" for x in items)}</ul>'
                f'<div class="svx-act"><a class="btn btn-primary btn-pill" href="book-a-call">Book a discovery call</a><a class="sv-link" href="{slug}">{label} <i aria-hidden="true">&rarr;</i></a></div></div></article>')
    add = (art('applemaps', A, 'pin', 'Apple Maps listing setup', 'Get the details iPhone users see in Apple Maps and Siri right. We check that you qualify, then claim, complete and test your listing in Apple Business.',
               'cleaning companies with an office, shop or drop-off counter customers can visit.',
               ['Eligibility check before any work', 'Existing and duplicate listing search', 'Guided claim and verification', 'Category, hours, brand and photos'], 'Learn more about Apple listings')
           + art('chatgpt', C, 'chat', 'ChatGPT business listing', 'Find out whether your ChatGPT profile can be claimed, get help verifying it, and correct the details AI tools read. No one can promise a recommendation.',
                 'owners who want accurate details when customers ask ChatGPT about cleaners.',
                 ['Business Hub search and eligibility check', 'Guided claim where available', 'Fixes to conflicting business details', 'Before and after check of ChatGPT answers'], 'Learn more about ChatGPT listings'))
    mark = '</article></div></div></section><section id="leads">'
    assert s.count(mark) == 1
    s = s.replace(mark, '</article>' + add + mark[len('</article>'):])
    open('services.html', 'w', encoding='utf-8').write(s)


def lists():
    s = open('sitemap.xml', encoding='utf-8').read()
    for x in (A, C):
        if SITE + x + '<' not in s:
            s = s.replace('</urlset>', f'<url><loc>{SITE}{x}</loc><lastmod>{TODAY}</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>\n</urlset>')
    s = re.sub(r'(<loc>' + re.escape(SITE) + r'services</loc><lastmod>)[^<]*', r'\g<1>' + TODAY, s)
    open('sitemap.xml', 'w', encoding='utf-8').write(s)
    t = open('llms.txt', encoding='utf-8').read()
    if A not in t:
        k = f'- [Google Business Profile for cleaning companies]({SITE}{SHELL})\n'
        assert k in t
        t = t.replace(k, k + f'- [Apple Maps listing setup for cleaning companies]({SITE}{A}): eligibility check, claiming and completing a listing in Apple Business\n'
                      f'- [ChatGPT business listing for cleaning companies]({SITE}{C}): checking, claiming where available and correcting business details\n')
        open('llms.txt', 'w', encoding='utf-8').write(t)


if __name__ == '__main__':
    for k, v in PAGES.items():
        build(k, v)
    nav()
    services()
    lists()
    print('built', ', '.join(PAGES))
