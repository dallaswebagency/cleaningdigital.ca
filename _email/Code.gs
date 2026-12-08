/**
 * CleaningDigital pricing-plan form mailer (Google Apps Script).
 *
 * Runs inside the cleaningdigitalteam@gmail.com Google account (sender address) and sends:
 *   1. an admin email to Karen (cc Nakul) with the customer's details and plan
 *   2. a confirmation email to the customer (replies go to Karen)
 *   3. a new contact in the Vendasta CRM (Script Property VENDASTA_WEBHOOK, see README)
 *   4. optional: a Lead in Zoho CRM (Script Property ZOHO_FORM)
 * Optional: logs every inquiry to a Google Sheet (set SHEET_ID).
 *
 * Setup (once, about 5 minutes) is in _email/README.md.
 */
var CFG = {
  ADMIN_TO: 'karen@cleaningdigital.ca',
  ADMIN_CC: 'nakul@dallaswebagency.us',
  FROM_NAME: 'CleaningDigital',
  SHEET_ID: '',               // optional: Google Sheet ID to log leads
  SITE: 'https://cleaningdigital.ca/',
  LOGO: 'https://cleaningdigital.ca/assets/logo.png',
  LOGO_WHITE: 'https://cleaningdigital.ca/assets/logo-white.png',
  ASSETS: 'https://cleaningdigital.ca/assets/email/',
  PHONE: '+1 (587) 812-5606',
  PHONE_TEL: '+15878125606',
  EMAIL: 'karen@cleaningdigital.ca',
  ADDRESS: 'Cochrane, Alberta, Canada',
  ADDRESS_SHORT: 'Cochrane, Alberta',
  BOOK: 'https://cleaningdigital.ca/book-a-call.html',
  LINKEDIN: 'https://www.linkedin.com/company/cleaning-digital/'
};

/* ---------- web app endpoint ---------- */
function doPost(e) {
  try {
    var d = JSON.parse((e && e.postData && e.postData.contents) || '{}');
    if (d._honey) return json_({ ok: true });                       // bot trap
    var form = d.form === 'contact' ? 'contact' : 'plan';
    var name = clean_(d.name, 80), email = clean_(d.email, 120), phone = clean_(d.phone, 40);
    if (!name || (form === 'plan' && !phone) || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) return json_({ ok: false, error: 'missing fields' });
    var cache = CacheService.getScriptCache(), key = 'rl_' + email.toLowerCase();
    if (cache.get(key)) return json_({ ok: true, throttled: true });  // 1 per minute per email
    cache.put(key, '1', 60);

    var lead = {
      form: form, service: clean_(d.service, 120),
      name: name, email: email, phone: phone,
      website: clean_(d.website, 200), message: clean_(d.message, 2000),
      items: (d.items || []).slice(0, 40).map(function (i) {
        return { name: clean_(i.name, 120), qty: Math.max(1, parseInt(i.qty, 10) || 1), price: clean_(i.price, 80), type: clean_(i.type, 20) };
      }),
      oneTime: clean_(d.oneTime, 40), monthly: clean_(d.monthly, 40), firstPayment: clean_(d.firstPayment, 40),
      quoted: parseInt(d.quoted, 10) || 0, page: clean_(d.page, 300),
      when: Utilities.formatDate(new Date(), 'America/Edmonton', "EEE, MMM d, yyyy 'at' h:mm a z")
    };

    GmailApp.sendEmail(CFG.ADMIN_TO, (lead.form === 'contact' ? 'New contact message: ' : 'New plan inquiry: ') + lead.name + (lead.website ? ' (' + lead.website + ')' : ''),
      adminText(lead), { htmlBody: adminHtml(lead), cc: CFG.ADMIN_CC, replyTo: lead.email, name: CFG.FROM_NAME + ' Website' });
    GmailApp.sendEmail(lead.email, (lead.form === 'contact' ? 'Thanks for getting in touch, ' : 'We have your plan, ') + firstName_(lead.name) + ' | CleaningDigital',
      customerText(lead), { htmlBody: customerHtml(lead), replyTo: CFG.ADMIN_TO, name: 'Karen at ' + CFG.FROM_NAME });

    if (CFG.SHEET_ID) {
      var sh = SpreadsheetApp.openById(CFG.SHEET_ID).getSheets()[0];
      if (sh.getLastRow() === 0) sh.appendRow(['Date', 'Name', 'Email', 'Phone', 'Website', 'Plan', 'One-time', 'Monthly', 'Quoted items', 'Message', 'Page']);
      sh.appendRow([new Date(), lead.name, lead.email, lead.phone, lead.website, lead.items.map(function (i) { return i.name + (i.qty > 1 ? ' x' + i.qty : '') + ' (' + i.price + ')'; }).join('\n'),
        lead.oneTime, lead.monthly, lead.quoted, lead.message, lead.page]);
    }
    try { vendastaLead_(lead); } catch (verr) { console.error('Vendasta: ' + verr); }
    try { zohoLead_(lead); } catch (zerr) { console.error('Zoho: ' + zerr); }
    return json_({ ok: true });
  } catch (err) {
    console.error(err);
    return json_({ ok: false, error: String(err) });
  }
}
function doGet() { return json_({ ok: true, service: 'cleaningdigital plan form' }); }

