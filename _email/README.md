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
