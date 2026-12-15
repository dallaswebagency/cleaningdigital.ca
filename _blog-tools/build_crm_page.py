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


CSS = """<style id="crm-page">
.crm-stats{background:var(--navy);color:#fff;padding:30px 0}
.crm-stats .container{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}
.crm-stat{border-left:2px solid rgba(255,255,255,.18);padding-left:18px}
.crm-stat b{display:block;font-family:var(--head);font-size:clamp(1.9rem,3.4vw,2.6rem);line-height:1.05;color:#fff}
.crm-stat span{display:block;margin-top:6px;color:#E9CDD3;font-size:.95rem}
.crm-groups{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}
.crm-group{background:#fff;border:1px solid var(--line);border-radius:20px;padding:28px;display:flex;flex-direction:column;gap:20px;box-shadow:0 20px 40px -32px rgba(31,20,22,.35)}
.crm-group-h{display:flex;align-items:center;gap:12px;padding-bottom:16px;border-bottom:1px solid var(--line)}
.crm-num{flex:none;width:38px;height:38px;border-radius:50%;background:var(--accent);color:#fff;font:700 1rem var(--head);display:grid;place-items:center}
.crm-group-h b{font-family:var(--head);font-size:1.15rem;color:var(--ink);line-height:1.25}
.crm-group-h small{display:block;font:500 .85rem var(--body);color:#7a6a6d}
.crm-item{display:flex;gap:14px;align-items:flex-start}
.crm-ic{flex:none;width:42px;height:42px;border-radius:12px;background:var(--tint);color:var(--accent);display:grid;place-items:center}
.crm-item h3{font-size:1.02rem;margin:0 0 4px;line-height:1.3}
.crm-item p{font-size:.94rem;line-height:1.55;color:#5c5254;margin:0}
.crm-pills{display:flex;flex-wrap:wrap;gap:6px;margin-top:10px}
.crm-pills span{font-size:.78rem;line-height:1.2;background:var(--tint);color:var(--accent-dk);border-radius:99px;padding:5px 10px}
.crm-cta-row{display:flex;flex-wrap:wrap;gap:12px;justify-content:center;margin-top:36px}
.crm-steps{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(6,1fr);gap:18px;position:relative}
.crm-steps:before{content:"";position:absolute;top:29px;left:8%;right:8%;height:2px;background:repeating-linear-gradient(90deg,var(--accent) 0 8px,transparent 8px 15px);opacity:.55}
.crm-step{position:relative;text-align:center}
.crm-dot{position:relative;z-index:1;width:58px;height:58px;margin:0 auto 14px;border-radius:50%;background:#fff;border:2px solid var(--accent);color:var(--accent);display:grid;place-items:center}
.crm-step:last-child .crm-dot{background:var(--accent);color:#fff}
.crm-step small{display:block;font:700 .72rem var(--body);letter-spacing:.1em;text-transform:uppercase;color:var(--accent);margin-bottom:4px}
.crm-step h3{font-size:1.05rem;margin:0 0 6px}
.crm-step p{font-size:.92rem;line-height:1.5;color:#5c5254;margin:0}
.crm-tabs{display:grid;grid-template-columns:290px 1fr;gap:28px;align-items:start}
.crm-tablist{display:flex;flex-direction:column;gap:10px}
.crm-tab{display:flex;align-items:center;gap:12px;width:100%;text-align:left;padding:14px 16px;border:1px solid var(--line);border-radius:14px;background:#fff;font:600 .98rem var(--head);color:var(--ink);cursor:pointer;transition:background .2s,border-color .2s,color .2s}
.crm-tab:hover{border-color:var(--accent)}
.crm-tab .crm-ic{width:36px;height:36px;border-radius:10px}
.crm-tab[aria-selected="true"]{background:var(--accent);border-color:var(--accent);color:#fff}
.crm-tab[aria-selected="true"] .crm-ic{background:rgba(255,255,255,.18);color:#fff}
.crm-panel{display:none;background:#fff;border:1px solid var(--line);border-radius:22px;padding:34px;grid-template-columns:1fr 1fr;gap:32px;box-shadow:0 24px 48px -36px rgba(31,20,22,.4)}
.crm-panel.on{display:grid}
html.no-js .crm-panel{display:grid;margin-bottom:18px}
.crm-panel h3{font-size:1.35rem;margin:0 0 10px}
.crm-panel .crm-lead{font-weight:600;color:var(--ink);margin:0 0 12px}
.crm-panel p{color:#5c5254;line-height:1.6}
.crm-panel .btn{margin-top:18px}
.crm-flow-h{font:700 .75rem var(--body);letter-spacing:.1em;text-transform:uppercase;color:var(--accent);margin:0 0 14px}
.crm-flow{list-style:none;margin:0 0 0 9px;padding:0;border-left:2px solid #F0DCE0}
.crm-flow li{position:relative;padding:0 0 18px 24px}
.crm-flow li:last-child{padding-bottom:0}
.crm-flow li:before{content:"";position:absolute;left:-9px;top:3px;width:12px;height:12px;border-radius:50%;background:#fff;border:3px solid var(--accent)}
.crm-flow b{display:block;font-family:var(--head);font-size:.98rem;color:var(--ink)}
.crm-flow span{display:block;font-size:.88rem;color:#7a6a6d;margin-top:2px}
.crm-dark{background:var(--navy);color:#fff}
.crm-dark .eyebrow{color:#FF9FB0}
.crm-dark h2,.crm-dark h3{color:#fff}
.crm-dark .lead{color:#E9CDD3}
.crm-ben{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.crm-ben>div{background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.12);border-radius:18px;padding:26px}
.crm-ben .crm-ic{background:rgba(200,16,46,.25);color:#FFB3C0;margin-bottom:16px}
.crm-ben h3{font-size:1.08rem;margin:0 0 6px}
.crm-ben p{color:#D9C3C7;font-size:.94rem;line-height:1.55;margin:0}
.crm-dark-cta{margin-top:40px;display:flex;align-items:center;justify-content:space-between;gap:20px;flex-wrap:wrap;padding:26px 30px;border-radius:18px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12)}
.crm-dark-cta b{font-family:var(--head);font-size:1.3rem;color:#fff}
.crm-dark-cta span{display:block;color:#D9C3C7;margin-top:4px}
.crm-dark-cta div:last-child{display:flex;gap:12px;flex-wrap:wrap}
.crm-offer{display:grid;grid-template-columns:1fr 1.7fr;gap:24px;align-items:stretch}
.crm-core{background:linear-gradient(140deg,var(--accent),var(--accent-dk));color:#fff;border-radius:22px;padding:34px;display:flex;flex-direction:column;box-shadow:0 30px 60px -36px rgba(142,11,33,.8)}
.crm-tag{align-self:flex-start;background:rgba(255,255,255,.18);border-radius:99px;padding:6px 14px;font:600 .8rem var(--body);letter-spacing:.04em;margin-bottom:16px}
.crm-core h3{color:#fff;font-size:1.5rem;margin:0 0 10px}
.crm-core p{color:#FBE3E7;margin:0 0 16px;line-height:1.6}
.crm-core ul{list-style:none;margin:0 0 24px;padding:0;display:grid;gap:10px}
.crm-core li{position:relative;padding-left:28px;color:#fff;line-height:1.45}
.crm-core li:before{content:"";position:absolute;left:0;top:2px;width:18px;height:18px;border-radius:50%;background:rgba(255,255,255,.22) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='white' stroke-width='3' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M6 12.5l4 4L18 8'/%3E%3C/svg%3E") center/12px no-repeat}
.crm-core .crm-core-btns{margin-top:auto;display:flex;flex-wrap:wrap;gap:12px}
.crm-addons{display:grid;grid-template-columns:repeat(2,1fr);gap:16px}
.crm-addon{background:#fff;border:1px solid var(--line);border-radius:18px;padding:24px;display:flex;flex-direction:column;gap:10px;transition:border-color .2s,transform .2s}
.crm-addon:hover{border-color:var(--accent);transform:translateY(-2px)}
.crm-addons .crm-addon:last-child:nth-child(odd){grid-column:1/-1}
.crm-addon h3{font-size:1.08rem;margin:0}
.crm-addon p{font-size:.93rem;line-height:1.55;color:#5c5254;margin:0}
.crm-addon .crm-more{margin-top:auto;padding-top:6px;font-weight:600;color:var(--accent);text-decoration:none}
.crm-addon .crm-more:hover{text-decoration:underline}
@media (max-width:1024px){
 .crm-groups{grid-template-columns:1fr 1fr}
 .crm-steps{grid-template-columns:repeat(3,1fr);row-gap:32px}
 .crm-steps:before{display:none}
 .crm-ben{grid-template-columns:1fr 1fr}
 .crm-offer{grid-template-columns:1fr}
}
@media (max-width:820px){
 .crm-stats .container{grid-template-columns:1fr 1fr;row-gap:24px}
 .crm-groups{grid-template-columns:1fr}
 .crm-tabs{grid-template-columns:1fr;gap:18px}
 .crm-tablist{flex-direction:row;overflow-x:auto;gap:8px;padding-bottom:6px;scroll-snap-type:x mandatory;-webkit-overflow-scrolling:touch;margin-inline:calc(var(--pad)*-1);padding-inline:var(--pad)}
 .crm-tab{flex:none;width:auto;scroll-snap-align:start;padding:10px 14px;font-size:.92rem}
 .crm-tab .crm-ic{display:none}
 .crm-panel{grid-template-columns:1fr;padding:24px;gap:24px}
}
@media (max-width:640px){
 .crm-steps{grid-template-columns:1fr;row-gap:0;padding-left:4px}
 .crm-step{display:grid;grid-template-columns:58px 1fr;gap:0 16px;text-align:left;padding-bottom:22px}
 .crm-step:not(:last-child):after{content:"";position:absolute;left:28px;top:58px;bottom:0;width:2px;background:repeating-linear-gradient(180deg,var(--accent) 0 8px,transparent 8px 15px);opacity:.55}
 .crm-dot{margin:0;grid-row:span 3}
 .crm-ben{grid-template-columns:1fr}
 .crm-addons{grid-template-columns:1fr}
 .crm-core,.crm-group{padding:24px}
 .crm-dark-cta{padding:22px}
 .crm-cta-row .btn,.crm-core-btns .btn,.crm-dark-cta .btn{width:100%;justify-content:center}
}
</style>"""