/* Run this once from the editor to send both test emails to yourself. */
function sendTest() {
  var me = Session.getActiveUser().getEmail();
  var lead = sampleLead_(); lead.email = me;
  GmailApp.sendEmail(me, '[TEST] New plan inquiry: ' + lead.name, adminText(lead), { htmlBody: adminHtml(lead), name: CFG.FROM_NAME + ' Website' });
  GmailApp.sendEmail(me, '[TEST] We have your plan, ' + firstName_(lead.name) + ' | CleaningDigital', customerText(lead), { htmlBody: customerHtml(lead), name: 'Karen at ' + CFG.FROM_NAME });
}

/* ---------- Vendasta CRM (automation webhook) ----------
 * Script Property VENDASTA_WEBHOOK = the "A webhook is received" URL of the
 * "Website pricing form to CRM lead" automation in the Kove Business App. Kept out of the repo on purpose. */
function vendastaLead_(lead) {
  var props = PropertiesService.getScriptProperties(), url = props.getProperty('VENDASTA_WEBHOOK');
  if (!url) return;
  var n = splitName_(lead.name);
  var plan = lead.items.map(function (i) { return '- ' + i.name + (i.qty > 1 ? ' x' + i.qty : '') + ': ' + i.price; }).join('\n');
  var isContact = lead.form === 'contact';
  var details = (isContact ? 'Contact form message from cleaningdigital.ca\n\n' : 'Pricing plan inquiry from cleaningdigital.ca\n\n') +
    'Website: ' + (lead.website || '-') +
    (isContact ? '\nInterested in: ' + (lead.service || '-') :
      '\n\nPlan:\n' + (plan || '-') +
      '\n\nOne-time: ' + (lead.oneTime || '-') + '\nMonthly: ' + (lead.monthly || '-') + '\nFirst payment: ' + (lead.firstPayment || '-') +
      (lead.quoted ? '\nItems priced on request: ' + lead.quoted : '')) +
    (lead.message ? '\n\nMessage:\n' + lead.message : '') + '\n\nPage: ' + (lead.page || '-') + '\nSent: ' + lead.when;
  var body = { account_id: props.getProperty('VENDASTA_ACCOUNT') || 'AG-7HL6VH65G2', first_name: n.first, last_name: n.last,
    email: lead.email, phone: lead.phone, website: lead.website, details: details.slice(0, 9000),
    source: isContact ? 'Website contact form' : 'Website pricing form',
    tag: isContact ? 'Contact form inquiry' : 'Pricing plan inquiry' };
  var r = UrlFetchApp.fetch(url, { method: 'post', contentType: 'application/json', payload: JSON.stringify(body), muteHttpExceptions: true });
  console.log('Vendasta ' + r.getResponseCode() + ' ' + r.getContentText().slice(0, 200));
}
function splitName_(full) {
  var parts = String(full || '').trim().split(/\s+/);
  return parts.length > 1 ? { first: parts.slice(0, -1).join(' '), last: parts[parts.length - 1] } : { first: parts[0] || '', last: '' };
}

