# Daily blog run (cleaningdigital.ca)

This folder is not published (GitHub Pages/Jekyll skips folders that start with `_`).
Repo: dallaswebagency/cleaningdigital.ca, branch main, served at https://cleaningdigital.ca/

## What one daily run does
Publish exactly ONE post: the first `todo` row in `topics-ai-receptionist.md`.
If no `todo` rows are left, do nothing and report that the series is finished.

## Steps
1. Read `WRITING-RULES.md` and `topics-ai-receptionist.md`. Read the latest published post in the series
   (`posts/*.json` with `"published": true`, newest date) and its `.html` body, as the style and
   structure reference. Do not reuse its intro scene or examples.
2. Research the topic on the web (intent, keywords, questions people ask, competitor gaps, any facts you cite).
3. Write `_blog-tools/posts/<slug>.json` (copy the field layout of post 1: slug, title, seo_title,
   description, card_text, category "AI Receptionist", date = today in America/Edmonton (YYYY-MM-DD),
   series "ai-receptionist", topic_no, cover, seo{...}, faqs (5-8), keep_reading (2 live posts, prefer
   earlier posts in this series)).
4. Write `_blog-tools/posts/<slug>.html` (article body only, with `<!--SERIES-->` and `<!--FAQ-->`).
5. Write `_blog-tools/posts/<slug>.images.py` (4-5 infographics incl. the cover) and run it from the repo root.
   Look at every image and fix anything cramped, overflowing or empty.
6. Run `python3 _blog-tools/build_post.py <slug>` from the repo root.
   It builds the page, adds the blog card, sitemap and llms.txt entries, the OG image,
   refreshes the series links in all earlier posts and the Guides section on the service page.
7. Check: every local href/src in the new page exists; JSON-LD parses; no em dashes; title tag 50-65 chars;
   take a full-page screenshot at 1280px and 390px and look at it.
8. Mark the topic row `done YYYY-MM-DD <slug>`.
9. Commit as `git -c user.name="Nakul Chandra" -c user.email="nakul@dallaswebagency.us" commit`
   with message "Blog: <title> (AI receptionist series N/10)" and the session trailer lines, then
   `git -c push.negotiate=true push origin HEAD`.
10. Wait for the GitHub Pages deploy (`gh run list -R dallaswebagency/cleaningdigital.ca -L 1`).
    If it fails with a GitHub-side error (e.g. Docker pull), re-run it once.
11. Report: post title, live URL, primary keyword, 1-line social caption.

## Tools
- `illus.py`: infographic templates (cover, steps, compare, checklist, chat, stat_row). Renders 1600x900 webp.
- `build_post.py <slug>`: builds and wires up a post. Safe to re-run.
- Python packages needed: playwright (with chromium), pillow.