JS = """<script>(function(){var t=document.querySelectorAll('.crm-tab');if(!t.length)return;t.forEach(function(b,i){b.addEventListener('click',function(){t.forEach(function(x){x.setAttribute('aria-selected','false');x.tabIndex=-1;document.getElementById(x.getAttribute('aria-controls')).classList.remove('on')});b.setAttribute('aria-selected','true');b.tabIndex=0;document.getElementById(b.getAttribute('aria-controls')).classList.add('on')});b.addEventListener('keydown',function(e){var k=e.key==='ArrowRight'||e.key==='ArrowDown'?1:e.key==='ArrowLeft'||e.key==='ArrowUp'?-1:0;if(!k)return;e.preventDefault();var n=t[(i+k+t.length)%t.length];n.focus();n.click()})})})();</script>"""

BOOK = '<a class="btn btn-primary btn-pill" href="book-a-call">Book a discovery call</a>'
CALL = f'<a class="btn btn-ghost btn-pill" href="{PHONE_HREF}">Call or text: {PHONE}</a>'

def ic(name, size=22):
    return f'<span class="crm-ic">{svg(I[name], size)}</span>'

def pills(items):
    return '<div class="crm-pills">' + ''.join(f'<span>{x}</span>' for x in items) + '</div>'

GROUPS = [
    ('Win the job', 'Capture and follow up every enquiry', [
        ('form', 'Ready-made enquiry forms', 'The right form for each kind of client, so you get the details you need to quote.',
         ['New client and quote request', 'Commercial and property manager', 'Post-construction', 'Vacation rental host', 'Client referral']),
        ('pipe', 'Sales pipelines', 'Every quote has a clear next step, so nothing sits forgotten.',
         ['New client', 'Commercial client', 'Contractor referral']),
        ('chat', 'Website chat and one inbox', 'Chats, texts and emails saved against each contact, so your team sees the full history.', None),
    ]),
    ('Deliver a great first clean', 'Set expectations and earn the review', [
        ('crm', 'A CRM built for cleaning', 'Every client, property and clean in one record, with properties and cleaning jobs tracked separately.', None),
        ('mail', 'Welcome and pre-clean reminders', 'A new client welcome series and a reminder telling people what to expect before the first visit.', None),
        ('star', 'Review and feedback requests', 'After the clean, a "how did we do?" message with a review link and a polite reminder if there is no reply.', None),
    ]),
    ('Keep them coming back', 'Turn one-off cleans into steady work', [
        ('redo', 'Recurring client invitations', 'An invitation to book a regular schedule after the first visit, plus check-ins when a client goes quiet.', None),
        ('gift', 'Referral program', 'A referral ask after the third clean, a share-the-clean invitation and a contractor partner nurture track.', None),
        ('cal', 'Seasonal and win-back campaigns', 'Ready-to-send campaigns for the times of year cleaning companies get busy, and win-back for past clients.',
         ['Spring cleaning', 'Holiday prep', 'Move season', 'January welcome back', 'Earth Day', 'Win-back 180+ days']),
    ]),
]