/* Run from the editor to send a test contact to Vendasta (no emails). */
function testVendasta() { var l = sampleLead_(); l.name = 'Test Webhook'; l.email = 'nakul@cleanningdigital.com'; vendastaLead_(l); }

/* ---------- Zoho CRM (web-to-lead) ----------
 * Script Property ZOHO_FORM = {"url":"https://crm.zohocloud.ca/crm/WebToLeadForm","hidden":{"xnQsjsdp":"..","xmIwtLD":"..","actionType":"TGVhZHM=","zc_gad":""}}
 * copied from the hidden inputs of the Zoho web form's embed code. */
function zohoLead_(lead) {
  var raw = PropertiesService.getScriptProperties().getProperty('ZOHO_FORM');
  if (!raw) return;
  var f = JSON.parse(raw), parts = String(lead.name).split(/\s+/);
  var last = parts.length > 1 ? parts.pop() : parts[0], first = parts.length && parts[0] !== last ? parts.join(' ') : '';
  var plan = lead.items.map(function (i) { return '- ' + i.name + (i.qty > 1 ? ' x' + i.qty : '') + ': ' + i.price; }).join('\n');
  var desc = 'Plan from pricing page:\n' + plan +
    '\n\nOne-time: ' + (lead.oneTime || '-') + '\nMonthly: ' + (lead.monthly || '-') + '\nFirst payment: ' + (lead.firstPayment || '-') +
    (lead.quoted ? '\nItems on quote: ' + lead.quoted : '') + (lead.message ? '\n\nMessage:\n' + lead.message : '') + '\n\nPage: ' + lead.page;
  var p = {};
  Object.keys(f.hidden || {}).forEach(function (k) { p[k] = f.hidden[k]; });
  p['First Name'] = first; p['Last Name'] = last; p['Email'] = lead.email; p['Phone'] = lead.phone;
  p['Website'] = lead.website; p['Description'] = desc.slice(0, 31000);
  p['Lead Source'] = 'Website pricing page';
  var r = UrlFetchApp.fetch(f.url, { method: 'post', payload: p, followRedirects: false, muteHttpExceptions: true });
  console.log('Zoho ' + r.getResponseCode());
}

