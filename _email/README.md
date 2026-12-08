# Plan form mailer: setup (about 5 minutes, once)

The pricing page "Send my plan" form posts to a small Google Apps Script that runs in
karen@cleaningdigital.ca's Google Workspace. It sends two designed emails from Karen's address:
- Admin email to karen@cleaningdigital.ca, cc nakul@dallaswebagency.us (Reply goes to the customer)
- Confirmation email to the customer (Reply goes to Karen)
It can also log every inquiry to a Google Sheet.

Until it is set up, the site falls back to FormSubmit in the background (no FormSubmit page is shown).

## Steps (signed in as karen@cleaningdigital.ca)
1. Go to https://script.google.com and click **New project**. Name it "CleaningDigital plan form".
2. Delete the sample code, paste everything from `_email/Code.gs`, and click **Save**.
3. Optional: create a Google Sheet called "Plan inquiries", copy its ID from the URL
   (the long part between /d/ and /edit) into `SHEET_ID` at the top of the script, and save.
4. In the function menu choose **sendTest** and click **Run**. Approve the permissions
   (Gmail, and Sheets if used). You get both test emails in Karen's inbox.
5. Click **Deploy > New deployment**, type **Web app**:
   - Execute as: **Me (karen@cleaningdigital.ca)**
   - Who has access: **Anyone**
   Click **Deploy** and copy the **Web app URL** (ends in `/exec`).
6. Send that URL to Nakul or Claude. It goes into `assets/plan-cart.js` as `MAILER`.

## Changing the emails later
Edit the text in Code.gs (adminHtml / customerHtml), save, then **Deploy > Manage deployments >
Edit > Version: New version > Deploy**. The URL stays the same.

## Limits
Google Workspace accounts can send about 1,500 emails a day through Apps Script, far more than needed.

## Live setup (Dec 9, 2026)
- Script project "CleaningDigital Plan Form Mailer" in cleaningdigitalteam@gmail.com's Apps Script, so emails come from cleaningdigitalteam@gmail.com (display name "Karen at CleaningDigital", replies go to karen@cleaningdigital.ca).
- The old copy in nakul@cleanningdigital.com's Apps Script (Dec 4) is no longer used by the site.
- Web app URL is set as MAILER in assets/plan-cart.js. After editing the code, use Deploy > Manage deployments > Edit > New version so the same URL keeps working.

## Vendasta CRM (live)
- Kove Business App > Automations > "Website pricing form to CRM lead": trigger "A webhook is received", then "Create a contact" (Lead; Original source and Tags come from the payload: pricing form = "Website pricing form" / "Pricing plan inquiry", contact page = "Website contact form" / "Contact form inquiry"; details in Message). Add follow-up steps after the contact step.
- Forms that use this script: pricing.html (assets/plan-cart.js, form "plan") and contact.html (assets/contact-form.js, form "contact"). Both send admin email to karen@ with cc nakul@dallaswebagency.us.
- The webhook URL is stored in the Apps Script project as Script Property VENDASTA_WEBHOOK (not in this public repo). Run testVendasta() in the editor to send a test contact.

## Zoho CRM (optional, not used)
1. Karen signs up at zoho.com/crm with karen@cleaningdigital.ca from Canada (account lands in the Canada data centre, crm.zohocloud.ca), then invites nakul@cleanningdigital.com as a user.
2. In Zoho CRM: Settings > Webforms > Leads > Create form with First Name, Last Name, Email, Phone, Website, Description, Lead Source. Copy the hidden inputs from its embed code (xnQsjsdp, xmIwtLD, actionType, zc_gad).
3. In the Apps Script project: Project Settings > Script Properties > add ZOHO_FORM with
   {"url":"https://crm.zohocloud.ca/crm/WebToLeadForm","hidden":{"xnQsjsdp":"...","xmIwtLD":"...","actionType":"TGVhZHM=","zc_gad":""}}
   No redeploy is needed. Every new inquiry then also creates a Lead (source "Website pricing page") with the plan, totals and message in Description.