FLOWS = {
    'home': [('Quote request form', 'New client added to the pipeline'), ('Welcome series', 'What to expect from your first clean'),
             ('Pre-clean reminder', 'Sent before the visit'), ('First clean follow-up', '"How did we do?" with a review link'),
             ('Recurring cleaning invitation', 'Keep the home this clean on a schedule'), ('Referral ask', 'Sent after the third clean')],
    'bldg': [('Commercial intake form', 'Lead added to the commercial pipeline'), ('Commercial welcome email', 'How your cleaning program works'),
             ('Proposal follow-up', 'Sent if there is no reply'), ('Satisfaction check', 'Quick feedback survey once the contract starts')],
    'key': [('Vacation rental host intake', 'Property and turnover details collected'), ('Host welcome email', 'How your turnover service works'),
            ('Seasonal host campaign', 'Sent before the busy season'), ('Peak travel season reminder', 'Hosts lock in their turnover dates')],
    'tool': [('Post-construction request', 'Builder or homeowner enquiry captured'), ('Contractor referral pipeline', 'Track every builder relationship'),
             ('Post-construction follow-up', '"Keep it clean" offer to the homeowner'), ('Contractor thank-you', 'Plus partnership updates that invite the next referral')],
    'pin': [('Location tag on every client', 'Each client linked to the team that serves them'), ('Location-tagged win-back', 'Sent from the right local team'),
            ('Seasonal campaigns by location', 'Local offers instead of one head office message'), ('Win-back by location email', 'Past clients hear from their own branch')],
}