/* ---------- helpers ---------- */
function json_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
function clean_(v, max) { return String(v == null ? '' : v).replace(/[\u0000-\u001f\u007f]/g, ' ').trim().slice(0, max || 200); }
function esc_(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
function firstName_(n) { return String(n || '').split(/\s+/)[0] || 'there'; }
function href_(u) { u = String(u || '').trim(); if (!u || u === '-') return ''; return /^https?:\/\//i.test(u) ? u : 'https://' + u; }

/* ---------- email layout ---------- */
var C = { red: '#C8102E', redDk: '#8E0B21', ink: '#1F1416', text: '#3A2C2F', muted: '#7A6A6D', line: '#EADFE1', tint: '#FBF1F3', bg: '#F4EEEF' };
var FONT = "font-family:Inter,'Segoe UI',Helvetica,Arial,sans-serif;";

function layout_(preheader, inner, note) {
  return '<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light"><title>CleaningDigital</title><style>@media only screen and (max-width:480px){.fcell{display:block!important;width:100%!important;padding:0 0 20px!important}.fcell img{margin:0 auto!important}}</style></head>' +
    '<body style="margin:0;padding:0;background:' + C.bg + ';' + FONT + '">' +
    '<div style="display:none;max-height:0;overflow:hidden;opacity:0">' + esc_(preheader) + '</div>' +
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:' + C.bg + '"><tr><td align="center" style="padding:28px 12px">' +
    '<table role="presentation" width="600" cellpadding="0" cellspacing="0" style="width:100%;max-width:600px;background:#ffffff;border-radius:18px;overflow:hidden;border:1px solid ' + C.line + '">' +
    // header
    '<tr><td style="height:6px;background:' + C.red + ';font-size:0;line-height:0">&nbsp;</td></tr>' +
    '<tr><td style="padding:26px 32px 18px;border-bottom:1px solid ' + C.line + '"><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>' +
    '<td valign="middle"><a href="' + CFG.SITE + '"><img src="' + CFG.LOGO + '" width="190" alt="CleaningDigital" style="display:block;width:190px;height:auto;border:0"></a></td>' +
    '<td valign="middle" align="right" style="' + FONT + 'font-size:12px;color:' + C.muted + ';line-height:1.5">Websites &amp; marketing<br>for cleaning companies</td>' +
    '</tr></table></td></tr>' +
    inner +
    // footer
    '<tr><td style="background:' + C.ink + ';padding:34px 28px 30px" align="center">' +
    '<a href="' + CFG.SITE + '"><img src="' + CFG.LOGO_WHITE + '" width="170" alt="CleaningDigital" style="display:block;width:170px;height:auto;border:0;margin:0 auto"></a>' +
    '<div style="' + FONT + 'font-size:13px;line-height:1.6;color:#E9CDD2;margin:12px auto 0;max-width:380px">Websites, local SEO and Google Ads for cleaning companies across Canada.</div>' +
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin-top:24px"><tr>' +
    footCell_('pin', 'Office', esc_(CFG.ADDRESS_SHORT), '') +
    footCell_('phone', 'Call or text', CFG.PHONE, 'tel:' + CFG.PHONE_TEL) +
    footCell_('mail', 'Email us', CFG.EMAIL, 'mailto:' + CFG.EMAIL) +
    '</tr></table>' +
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin-top:24px"><tr><td style="border-top:1px solid rgba(255,255,255,.14);font-size:0;line-height:0">&nbsp;</td></tr></table>' +
    '<div style="margin-top:18px">' +
    footLink_(CFG.SITE, 'Website') + footLink_(CFG.SITE + 'pricing.html', 'Pricing') + footLink_(CFG.BOOK, 'Book a free call') +
    '<a href="' + CFG.LINKEDIN + '" style="display:inline-block;vertical-align:middle;margin:4px 6px"><img src="' + CFG.ASSETS + 'ico-linkedin.png" width="30" height="30" alt="LinkedIn" style="display:block;border:0;width:30px;height:30px"></a>' +
    '</div>' +
    '<div style="' + FONT + 'font-size:12px;line-height:1.6;color:#B89BA1;margin-top:16px">CleaningDigital by Kove Marketing &middot; Google Partner &middot; Meta Business Partner</div>' +
    '</td></tr></table>' +
    '<div style="' + FONT + 'font-size:11px;color:' + C.muted + ';padding:14px 20px;max-width:560px;line-height:1.5;text-align:center">' + (note || 'You are receiving this email because a plan was sent from cleaningdigital.ca. Prices are in CAD and before tax. No payment was taken.') + '</div>' +
    '</td></tr></table></body></html>';
}

function footCell_(icon, label, value, link) {
  var v = link ? '<a href="' + link + '" style="color:#ffffff;text-decoration:none">' + value + '</a>' : value;
  return '<td class="fcell" width="33%" align="center" valign="top" style="padding:0 6px">' +
    '<img src="' + CFG.ASSETS + 'ico-' + icon + '.png" width="36" height="36" alt="" style="display:block;margin:0 auto;border:0;width:36px;height:36px">' +
    '<div style="' + FONT + 'font-size:11px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:#F3B5BF;margin-top:10px">' + label + '</div>' +
    '<div style="' + FONT + 'font-size:13px;line-height:1.5;color:#ffffff;margin-top:4px;word-break:break-word">' + v + '</div></td>';
}
function footLink_(href, label) {
  return '<a href="' + href + '" style="display:inline-block;vertical-align:middle;' + FONT + 'font-size:13px;font-weight:600;color:#ffffff;text-decoration:none;border:1px solid rgba(255,255,255,.28);border-radius:999px;padding:7px 14px;margin:4px 4px">' + label + '</a>';
}

function btn_(href, label, primary) {
  return '<a href="' + href + '" style="display:inline-block;' + FONT + 'font-size:15px;font-weight:700;text-decoration:none;border-radius:999px;padding:13px 24px;margin:0 6px 8px 0;' +
    (primary ? 'background:' + C.red + ';color:#ffffff;border:1px solid ' + C.red : 'background:#ffffff;color:' + C.ink + ';border:1px solid #D9CBCE') + '">' + label + '</a>';
}

function planTable_(lead) {
  var rows = lead.items.map(function (i) {
    return '<tr><td style="padding:12px 0;border-bottom:1px solid ' + C.line + ';' + FONT + 'font-size:14px;color:' + C.ink + '"><strong style="font-weight:600">' + esc_(i.name) + '</strong>' + (i.qty > 1 ? ' <span style="color:' + C.muted + '">x' + i.qty + '</span>' : '') + '</td>' +
      '<td align="right" style="padding:12px 0;border-bottom:1px solid ' + C.line + ';' + FONT + 'font-size:14px;color:' + C.ink + ';font-weight:700;white-space:nowrap">' + esc_(i.price) + '</td></tr>';
  }).join('');
  var tot = function (l, v, strong) {
    return '<tr><td style="padding:6px 0;' + FONT + 'font-size:14px;color:' + (strong ? C.ink : C.text) + (strong ? ';font-weight:700' : '') + '">' + l + '</td><td align="right" style="padding:6px 0;' + FONT + 'font-size:' + (strong ? '16' : '14') + 'px;font-weight:700;color:' + (strong ? C.red : C.ink) + '">' + esc_(v) + '</td></tr>';
  };
  return '<table role="presentation" width="100%" cellpadding="0" cellspacing="0">' + rows + '</table>' +
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin-top:14px;background:' + C.tint + ';border-radius:12px"><tr><td style="padding:12px 16px">' +
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0">' + tot('One-time total', lead.oneTime) + tot('Monthly total', lead.monthly) + tot('First payment', lead.firstPayment, true) +
    (lead.quoted ? '<tr><td colspan="2" style="padding-top:6px;' + FONT + 'font-size:12px;color:' + C.muted + '">' + lead.quoted + ' item' + (lead.quoted > 1 ? 's are' : ' is') + ' quoted after a short call and not included above.</td></tr>' : '') +
    '</table></td></tr></table>';
}

function h1_(t) { return '<h1 style="margin:0;' + FONT + 'font-size:26px;line-height:1.25;color:' + C.ink + ';font-weight:800">' + t + '</h1>'; }
function p_(t, extra) { return '<p style="margin:12px 0 0;' + FONT + 'font-size:15px;line-height:1.6;color:' + C.text + ';' + (extra || '') + '">' + t + '</p>'; }
function label_(t) { return '<div style="' + FONT + 'font-size:11px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:' + C.redDk + ';margin:0 0 8px">' + t + '</div>'; }

/* ---------- admin email ---------- */
function adminHtml(lead) {
  var site = href_(lead.website), isC = lead.form === 'contact';
  var row = function (k, v) { return '<tr><td style="padding:7px 0;width:110px;' + FONT + 'font-size:13px;color:' + C.muted + ';vertical-align:top">' + k + '</td><td style="padding:7px 0;' + FONT + 'font-size:15px;color:' + C.ink + ';font-weight:600">' + v + '</td></tr>'; };
  var inner =
    '<tr><td style="padding:28px 32px 6px">' +
    '<span style="display:inline-block;background:' + C.tint + ';color:' + C.redDk + ';' + FONT + 'font-size:12px;font-weight:700;border-radius:999px;padding:6px 12px">' + (isC ? 'New contact message' : 'New plan inquiry') + '</span>' +
    '<div style="height:12px"></div>' + h1_(esc_(lead.name) + (isC ? ' sent a message from the contact page' : ' sent a plan from the pricing page')) +
    p_('Received ' + esc_(lead.when) + '. Reply to this email to answer them directly.') +
    '</td></tr>' +
    '<tr><td style="padding:18px 32px 4px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="border:1px solid ' + C.line + ';border-radius:14px"><tr><td style="padding:14px 18px">' +
    label_('Contact') + '<table role="presentation" width="100%" cellpadding="0" cellspacing="0">' +
    row('Name', esc_(lead.name)) +
    row('Email', '<a href="mailto:' + esc_(lead.email) + '" style="color:' + C.red + ';text-decoration:none">' + esc_(lead.email) + '</a>') +
    row('Phone', lead.phone ? '<a href="tel:' + esc_(lead.phone.replace(/[^\d+]/g, '')) + '" style="color:' + C.red + ';text-decoration:none">' + esc_(lead.phone) + '</a>' : '<span style="color:' + C.muted + ';font-weight:400">Not provided</span>') +
    row('Website', site ? '<a href="' + esc_(site) + '" style="color:' + C.red + ';text-decoration:none">' + esc_(lead.website) + '</a>' : '<span style="color:' + C.muted + ';font-weight:400">Not provided</span>') +
    (isC ? row('Interested in', esc_(lead.service || 'Not sure yet')) : '') +
    '</table></td></tr></table></td></tr>' +
    (isC ? '' : '<tr><td style="padding:16px 32px 4px">' + label_('Their plan') + planTable_(lead) + '</td></tr>') +
    (lead.message && lead.message !== '-' ? '<tr><td style="padding:16px 32px 4px">' + label_('Message') + '<div style="' + FONT + 'font-size:15px;line-height:1.6;color:' + C.text + ';background:#FAF7F7;border-left:3px solid ' + C.red + ';padding:12px 14px;border-radius:8px;white-space:pre-wrap">' + esc_(lead.message) + '</div></td></tr>' : '') +
    '<tr><td style="padding:22px 32px 30px">' +
    btn_('mailto:' + esc_(lead.email) + '?subject=' + encodeURIComponent(isC ? 'Re: your message to CleaningDigital' : 'Your CleaningDigital plan'), 'Reply by email', true) +
    (lead.phone ? btn_('tel:' + esc_(lead.phone.replace(/[^\d+]/g, '')), 'Call ' + esc_(firstName_(lead.name)), false) : '') +
    (lead.page ? '<div style="' + FONT + 'font-size:12px;color:' + C.muted + ';margin-top:10px">Sent from: ' + esc_(lead.page) + '</div>' : '') +
    '</td></tr>';
  return layout_(isC ? 'New contact message from ' + lead.name + (lead.service ? ' about ' + lead.service : '') : 'New plan inquiry from ' + lead.name + ': ' + lead.oneTime + ' one-time + ' + lead.monthly, inner, isC ? 'You are receiving this email because a message was sent from the contact form on cleaningdigital.ca.' : '');
}
function adminText(lead) {
  if (lead.form === 'contact') return 'New contact message from cleaningdigital.ca\n\nName: ' + lead.name + '\nEmail: ' + lead.email + '\nPhone: ' + (lead.phone || '-') +
    '\nWebsite: ' + (lead.website || '-') + '\nInterested in: ' + (lead.service || '-') + '\n\nMessage: ' + (lead.message || '-') + '\n\nReceived: ' + lead.when;
  return 'New plan inquiry from cleaningdigital.ca\n\nName: ' + lead.name + '\nEmail: ' + lead.email + '\nPhone: ' + lead.phone + '\nWebsite: ' + (lead.website || '-') +
    '\n\nPlan:\n' + lead.items.map(function (i) { return '- ' + i.name + (i.qty > 1 ? ' x' + i.qty : '') + ': ' + i.price; }).join('\n') +
    '\n\nOne-time: ' + lead.oneTime + '\nMonthly: ' + lead.monthly + '\nFirst payment: ' + lead.firstPayment + (lead.quoted ? '\nQuoted after call: ' + lead.quoted + ' item(s)' : '') +
    '\n\nMessage: ' + (lead.message || '-') + '\n\nReceived: ' + lead.when;
}

/* ---------- customer email ---------- */
function customerHtml(lead) {
  var isC = lead.form === 'contact';
  var step = function (n, t, s) {
    return '<tr><td width="36" valign="top" style="padding:8px 0"><div style="width:28px;height:28px;border-radius:50%;background:' + C.red + ';color:#ffffff;' + FONT + 'font-size:13px;font-weight:700;line-height:28px;text-align:center">' + n + '</div></td>' +
      '<td style="padding:8px 0 8px 6px;' + FONT + 'font-size:14px;line-height:1.5;color:' + C.text + '"><strong style="color:' + C.ink + '">' + t + '</strong><br>' + s + '</td></tr>';
  };
  var inner =
    '<tr><td style="padding:30px 32px 6px">' +
    '<div style="width:56px;height:56px;border-radius:50%;background:#0F7A3D;color:#ffffff;font-size:28px;line-height:56px;text-align:center;' + FONT + 'font-weight:700">&#10003;</div>' +
    '<div style="height:16px"></div>' + h1_('Thanks, ' + esc_(firstName_(lead.name)) + (isC ? '. We got your message.' : '. We have your plan.')) +
    p_(isC ? 'Thank you for getting in touch with CleaningDigital. Karen or Nakul will read your message and reply, usually within one business day.'
           : 'Thank you for building your plan with CleaningDigital. Karen or Nakul will review it and get back to you with next steps, usually within one business day.') +
    '</td></tr>' +
    (isC ? (lead.message ? '<tr><td style="padding:18px 32px 4px">' + label_('Your message') + '<div style="' + FONT + 'font-size:15px;line-height:1.6;color:' + C.text + ';background:#FAF7F7;border-left:3px solid ' + C.red + ';padding:12px 14px;border-radius:8px;white-space:pre-wrap">' + esc_(lead.message) + '</div></td></tr>' : '')
         : '<tr><td style="padding:18px 32px 4px">' + label_('Your plan') + planTable_(lead) + '</td></tr>') +
    '<tr><td style="padding:20px 32px 4px">' + label_('What happens next') +
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0">' +
    (isC ? step(1, 'We read your message', 'We look at your website and Google profile so our reply is useful.')
         : step(1, 'We review your plan', 'We look at your current website, Google profile and the services you picked.')) +
    step(2, 'We get in touch', 'We reach out by email or phone to talk through your goals and answer questions.') +
    step(3, 'You decide', isC ? 'If it is a fit, we suggest the right next step. No pressure and no obligation.' : 'We confirm scope and pricing together. Nothing is charged until you say yes.') +
    '</table></td></tr>' +
    '<tr><td style="padding:22px 32px 30px">' +
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:' + C.ink + ';border-radius:16px"><tr><td style="padding:22px 22px 14px">' +
    '<div style="' + FONT + 'font-size:18px;font-weight:700;color:#ffffff">Want to talk sooner?</div>' +
    '<div style="' + FONT + 'font-size:14px;line-height:1.55;color:#E9CDD2;margin:6px 0 14px">Pick a time that suits you, or call us directly.</div>' +
    btn_(CFG.BOOK, 'Book a free call', true) +
    '<a href="tel:' + CFG.PHONE_TEL + '" style="display:inline-block;' + FONT + 'font-size:15px;font-weight:700;text-decoration:none;border-radius:999px;padding:13px 22px;margin:0 6px 8px 0;color:#ffffff;border:1px solid rgba(255,255,255,.5)">Call or text ' + CFG.PHONE + '</a>' +
    '</td></tr></table>' +
    p_(isC ? 'Want to add something? Just reply to this email.' : 'Questions about your plan? Just reply to this email.', 'font-size:14px;color:' + C.muted) +
    '</td></tr>';
  return layout_(isC ? 'We got your message. Here is what happens next.' : 'We have your plan. Here is a copy and what happens next.', inner, isC ? 'You are receiving this email because a message was sent from the contact form on cleaningdigital.ca.' : '');
}
function customerText(lead) {
  if (lead.form === 'contact') return 'Thanks, ' + firstName_(lead.name) + '. We got your message.\n\nKaren or Nakul will read it and reply, usually within one business day.' +
    (lead.message ? '\n\nYour message:\n' + lead.message : '') +
    '\n\nWant to talk sooner? Book a free call: ' + CFG.BOOK + ' or call or text ' + CFG.PHONE + '.\n\nCleaningDigital by Kove Marketing\n' + CFG.ADDRESS + '\n' + CFG.EMAIL + '\n' + CFG.SITE;
  return 'Thanks, ' + firstName_(lead.name) + '. We have your plan.\n\nKaren or Nakul will review it and get back to you with next steps, usually within one business day.\n\nYour plan:\n' +
    lead.items.map(function (i) { return '- ' + i.name + (i.qty > 1 ? ' x' + i.qty : '') + ': ' + i.price; }).join('\n') +
    '\n\nOne-time: ' + lead.oneTime + '\nMonthly: ' + lead.monthly + '\nFirst payment: ' + lead.firstPayment +
    '\n\nWant to talk sooner? Book a free call: ' + CFG.BOOK + ' or call or text ' + CFG.PHONE + '.\n\nCleaningDigital by Kove Marketing\n' + CFG.ADDRESS + '\n' + CFG.EMAIL + '\n' + CFG.SITE;
}

function sampleLead_() {
  return { name: 'Jane Smith', email: 'jane@example.com', phone: '403 555 0100', website: 'sparklecleancalgary.ca', message: 'We clean homes in Calgary and Airdrie. Looking to get more move-out jobs.',
    items: [{ name: 'Combo: Website & Lead Growth', qty: 1, price: '$1,899 one-time + $899/month' }, { name: 'Google Ads landing page', qty: 1, price: '$299 one-time' },
      { name: 'Additional location landing page', qty: 2, price: '$398 one-time' }, { name: 'AI receptionist: Professional', qty: 1, price: 'Quoted after call' }],
    oneTime: '$2,596', monthly: '$899/month', firstPayment: '$3,495', quoted: 1, page: 'https://cleaningdigital.ca/pricing.html', when: 'Fri, Dec 4, 2026 at 9:40 AM MST' };
}

function sampleContact_() {
  return { form: 'contact', service: 'Website design', name: 'Jane Cooper', email: 'jane@sparkleclean.ca', phone: '+1 403 555 0142', website: 'sparkleclean.ca',
    message: 'Hi, our site is old and we get almost no calls from it. Can you take a look?', items: [], page: 'https://cleaningdigital.ca/contact.html', when: 'Fri, Dec 4, 2026 at 11:10 AM MST' };
}

/* node preview helper (ignored by Apps Script) */
if (typeof module !== 'undefined') module.exports = { adminHtml: adminHtml, customerHtml: customerHtml, sampleLead_: sampleLead_, sampleContact_: sampleContact_ };
