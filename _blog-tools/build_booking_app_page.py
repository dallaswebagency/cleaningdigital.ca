"""Builds booking-software-for-cleaning-companies.html (the Cleaning Digital booking app page)
from the CRM page shell. Content mirrors https://cleanbook-cyan.vercel.app/.
Run from the repo root: python3 _blog-tools/build_booking_app_page.py
"""
import json, re, html

SLUG = 'booking-software-for-cleaning-companies'
SITE = 'https://cleaningdigital.ca/'
APP = 'https://cleaningdigitalbooking.vercel.app'
SIGNUP = APP + '/admin/signup'
LOGIN = APP + '/admin/login'
EMAIL = 'nick@cleaningdigital.ca'
TITLE = 'Cleaning Business Scheduling Software and Booking App'
DESC = ('Scheduling software and booking app for cleaning businesses. Schedule cleaners and recurring visits, take online bookings and get paid. 14-day free trial.')

def svg(p, s=24, w=2):
    return (f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{w}" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>')

I = {
    'home': '<path d="M3 11l9-7 9 7v9a1 1 0 01-1 1h-5v-6H9v6H4a1 1 0 01-1-1z"/>',
    'sofa': '<path d="M4 11V8a3 3 0 013-3h10a3 3 0 013 3v3"/><path d="M2 13a2 2 0 014 0v2h12v-2a2 2 0 014 0v5H2z"/><path d="M5 18v2M19 18v2"/>',
    'win': '<rect x="4" y="3" width="16" height="18" rx="1"/><path d="M12 3v18M4 12h16"/>',
    'bldg': '<rect x="4" y="3" width="16" height="18" rx="1"/><path d="M9 7h2M13 7h2M9 11h2M13 11h2M9 15h2M13 15h2"/>',
    'key': '<circle cx="8" cy="15" r="4"/><path d="M10.8 12.2L20 3M16 7l3 3M14 9l2 2"/>',
    'moon': '<path d="M21 12.8A9 9 0 1111.2 3a7 7 0 009.8 9.8z"/>',
    'phone': '<rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11 18h2"/>',
    'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    'card': '<rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20M6 15h4"/>',
    'star': '<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>',
    'redo': '<path d="M3 12a9 9 0 0115.5-6.2L21 8M21 3v5h-5M21 12a9 9 0 01-15.5 6.2L3 16M3 21v-5h5"/>',
    'layout': '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M9 9v11"/>',
    'cal': '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
    'cash': '<rect x="2" y="6" width="20" height="12" rx="2"/><circle cx="12" cy="12" r="3"/><path d="M6 12h.01M18 12h.01"/>',
    'grow': '<path d="M3 17l6-6 4 4 8-8"/><path d="M14 7h7v7"/>',
    'brand': '<path d="M12 2l3 7h7l-5.5 4.5L18.5 21 12 16.5 5.5 21l2-7.5L2 9h7z"/>',
    'globe': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 010 18M12 3a14 14 0 000 18"/>',
    'grid': '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/>',
    'help': '<circle cx="12" cy="12" r="9"/><path d="M9.5 9a2.5 2.5 0 115 .5c0 1.5-2.5 2-2.5 3.5M12 17h.01"/>',
    'check': '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>',
}

TYPES = [('home', 'House cleaning'), ('sofa', 'Carpet and upholstery'), ('win', 'Window cleaning'),
         ('bldg', 'Commercial and janitorial'), ('key', 'Move-out and rental turnover')]

STEPS = [
    ('9:42 PM', 'moon', 'A new booking comes in', 'A customer picks a clean on your website, sees the exact price, chooses a time and saves a card. You were asleep.'),
    ('7:30 AM', 'phone', 'Your cleaner sees the job', 'The job, address, home notes and checklist are on their phone. No group chat, no printed schedule.'),
    ('8:05 AM', 'clock', 'They clock in on site', 'Hours are tracked from the app, even with no signal, so pay and lateness are never a guess.'),
    ('11:20 AM', 'card', 'Job done, card charged', 'Mark it complete and the saved card is charged. The customer gets a clean receipt in your colours.'),
    ('2:00 PM', 'star', 'A review lands on Google', 'Happy customers are sent to your Google page. Unhappy ones come to you first, so you can fix it.'),
    ('Next month', 'redo', 'Quiet customers come back', 'Anyone who stops booking gets a friendly win-back offer, without you remembering to send it.'),
]

APPS = [
    ('office', 'Office dashboard', 'Bookings, calendar, customers, money and messages. Works on a laptop and as a phone app.',
     'assets/booking-app/office-dashboard.webp', 'Booking app for cleaning business: office dashboard with jobs, money and a calendar'),
    ('cleaner', 'Cleaner app', 'Jobs, directions, checklists, clock-in and earnings. Works offline.',
     'assets/booking-app/cleaner-app.webp', 'Cleaning business booking app for cleaners, showing upcoming jobs on a phone'),
    ('customer', 'Customer booking and portal', 'Instant prices, online booking, skip or reschedule, and ratings.',
     'assets/booking-app/booking-form.webp', 'Cleaning booking app for customers with instant prices for each type of clean'),
]

FEATURES = [
    ('cal', 'Get booked', ['Booking form for any website, with instant prices', 'Price by rooms, size, extras and frequency',
                           'Waitlist when your days are full', 'Leads saved when someone leaves the form', 'Weekly, biweekly and monthly plans']),
    ('layout', 'Run the day', ['Calendar by cleaner, day, week or month', 'Unassigned jobs flagged until someone takes them',
                               'Cleaner phone app with checklists and clock-in', 'Two-way text inbox with every customer',
                               'Google Calendar sync and multiple locations']),
    ('cash', 'Get paid', ['Cards saved at booking and charged when done', 'Invoices for commercial and pay-later clients',
                          'Cancellation and late fees from your policy', 'Payments go straight to your own Stripe', 'Reports on sales, jobs and cleaners']),
    ('grow', 'Grow', ['Review booster for Google reviews', 'Referral rewards, gift cards and discount codes',
                      'Memberships with member pricing', 'Win-back offers for quiet customers', 'Emails and texts in your own brand']),
]

PLANS = [
    ('Starter', 'Everything you need to take bookings and run your team.', ('$49', '$24.50', ('$260', '$21.67', '$34')),
     ['Unlimited cleaners and bookings', 'Booking form, calendar and cleaner app', 'Card payments and invoices', 'Reviews, referrals and gift cards'], False),
    ('Pro', 'Texting and your own branding, for growing companies.', ('$99', '$49.50', ('$500', '$41.67', '$94')),
     ['Everything in Starter', 'Text messages and two-way inbox', 'Remove "Booking by Cleaning Digital"'], True),
]
INCLUDED = ['Unlimited cleaners and bookings', 'Unlimited locations', 'Booking form for your website', 'Calendar and dispatch',
            'Cleaner phone app', 'Customer portal', 'Card payments and invoices', 'Recurring plans', 'Checklists for every job',
            'Emails in your brand', 'Reviews and referrals', 'Gift cards and discount codes', 'Google Calendar sync', 'Full data export']

AGENCY = [('brand', 'Your brand everywhere', 'Login pages, dashboards, emails and the booking form.'),
          ('globe', 'Your own domain', 'Clients sign up and log in at book.youragency.com.'),
          ('grid', 'One console', 'See every client, their plan, usage and support tickets.'),
          ('help', 'Help them faster', 'Open any client dashboard to fix things for them.')]

FAQ = [
    ('What is scheduling software for a cleaning business?', 'It is one calendar for every job, cleaner and customer. New bookings land in it, you assign a cleaner, repeat visits are planned for you, and each cleaner sees their own jobs on their phone. Cleaning Digital does this and takes the online booking and the payment too.'),
    ('Can I schedule recurring cleans?', 'Yes. Set a customer up on a weekly, biweekly or monthly plan and the visits go on the calendar. Customers can skip or reschedule a visit without calling you.'),
    ('Is there a scheduling app my cleaners can use?', 'Yes. Cleaners get their own phone app with their jobs, addresses, home notes, checklists and clock-in. It works offline and sends a notification for new jobs.'),
    ('Does the cleaning schedule sync with Google Calendar?', 'Yes. Google Calendar sync is included in every plan, so jobs show up in the calendar you already check.'),
    ('What is the best booking app for a cleaning business?', 'The best booking app for a cleaning business is one built for how cleaning works: prices by rooms, size and extras, weekly or biweekly visits, a phone app for cleaners and cards charged when the job is done. Cleaning Digital is made only for cleaning companies and does all of this, with a 14-day free trial.'),
    ('Does the booking app work on iPhone and Android?', 'Yes. The customer booking page, the cleaner app and the office dashboard all work on iPhone, Android and computers. They open in the phone browser and can be added to the home screen, so nobody has to download anything from an app store.'),
    ('How much does a booking app for a cleaning business cost?', 'Cleaning Digital plans are $24.50 USD a month for Starter and $49.50 a month for Pro, both 50% off. Paying for a year costs $260 for Starter or $500 for Pro. There is no setup fee and no cut of your customer payments.'),
    ('What types of cleaning business can use it?', 'House cleaning and maid services, carpet and upholstery cleaning, window cleaning, commercial and janitorial cleaning, and move-out and rental turnover cleaning all have a ready-made setup you can edit.'),
    ('Do I need a card to start the free trial?', 'No. You get 14 days with every Pro feature, no card needed. Pick a plan whenever you are ready.'),
    ('What happens when the 14 days are up?', "Choose a plan and nothing changes. If you don't, you get 7 extra days, then the account pauses. Your data stays safe and comes back as soon as you pick a plan."),
    ('Can I put the booking form on my own website?', 'Yes. Copy one line of code into WordPress, Wix, Squarespace, Webflow or any other site, or share your booking link on Facebook and Google.'),
    ('Does Cleaning Digital take a cut of my payments?', 'No. Customer payments go straight to your own Stripe account. Cleaning Digital only charges the monthly plan.'),
    ('Is there a limit on cleaners or bookings?', 'No. Every plan has unlimited cleaners, bookings and locations. Plans only differ in features like texting and your own branding.'),
    ('Do my cleaners need to download an app?', 'No app store needed. Cleaners open a link on their phone and add it to the home screen. It works offline and sends a notification for new jobs.'),
    ('Can I bring my customers over?', 'Yes. Import them from a spreadsheet, or ask us and we will help you move.'),
    ('Can I leave whenever I want?', 'Yes. There is no contract, and you can download a full backup of your customers and bookings any time.'),
]

CSS = """<style id="bk-page">
.bk-hero{position:relative;overflow:hidden;background:linear-gradient(180deg,#FCF3EE 0%,#FAF0F1 55%,#fff 100%);padding:56px 0 40px}
.bk-hero:before{content:"";position:absolute;inset:0;background-image:radial-gradient(rgba(200,16,46,.13) 1px,transparent 1px);background-size:22px 22px;mask-image:linear-gradient(180deg,#000,transparent 75%);-webkit-mask-image:linear-gradient(180deg,#000,transparent 75%);pointer-events:none}
.bk-hero .container{position:relative;display:grid;grid-template-columns:1fr 1.08fr;gap:48px;align-items:center}
.bk-hero .crumbs{color:#7a6a6d;margin-bottom:18px}.bk-hero .crumbs a{color:#7a6a6d}
.bk-pill{display:inline-flex;align-items:center;gap:8px;background:#fff;border:1px solid #F0DCE0;color:var(--accent-dk);font:600 .85rem var(--body);padding:7px 14px;border-radius:99px;box-shadow:0 6px 18px -12px rgba(142,11,33,.5)}
.bk-pill i{width:8px;height:8px;border-radius:50%;background:var(--accent);box-shadow:0 0 0 4px rgba(200,16,46,.15)}
.bk-hero h1{font-size:clamp(2.3rem,4.6vw,3.7rem);line-height:1.04;letter-spacing:-.025em;margin:18px 0 16px;color:var(--ink)}
.bk-hero h1 span{color:var(--accent)}
.bk-hero .lead{font-size:1.15rem;color:#4d4245;max-width:34em}
.bk-btns{display:flex;flex-wrap:wrap;gap:12px;margin-top:26px}
.bk-note{margin-top:14px;font-size:.92rem;color:#7a6a6d;display:flex;flex-wrap:wrap;gap:6px 16px}
.bk-note span{display:inline-flex;align-items:center;gap:6px}.bk-note svg{color:var(--green)}
.bk-stage{position:relative;padding:10px 0 40px 40px}
.bk-browser{background:#fff;border-radius:16px;box-shadow:0 40px 80px -40px rgba(31,20,22,.55),0 0 0 1px rgba(31,20,22,.08);overflow:hidden}
.bk-bar{display:flex;align-items:center;gap:6px;padding:10px 14px;background:#F6F1F2;border-bottom:1px solid #EADFE1;font:600 .78rem var(--body);color:#7a6a6d}
.bk-bar i{width:9px;height:9px;border-radius:50%;background:#E3D3D6}.bk-bar i:first-child{background:#F26B6B}.bk-bar i:nth-child(2){background:#F5C451}.bk-bar i:nth-child(3){background:#58C47A}
.bk-bar b{margin-left:10px;font-weight:600}
.bk-browser img{display:block;width:100%;height:auto}
.bk-phone{position:absolute;left:0;bottom:0;width:31%;background:#111;border-radius:30px;padding:7px;box-shadow:0 30px 60px -24px rgba(31,20,22,.7)}
.bk-phone img{display:block;width:100%;height:auto;border-radius:23px}
.bk-float{position:absolute;display:flex;align-items:center;gap:10px;background:#fff;border-radius:14px;padding:10px 14px;box-shadow:0 18px 40px -18px rgba(31,20,22,.45);font:600 .85rem var(--body);color:var(--ink);white-space:nowrap}
.bk-float small{display:block;font:500 .75rem var(--body);color:#7a6a6d}
.bk-float .bk-fi{width:34px;height:34px;border-radius:10px;display:grid;place-items:center;background:var(--tint);color:var(--accent)}
.bk-f1{right:-8px;top:-6px}.bk-f2{right:24px;bottom:0}.bk-f2 .bk-fi{background:#E7F5EC;color:var(--green)}
.bk-types{position:relative;margin-top:38px;display:flex;flex-wrap:wrap;align-items:center;gap:10px 12px}
.bk-types>b{font:700 .78rem var(--body);letter-spacing:.1em;text-transform:uppercase;color:#7a6a6d;margin-right:6px}
.bk-type{display:inline-flex;align-items:center;gap:8px;background:#fff;border:1px solid var(--line);border-radius:12px;padding:9px 14px;font:600 .92rem var(--body);color:var(--ink)}
.bk-type svg{color:var(--accent)}
.bk-subnav{border-bottom:1px solid var(--line);background:#fff}
.bk-subnav .container{display:flex;gap:6px;overflow-x:auto;padding-top:10px;padding-bottom:10px;-webkit-overflow-scrolling:touch}
.bk-subnav a{flex:none;font:600 .92rem var(--body);color:#4d4245;text-decoration:none;padding:8px 14px;border-radius:99px}
.bk-subnav a:hover{background:var(--tint);color:var(--accent)}
.bk-day{display:grid;grid-template-columns:.85fr 1.15fr;gap:56px;align-items:start}
.bk-day-h{position:sticky;top:110px}
.bk-day-h .lead{margin-top:14px}
.bk-day-h .btn{margin-top:22px}
.bk-tl{list-style:none;margin:0;padding:0;position:relative}
.bk-tl:before{content:"";position:absolute;left:23px;top:8px;bottom:8px;width:2px;background:linear-gradient(180deg,var(--accent),#F0DCE0)}
.bk-tl li{position:relative;display:grid;grid-template-columns:48px 1fr;gap:18px;padding-bottom:18px}
.bk-tl li:last-child{padding-bottom:0}
.bk-tl .bk-dot{position:relative;z-index:1;width:48px;height:48px;border-radius:14px;background:#fff;border:2px solid var(--accent);color:var(--accent);display:grid;place-items:center}
.bk-tl li:nth-child(4) .bk-dot{background:var(--accent);color:#fff}
.bk-tl .bk-card{background:#fff;border:1px solid var(--line);border-radius:16px;padding:18px 22px;transition:border-color .2s,box-shadow .2s}
.bk-tl .bk-card:hover{border-color:#F0B9C3;box-shadow:0 18px 36px -28px rgba(142,11,33,.6)}
.bk-time{display:inline-flex;gap:8px;align-items:center;font:700 .74rem var(--body);letter-spacing:.08em;text-transform:uppercase;color:var(--accent)}
.bk-time em{font-style:normal;color:#9a8b8e;font-weight:600}
.bk-tl h3{font-size:1.1rem;margin:6px 0 4px}
.bk-tl p{margin:0;color:#5c5254;line-height:1.55}
.bk-apps{display:grid;grid-template-columns:1.9fr 1fr 1fr;gap:20px;align-items:stretch}
.bk-app{background:#fff;border:1px solid var(--line);border-radius:20px;overflow:hidden;display:flex;flex-direction:column}
.bk-shot{background:linear-gradient(160deg,#FAF0F1,#F3E4E7);padding:26px 26px 0;display:flex;justify-content:center;align-items:flex-end;flex:1;min-height:300px}
.bk-shot img{display:block;width:100%;height:auto;border-radius:12px 12px 0 0;box-shadow:0 -10px 40px -20px rgba(31,20,22,.4)}
.bk-app-phone .bk-shot img{width:auto;max-width:100%;height:340px;object-fit:cover;object-position:top;border-radius:22px 22px 0 0;border:6px solid #111;border-bottom:0}
.bk-app-body{padding:20px 22px 24px}
.bk-app-body small{font:700 .72rem var(--body);letter-spacing:.1em;text-transform:uppercase;color:var(--accent)}
.bk-app-body h3{font-size:1.15rem;margin:4px 0 6px}
.bk-app-body p{margin:0;color:#5c5254;font-size:.95rem;line-height:1.55}
.bk-dark{background:var(--navy);color:#fff}
.bk-dark .eyebrow{color:#FF9FB0}.bk-dark h2,.bk-dark h3{color:#fff}.bk-dark .lead{color:#E9CDD3}
.bk-feat{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
.bk-feat>div{background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.12);border-radius:18px;padding:24px}
.bk-feat .bk-fh{display:flex;align-items:center;gap:12px;margin-bottom:14px}
.bk-feat .bk-fh span{width:42px;height:42px;border-radius:12px;background:rgba(200,16,46,.28);color:#FFB3C0;display:grid;place-items:center}
.bk-feat h3{font-size:1.15rem;margin:0}
.bk-feat ul{list-style:none;margin:0;padding:0;display:grid;gap:10px}
.bk-feat li{position:relative;padding-left:24px;color:#E3D0D3;font-size:.94rem;line-height:1.45}
.bk-feat li:before{content:"";position:absolute;left:0;top:6px;width:12px;height:7px;border-left:2px solid #FF9FB0;border-bottom:2px solid #FF9FB0;transform:rotate(-45deg)}
.bk-plans{display:grid;grid-template-columns:1fr 1fr;gap:22px;max-width:900px;margin:0 auto}
.bk-plan{position:relative;background:#fff;border:1px solid var(--line);border-radius:22px;padding:32px;display:flex;flex-direction:column}
.bk-plan.pop{background:linear-gradient(150deg,var(--navy),#3a2326);border-color:var(--navy);color:#fff;box-shadow:0 30px 60px -36px rgba(31,20,22,.9)}
.bk-plan .bk-tag{position:absolute;top:-13px;left:32px;background:var(--accent);color:#fff;font:600 .78rem var(--body);padding:5px 12px;border-radius:99px}
.bk-plan h3{font-size:1.4rem;margin:0}
.bk-plan.pop h3{color:#fff}
.bk-plan>p{color:#5c5254;margin:6px 0 18px}.bk-plan.pop>p{color:#E3D0D3}
.bk-amt{font:800 3rem/1 var(--head);color:var(--ink);letter-spacing:-.02em}.bk-plan.pop .bk-amt{color:#fff}
.bk-amt small{font:500 1rem var(--body);color:#7a6a6d;letter-spacing:0}.bk-plan.pop .bk-amt small{color:#D9C3C7}
.bk-was{display:flex;align-items:center;gap:10px;margin-bottom:6px}
.bk-was s{font:600 1rem var(--body);color:#9a8b8e}.bk-plan.pop .bk-was s{color:#C9AEB3}
.bk-off{background:var(--accent);color:#fff;font:700 .78rem var(--body);padding:4px 10px;border-radius:99px}
.bk-plan.pop .bk-off{background:#fff;color:var(--accent)}
.bk-year{margin-top:16px;background:#E7F5EC;border:1px dashed #8CCB9F;border-radius:14px;padding:12px 14px}
.bk-year b{display:block;font-family:var(--head);color:#14532D;font-size:1rem}
.bk-year span{display:block;font-size:.88rem;color:#2f6b45;margin-top:2px}
.bk-plan ul{list-style:none;margin:22px 0 26px;padding:0;display:grid;gap:12px;flex:1}
.bk-plan li{display:flex;gap:10px;align-items:flex-start;line-height:1.45}
.bk-plan li svg{flex:none;color:var(--green);margin-top:2px}.bk-plan.pop li svg{color:#7BE39A}
.bk-plan .btn{width:100%;justify-content:center}
.bk-inc{max-width:900px;margin:30px auto 0;background:#fff;border:1px solid var(--line);border-radius:20px;padding:26px 28px}
.bk-inc b{display:block;font-family:var(--head);font-size:1.05rem;margin-bottom:14px}
.bk-inc ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:10px 18px}
.bk-inc li{display:flex;gap:8px;align-items:center;font-size:.94rem;color:#3d3436}.bk-inc li svg{flex:none;color:var(--accent)}
.bk-fine{text-align:center;color:#7a6a6d;font-size:.92rem;margin-top:16px}
.bk-agency{display:grid;grid-template-columns:1fr 1.1fr;gap:40px;align-items:center;background:linear-gradient(140deg,var(--accent),var(--accent-dk));color:#fff;border-radius:28px;padding:48px;box-shadow:0 40px 80px -48px rgba(142,11,33,.9)}
.bk-agency .eyebrow{color:#FFD6DD}.bk-agency h2{color:#fff;margin:10px 0 12px}.bk-agency p{color:#FBE3E7;line-height:1.6}
.bk-agency .btn{margin-top:20px}
.bk-ag{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.bk-ag>div{background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.2);border-radius:16px;padding:18px}
.bk-ag span{width:38px;height:38px;border-radius:10px;background:#fff;color:var(--accent);display:grid;place-items:center;margin-bottom:10px}
.bk-ag h3{color:#fff;font-size:1.02rem;margin:0 0 4px}.bk-ag p{margin:0;font-size:.9rem;color:#FBE3E7}
.bk-final{background:var(--navy);color:#fff;overflow:hidden}
.bk-final .container{display:grid;grid-template-columns:1.1fr .9fr;gap:40px;align-items:center}
.bk-final h2{color:#fff;font-size:clamp(2rem,4vw,3rem)}.bk-final p{color:#E3D0D3;font-size:1.1rem;margin:14px 0 24px;max-width:32em}
.bk-final-art{position:relative;height:340px}
.bk-final-art .bk-phone{position:absolute;width:40%;bottom:-120px}
.bk-final-art .bk-phone:first-child{left:4%;transform:rotate(-6deg)}
.bk-final-art .bk-phone:last-child{left:auto;right:4%;bottom:-70px;transform:rotate(5deg)}
@media (max-width:1024px){
 .bk-hero .container{grid-template-columns:1fr;gap:28px}
 .bk-stage{max-width:680px;margin:0 auto;width:100%}
 .bk-day{grid-template-columns:1fr;gap:28px}.bk-day-h{position:static}
 .bk-apps{grid-template-columns:1fr 1fr}.bk-app-office{grid-column:1/-1}
 .bk-feat{grid-template-columns:1fr 1fr}
 .bk-agency{grid-template-columns:1fr;padding:36px}
 .bk-final .container{grid-template-columns:1fr}.bk-final-art{display:none}
}
@media (max-width:640px){
 .bk-hero{padding:32px 0 28px}
 .bk-stage{padding:0 0 30px 18px}
 .bk-phone{width:34%;border-radius:22px;padding:5px}.bk-phone img{border-radius:17px}
 .bk-float{font-size:.76rem;padding:8px 10px;gap:8px}.bk-float .bk-fi{width:28px;height:28px}
 .bk-f1{right:-4px;top:-14px}.bk-f2{right:4px;bottom:-6px}
 .bk-types>b{width:100%}.bk-type{font-size:.86rem;padding:8px 12px}
 .bk-btns .btn{width:100%;justify-content:center}
 .bk-tl:before{left:19px}.bk-tl li{grid-template-columns:40px 1fr;gap:14px}.bk-tl .bk-dot{width:40px;height:40px;border-radius:12px}
 .bk-tl .bk-card{padding:16px 18px}
 .bk-apps{grid-template-columns:1fr}.bk-shot{min-height:0;padding:20px 20px 0}.bk-app-phone .bk-shot img{height:300px}
 .bk-feat{grid-template-columns:1fr}
 .bk-plans{grid-template-columns:1fr;gap:28px}.bk-plan{padding:26px}
 .bk-inc{padding:22px}.bk-inc ul{grid-template-columns:1fr}
 .bk-agency{padding:28px 22px;border-radius:22px}.bk-ag{grid-template-columns:1fr}
 .bk-agency .btn,.bk-final .btn{width:100%;justify-content:center}
}
.bk-why{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:start}
.bk-why-h p{color:#4d4245;line-height:1.7;margin:0 0 14px}
.bk-why-h h2{margin:10px 0 18px}
.bk-why-h .btn{margin-top:8px}
.bk-cal{max-width:980px;margin:0 auto 28px}.bk-chk.bk-chk2{grid-template-columns:1fr 1fr}
.bk-chk{list-style:none;margin:0;padding:0;display:grid;gap:12px}
.bk-chk li{display:grid;grid-template-columns:40px 1fr;gap:14px;background:#fff;border:1px solid var(--line);border-radius:16px;padding:18px 20px}
.bk-chk li>span{width:40px;height:40px;border-radius:12px;background:var(--tint);color:var(--accent);display:grid;place-items:center}
.bk-chk h3{font-size:1.04rem;margin:0 0 4px}.bk-chk p{margin:0;color:#5c5254;font-size:.94rem;line-height:1.55}
@media (max-width:1024px){.bk-why{grid-template-columns:1fr;gap:28px}}
@media (max-width:640px){.bk-chk.bk-chk2{grid-template-columns:1fr}.bk-cal img{width:190%;max-width:none}.bk-chk li{grid-template-columns:34px 1fr;gap:12px;padding:16px}.bk-chk li>span{width:34px;height:34px}.bk-why-h .btn{width:100%;justify-content:center}}
</style>"""

ck = svg(I['check'], 16, 3)

def build_main():
    p = []
    types = ''.join(f'<span class="bk-type">{svg(I[i], 18)}{t}</span>' for i, t in TYPES)
    p.append(
        '<main id="main"><section class="bk-hero"><div class="container"><div>'
        '<div class="crumbs"><a href="/">Home</a> / <a href="services">Services</a> / Booking app</div>'
        '<span class="bk-pill"><i></i>Made only for cleaning companies</span>'
        '<h1>Scheduling and booking software for your <span>cleaning business.</span></h1>'
        '<p class="lead">Your cleaning schedule, bookings and payments in one calm place. Customers book and pay online while you sleep. Your team gets every job on their phone. '
        'You stop chasing texts, schedules and invoices.</p>'
        f'<div class="bk-btns"><a class="btn btn-primary btn-pill" href="{SIGNUP}">Start your 14-day free trial</a>'
        '<a class="btn btn-ghost btn-pill" href="#pricing">See pricing</a></div>'
        f'<p class="bk-note"><span>{ck}No card needed</span><span>{ck}Set up in an afternoon</span><span>{ck}Cancel any time</span></p>'
        '</div><div class="bk-stage">'
        '<div class="bk-browser"><div class="bk-bar"><i></i><i></i><i></i><b>Your office dashboard</b></div>'
        '<img src="assets/booking-app/office-dashboard.webp" width="1389" height="868" alt="Cleaning Digital office dashboard with jobs, money and a calendar" fetchpriority="high"></div>'
        '<div class="bk-phone"><img src="assets/booking-app/booking-form.webp" width="585" height="1266" alt="Booking form on a phone with instant prices"></div>'
        f'<div class="bk-float bk-f1"><span class="bk-fi">{svg(I["moon"], 18)}</span><div>New booking<small>9:42 PM, while you sleep</small></div></div>'
        f'<div class="bk-float bk-f2"><span class="bk-fi">{svg(I["card"], 18)}</span><div>Job done, card charged<small>Receipt sent in your colours</small></div></div>'
        f'</div></div><div class="container"><div class="bk-types"><b>Ready-made setup for</b>{types}</div></div></section>')
    p.append('<nav class="bk-subnav" aria-label="On this page"><div class="container">'
             '<a href="#scheduling">Scheduling</a><a href="#booking-app">Booking app</a><a href="#day">How it works</a><a href="#features">Features</a><a href="#pricing">Pricing</a>'
             '<a href="#agencies">For agencies</a><a href="#faq">FAQ</a></div></nav>')

    tl = ''.join(f'<li class="rv"><span class="bk-dot">{svg(I[ic], 22)}</span><div class="bk-card">'
                 f'<span class="bk-time">{t} <em>Step {n}</em></span><h3>{h}</h3><p>{b}</p></div></li>'
                 for n, (t, ic, h, b) in enumerate(STEPS, 1))
    sched = [('cal', 'See every cleaner in one calendar', 'Look at the schedule by cleaner, day, week or month, so gaps and double bookings are easy to spot.'),
             ('flag', 'No job left without a cleaner', 'Unassigned jobs stay flagged until someone takes them, so nothing slips through on a busy week.'),
             ('loop', 'Repeat visits plan themselves', 'Weekly, biweekly and monthly cleans go on the calendar. Customers can skip or reschedule without calling you.'),
             ('phone', 'Cleaners always have the latest schedule', 'Jobs, addresses, home notes and checklists are on their phone, with a notification for each new job.')]
    ic = {'cal': '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>', 'flag': '<path d="M5 21V4h13l-3 4.5L18 13H5"/>',
          'loop': '<path d="M3 12a9 9 0 0115.5-6.2L21 8M21 3v5h-5M21 12a9 9 0 01-15.5 6.2L3 16M3 21v-5h5"/>', 'phone': '<rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11 18h2"/>'}
    rows = ''.join(f'<li class="rv"><span>{svg(ic[k], 18)}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for k, t, d in sched)
    p.append('<section id="scheduling"><div class="container"><div class="sec-head center"><span class="eyebrow rv">Cleaning business scheduling software</span>'
             '<h2 class="rv">Your whole cleaning schedule on one screen</h2>'
             '<p class="lead rv">Stop running the week from a whiteboard, a group chat and your memory. Online bookings land straight in the schedule, you assign a cleaner, and they see the job on their phone.</p></div>'
             '<div class="bk-browser bk-cal rv"><div class="bk-bar"><i></i><i></i><i></i><b>Your cleaning schedule</b></div><img loading="lazy" src="assets/booking-app/cleaning-scheduling-calendar.webp" width="1048" height="294" alt="Cleaning business scheduling software showing a month calendar with jobs coloured by cleaner"></div>'
             f'<ul class="bk-chk bk-chk2">{rows}</ul>'
             '<p class="bk-fine rv">Comparing tools first? Read our guide to the <a class="link" href="best-booking-app-for-cleaning-business">best booking apps for a cleaning business</a>, with prices and limits side by side.</p></div></section>')
    p.append('<section id="day"><div class="container bk-day"><div class="bk-day-h"><span class="eyebrow rv">How it works</span>'
             '<h2 class="rv">One booking, start to finish, without you touching it</h2>'
             '<p class="lead rv">This is a normal day once Cleaning Digital is set up. Every step below happens on its own.</p>'
             f'<a class="btn btn-primary btn-pill rv" href="{SIGNUP}">Start your 14-day free trial</a></div>'
             f'<ol class="bk-tl">{tl}</ol></div></section>')

    apps = ''
    for k, t, d, img, alt in APPS:
        w, h = (1389, 868) if k == 'office' else (585, 1266)
        cls = 'bk-app-office' if k == 'office' else 'bk-app-phone'
        label = 'For the office' if k == 'office' else ('For your cleaners' if k == 'cleaner' else 'For your customers')
        apps += (f'<article class="bk-app {cls} rv"><div class="bk-shot"><img loading="lazy" src="{img}" width="{w}" height="{h}" alt="{alt}"></div>'
                 f'<div class="bk-app-body"><small>{label}</small><h3>{t}</h3><p>{d}</p></div></article>')
    p.append('<section class="alt"><div class="container"><div class="sec-head center"><span class="eyebrow rv">Three apps, one account</span>'
             '<h2 class="rv">The right screen for everyone in your business</h2>'
             '<p class="lead rv">Your office, your cleaners and your customers each get the screen they need. Nothing to install from an app store.</p></div>'
             f'<div class="bk-apps">{apps}</div></div></section>')


    checklist = [
        ('Instant prices', 'Customers see an exact price by rooms, size, extras and how often they want a clean, so they book instead of waiting for a quote.'),
        ('Recurring visits', 'Weekly, biweekly and monthly plans, with skip and reschedule, because most of your income comes from regular clients.'),
        ('An app for your cleaners', 'Jobs, addresses, home notes, checklists and clock-in on their phone, even with no signal.'),
        ('Payments that collect themselves', 'Cards saved at booking and charged when the job is marked done, with the money going to your own Stripe account.'),
        ('Reviews and repeat bookings', 'Happy customers are sent to Google, and quiet customers get a win-back offer without you remembering.'),
        ('No limits that punish growth', 'Unlimited cleaners, bookings and locations, so adding a team never pushes you onto a bigger plan.'),
    ]
    chk = ''.join(f'<li class="rv"><span>{svg(I["check"], 18, 3)}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for t, d in checklist)
    p.append('<section id="booking-app"><div class="container bk-why"><div class="bk-why-h"><span class="eyebrow rv">Booking app for cleaning business</span>'
             '<h2 class="rv">What a booking app for a cleaning business should do</h2>'
             '<p class="rv">A general booking app is built for haircuts and meetings: a time slot and a name. A cleaning business needs more. '
             'The price depends on the home, most clients book on repeat, and the work happens at the customer&rsquo;s address with a team in the field.</p>'
             '<p class="rv">Cleaning Digital is a booking app made only for cleaning businesses. Customers book and pay from your website, Facebook page or Google profile, '
             'your cleaners see the job on their phone, and you see every booking, cleaner and payment in one dashboard.</p>'
             '<p class="rv">It works for house cleaning and maid services, carpet and upholstery, window cleaning, commercial and janitorial, and move-out and rental turnovers. '
             'Pick your type of cleaning and your services, prices and time slots are ready to edit, so you can share your booking link the same day.</p>'
             '<p class="rv">Not sure what to charge? Work it out first with our free <a class="link" href="cleaning-price-calculator">cleaning price calculator</a>.</p>'
             f'<a class="btn btn-primary btn-pill rv" href="{SIGNUP}">Try the booking app free for 14 days</a></div>'
             f'<ul class="bk-chk">{chk}</ul></div></section>')

    feat = ''.join(f'<div class="rv"><div class="bk-fh"><span>{svg(I[i], 22)}</span><h3>{t}</h3></div><ul>'
                   + ''.join(f'<li>{x}</li>' for x in items) + '</ul></div>' for i, t, items in FEATURES)
    p.append('<section id="features" class="bk-dark"><div class="container"><div class="sec-head center"><span class="eyebrow rv">Features</span>'
             '<h2 class="rv">Everything a cleaning company runs on</h2>'
             '<p class="lead rv">Built around how cleaning jobs actually work: rooms, extras, recurring visits and teams in the field.</p></div>'
             f'<div class="bk-feat">{feat}</div></div></section>')

    plans = ''
    for name, d, (was, now, yearly), items, pop in PLANS:
        yr = (f'<div class="bk-year"><b>Or pay for 1 year: {yearly[0]}</b><span>That is about {yearly[1]} a month, saving {yearly[2]} on monthly billing.</span></div>'
              if yearly else '')
        plans += (f'<article class="bk-plan{" pop" if pop else ""} rv">' + ('<span class="bk-tag">Most popular</span>' if pop else '') +
                  f'<h3>{name}</h3><p>{d}</p><div class="bk-was"><s>{was} / month</s><span class="bk-off">50% off</span></div>'
                  f'<div class="bk-amt">{now} <small>/ month</small></div>{yr}<ul>'
                  + ''.join(f'<li>{ck}<span>{html.escape(x, quote=False)}</span></li>' for x in items) +
                  f'</ul><a class="btn {"btn-invert" if pop else "btn-primary"} btn-pill" href="{SIGNUP}">Start free trial</a></article>')
    inc = ''.join(f'<li>{svg(I["check"], 16, 3)}{x}</li>' for x in INCLUDED)
    p.append('<section id="pricing"><div class="container"><div class="sec-head center"><span class="eyebrow rv">Pricing</span>'
             '<h2 class="rv">Simple monthly plans</h2>'
             '<p class="lead rv">Two plans, now 50% off, with no limits on cleaners, bookings or locations. Start with 14 days free.</p></div>'
             f'<div class="bk-plans">{plans}</div><div class="bk-inc rv"><b>Included in every plan</b><ul>{inc}</ul></div>'
             '<p class="bk-fine">Prices in USD. Billed monthly, or once a year on a 1-year plan. No setup fee, no contract on monthly plans, and no cut of your customer payments.</p></div></section>')

    ag = ''.join(f'<div><span>{svg(I[i], 20)}</span><h3>{t}</h3><p>{d}</p></div>' for i, t, d in AGENCY)
    p.append('<section id="agencies" class="alt"><div class="container"><div class="bk-agency rv"><div>'
             '<span class="eyebrow">For marketing and web agencies</span><h2>Offer it to your clients under your own brand</h2>'
             '<p>Run Cleaning Digital on your own domain, with your name, logo and colours. Your cleaning clients never see ours.</p>'
             f'<a class="btn btn-invert btn-pill" href="mailto:{EMAIL}?subject=Cleaning%20Digital%20for%20agencies">Talk to us about white label</a></div>'
             f'<div class="bk-ag">{ag}</div></div></div></section>')

    faq = ''.join(f'\n<details class="rv"><summary><span class="fq-q">{html.escape(q, quote=False)}</span></summary>\n<p>{html.escape(a, quote=False)}</p></details>' for q, a in FAQ)
    p.append('<section id="faq" class="faq-sec"><div class="container faq-grid"><div class="faq-side"><span class="eyebrow rv">FAQ</span>'
             '<h2 class="rv">Questions owners ask</h2>'
             f'<p class="lead rv">Something else on your mind? Email <a href="mailto:{EMAIL}">{EMAIL}</a> and a person will answer.</p>'
             f'<div class="faq-help rv"><b>Ready to try it?</b><p>14 days free with every Pro feature. No card needed.</p>'
             f'<a class="btn btn-primary btn-pill" href="{SIGNUP}">Start your free trial</a></div></div><div class="faq">{faq}</div></div></section>')

    p.append('<section class="bk-final"><div class="container"><div><h2>Take your evenings back</h2>'
             '<p>Pick your type of cleaning and your services, prices and time slots are ready to edit, so you can share your booking link the same day.</p>'
             f'<div class="bk-btns"><a class="btn btn-invert btn-pill" href="{SIGNUP}">Start your free trial</a>'
             f'<a class="btn btn-outline-light btn-pill" href="{LOGIN}">Log in</a></div></div>'
             '<div class="bk-final-art" aria-hidden="true"><div class="bk-phone"><img loading="lazy" src="assets/booking-app/booking-form.webp" width="585" height="1266" alt=""></div>'
             '<div class="bk-phone"><img loading="lazy" src="assets/booking-app/cleaner-app.webp" width="585" height="1266" alt=""></div></div></div></section>')
    return '\n'.join(p)

# ---------------------------------------------------------------- build
shell = open('crm-and-automation-for-cleaning-companies.html', encoding='utf-8').read()
b = shell.find('<main'); e = shell.find('</main>')
out = shell[:b] + build_main() + shell[e:]
out = re.sub(r'<style id="crm-page">.*?</style>', '', out, flags=re.S)
out = re.sub(r'<script>\(function\(\)\{var t=document\.querySelectorAll\(\'\.crm-tab\'\).*?</script>', '', out, flags=re.S)
out = out.replace('</head>', CSS + '</head>', 1)
out = out.replace(' aria-current="page">CRM and Automation</a>', '>CRM and Automation</a>')
out = out.replace('<a href="booking-software-for-cleaning-companies">Booking and scheduling app</a>',
                  '<a href="booking-software-for-cleaning-companies" aria-current="page">Booking and scheduling app</a>', 1)
out = re.sub(r'<title>[^<]*</title>', f'<title>{TITLE}</title>', out, count=1)
for attr in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
    out = re.sub(r'(<meta ' + re.escape(attr) + r' content=")[^"]*(")', lambda m: m.group(1) + html.escape(DESC, quote=True) + m.group(2), out, count=1)
for attr in ('property="og:title"', 'name="twitter:title"'):
    out = re.sub(r'(<meta ' + re.escape(attr) + r' content=")[^"]*(")', lambda m: m.group(1) + TITLE + m.group(2), out, count=1)
out = out.replace(SITE + 'crm-and-automation-for-cleaning-companies"', SITE + SLUG + '"')
out = out.replace('assets/og/crm-and-automation-for-cleaning-companies.jpg', f'assets/og/{SLUG}.jpg')

app = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "Cleaning Digital", "alternateName": "Cleaning Digital scheduling software and booking app for cleaning businesses",
       "applicationCategory": "BusinessApplication", "operatingSystem": "Web, iOS, Android",
       "description": DESC, "url": SITE + SLUG, "publisher": {"@id": SITE + "#organization"},
       "offers": [{"@type": "Offer", "name": n, "price": pr[1].strip('$'), "priceCurrency": "USD",
                   "priceSpecification": {"@type": "UnitPriceSpecification", "price": pr[1].strip('$'), "priceCurrency": "USD", "unitText": "MONTH"}}
                  for n, _, pr, _, _ in PLANS] + [{"@type": "Offer", "name": n + ", 1 year", "price": pr[2][0].strip('$'), "priceCurrency": "USD",
                   "priceSpecification": {"@type": "UnitPriceSpecification", "price": pr[2][0].strip('$'), "priceCurrency": "USD", "unitText": "YEAR"}}
                  for n, _, pr, _, _ in PLANS]}
faq = {"@context": "https://schema.org", "@type": "FAQPage",
       "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
    {"@type": "ListItem", "position": 2, "name": "Services", "item": SITE + "services"},
    {"@type": "ListItem", "position": 3, "name": "Booking app", "item": SITE + SLUG}]}
lds = re.findall(r'<script type="application/ld\+json">.*?</script>', out, re.S)
head_lds = [x for x in lds if '"Service"' in x or '"FAQPage"' in x or '"BreadcrumbList"' in x]
assert len(head_lds) == 3, len(head_lds)
for old, new in zip(head_lds, [app, faq, crumbs]):
    out = out.replace(old, '<script type="application/ld+json">' + json.dumps(new, ensure_ascii=False) + '</script>', 1)
open(SLUG + '.html', 'w', encoding='utf-8').write(out)
print('written', SLUG + '.html', len(out))