STATS = [('3', 'Sales pipelines'), ('5', 'Enquiry forms'), ('18', 'Ready-made campaigns'), ('28+', 'Email templates')]

parts = []
parts.append(
    f'<main id="main"><section class="page-hero ph-photo">{hero_bg}<div class="container"><div class="crumbs"><a href="/">Home</a> / '
    f'<a href="services">Services</a> / CRM and automation</div><h1>Turn every first clean into a regular client.</h1>'
    f'<p class="lead">A ready-made client growth system for cleaning companies: a CRM built for cleaning, automatic quote follow-up, '
    f'review requests, recurring client invitations, referrals and win-back campaigns. We set it up with your services, areas and branding, '
    f'so it works for homes, offices, vacation rentals and post-construction jobs.</p>'
    f'<p style="margin-top:28px"><a class="btn btn-invert btn-pill" href="book-a-call">Book a discovery call</a>'
    f'<a class="btn btn-outline-light btn-pill" href="{PHONE_HREF}">Call or text: {PHONE}</a></p></div></section>')

parts.append('<section class="crm-stats" aria-label="What comes in the client growth system"><div class="container">'
             + ''.join(f'<div class="crm-stat"><b>{n}</b><span>{t}</span></div>' for n, t in STATS) + '</div></section>')

groups_html = ''
for gi, (gt, gs, items) in enumerate(GROUPS, 1):
    inner = ''.join(f'<div class="crm-item">{ic(i)}<div><h3>{t}</h3><p>{p}</p>{pills(pl) if pl else ""}</div></div>' for i, t, p, pl in items)
    groups_html += f'<article class="crm-group rv d{gi-1}"><div class="crm-group-h"><span class="crm-num">{gi}</span><b>{gt}<small>{gs}</small></b></div>{inner}</article>'
parts.append('<section><div class="container"><div class="sec-head center"><span class="eyebrow rv">What is included</span>\n'
             '<h2 class="rv">Everything a cleaning company needs to keep clients coming back</h2>\n'
             '<p class="lead rv">One system that covers the whole client relationship, from the first enquiry to the tenth clean.</p></div>'
             f'<div class="crm-groups">{groups_html}</div><div class="crm-cta-row">{BOOK}<a class="btn btn-ghost btn-pill" href="#services-offered">See what we offer</a></div></div></section>')

parts.append('<section class="alt"><div class="container split"><div>\n'
             '<h2 class="rv">The problem: most cleaning companies lose clients after the first clean</h2>\n'
             '<p class="lead rv" style="margin:16px 0">Winning a new client costs time and money. Keeping them is where a cleaning company becomes profitable, '
             'but follow-up is the first thing that slips when crews are busy.</p>\n'
             '<ul class="checks rv">' + ''.join(f'\n<li>{x}</li>' for x in PROBLEMS) + '</ul>'
             f'<a class="btn btn-primary rv btn-pill" style="margin-top:16px" href="book-a-call">Fix this for my business</a>'
             f'<a class="btn btn-ghost btn-pill" style="margin-top:16px" href="{PHONE_HREF}">Call or text: {PHONE}</a>'
             '</div><div class="svc-art rv d1" style="background-image:url(assets/svc/crm-and-automation-for-cleaning-companies-calgary-service.webp)" '
             'role="img" aria-label="Example client journey for a cleaning company: enquiry, quote, first clean and regular bi-weekly client, with welcome email, '
             'review request, recurring invitation and referral ask" title="CRM and automation for cleaning companies">'
             f'<span class="sv-ic">{svg(I["redo"], 28)}</span></div></div></section>')

steps = ''.join(f'<li class="crm-step rv"><span class="crm-dot">{svg(I[i], 24)}</span><small>Step {n}</small><h3>{t}</h3><p>{p}</p></li>'
                for n, (i, t, p) in enumerate(JOURNEY, 1))
parts.append('<section><div class="container"><div class="sec-head center"><span class="eyebrow rv">How it works</span>\n'
             '<h2 class="rv">How a client moves through the system</h2>\n'
             '<p class="lead rv">Each step happens automatically, so your team only steps in when a client needs a person.</p></div>'
             f'<ol class="crm-steps">{steps}</ol><div class="crm-cta-row">{BOOK}{CALL}</div></div></section>')

tabs = ''; panels = ''
for k, (i, t, lead, ex) in enumerate(USES):
    pid = f'crm-uc-{i}'
    sel = 'true' if k == 0 else 'false'
    tabs += (f'<button class="crm-tab" role="tab" id="{pid}-tab" aria-controls="{pid}" aria-selected="{sel}" tabindex="{0 if k == 0 else -1}">'
             f'{ic(i, 20)}<span>{t}</span></button>')
    flow = ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in FLOWS[i])
    panels += (f'<div class="crm-panel{" on" if k == 0 else ""}" role="tabpanel" id="{pid}" aria-labelledby="{pid}-tab">'
               f'<div><h3>{t}</h3><p class="crm-lead">{lead}</p><p><b>Example:</b> {ex}</p>'
               f'<a class="btn btn-primary btn-pill" href="book-a-call">Set this up for my business</a></div>'
               f'<div><p class="crm-flow-h">What runs automatically</p><ol class="crm-flow">{flow}</ol></div></div>')
parts.append('<section class="alt"><div class="container"><div class="sec-head center"><span class="eyebrow rv">Use cases</span>\n'
             '<h2 class="rv">Built for every kind of cleaning company</h2>\n'
             '<p class="lead rv">Pick your type of cleaning to see how the system works for you, with a real-world example.</p></div>'
             f'<div class="crm-tabs"><div class="crm-tablist" role="tablist" aria-label="Types of cleaning company">{tabs}</div><div>{panels}</div></div></div></section>')

ben = ''.join(f'<div class="rv">{ic("check")}<h3>{t}</h3><p>{p}</p></div>' for t, p in BENEFITS)
parts.append('<section class="crm-dark"><div class="container"><div class="sec-head center"><span class="eyebrow rv">Benefits</span>\n'
             '<h2 class="rv">What changes for your cleaning company</h2></div>'
             f'<div class="crm-ben">{ben}</div>'
             '<div class="crm-dark-cta rv"><div><b>Ready to turn first cleans into regulars?</b><span>Book a free call and we will map the system to your services and clients.</span></div>'
             f'<div><a class="btn btn-invert btn-pill" href="book-a-call">Book a discovery call</a><a class="btn btn-outline-light btn-pill" href="{PHONE_HREF}">Call or text us</a></div></div></div></section>')

core_items = ['CRM set up with properties and cleaning jobs', 'Pipelines for home, commercial and contractor referral leads',
              'All five enquiry forms on your website', 'Email and text templates written in your tone',
              'Review, referral, seasonal and win-back campaigns', 'Training for you and your team']
core = ('<article class="crm-core rv"><span class="crm-tag">Start here</span><h3>Client growth system setup</h3>'
        '<p>We set up the whole system for your cleaning company, customised with your services, areas, branding and tone. One-time setup.</p>'
        '<ul>' + ''.join(f'<li>{x}</li>' for x in core_items) + '</ul>'
        f'<div class="crm-core-btns"><a class="btn btn-invert btn-pill" href="book-a-call">Book a discovery call</a>'
        f'<a class="btn btn-outline-light btn-pill" href="{PHONE_HREF}">Call or text us</a></div></article>')
addon_links = {'AI receptionist and website chat': ('ai-receptionist-for-cleaning-companies', 'See the AI receptionist'),
               'Booking system': ('booking-system-for-cleaning-companies', 'See the booking system')}
addons = ''
for i, t, p in OFFER[1:]:
    p = re.sub(r' <a class="link".*?</a>\.', '', p)
    href, label = addon_links.get(t, ('book-a-call', 'Ask about this'))
    addons += f'<article class="crm-addon rv">{ic(i)}<h3>{t}</h3><p>{p}</p><a class="crm-more" href="{href}">{label} &rarr;</a></article>'
parts.append('<section class="alt" id="services-offered"><div class="container"><div class="sec-head center"><span class="eyebrow rv">Services and products</span>\n'
             '<h2 class="rv">What we can set up and run for you</h2>\n'
             '<p class="lead rv">Start with the client growth system, then add the pieces that fit your business. We recommend a setup on a free call.</p></div>'
             f'<div class="crm-offer">{core}<div class="crm-addons">{addons}</div></div>'
             f'<div class="crm-cta-row">{BOOK}<a class="btn btn-ghost btn-pill" href="pricing">See pricing</a></div></div></section>')

parts.append('<section class="cta-mid" data-cta="mid"><div class="container"><div class="cta-mid-in"><div><b>Want to see how this would work for your clients?</b>'
             '<span>Book a free call and we will walk you through it using your own services.</span></div><div class="cta-mid-btns">'
             f'<a class="btn btn-primary btn-pill" href="book-a-call">Book a call</a><a class="btn btn-ghost" href="{PHONE_HREF}">Call or text</a></div></div></div></section>')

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
             '\n<article class="card rv">\n<h3>Helpful guides</h3>\n<ul class="sg-links">' + guide_links + '</ul></article></div>'
             f'<div class="crm-cta-row">{BOOK}{CALL}</div></div></section>')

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
out = out.replace('</head>', CSS + '</head>', 1)
out = out.replace('</body>', JS + '</body>', 1)
out = out.replace('<a href="ai-receptionist-for-cleaning-companies" aria-current="page">AI receptionist<small>Answer every call, text and chat</small></a><a href="crm-and-automation-for-cleaning-companies">CRM and automation<small>', '<a href="ai-receptionist-for-cleaning-companies">AI receptionist<small>Answer every call, text and chat</small></a><a href="crm-and-automation-for-cleaning-companies" aria-current="page">CRM and automation<small>', 1)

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
