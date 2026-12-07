# Writing rules for cleaningdigital.ca blog posts

Condensed from Nakul's "AI Blog Writer for Cleaning Businesses" brief and the
"MASTER PROMPT: AI SEO BLOG WRITER - CLEANINGDIGITAL.CA". Follow all of it.

## Market and language
- Canada only. Never target the USA, never name US cities or states as target locations.
- Canadian spelling (colour, neighbourhood, centre, cheque, enquiry), Canadian terms, CAD ($) for any price.
- Use Canadian examples, seasons, weather and rules (for texting/email: CASL, link https://crtc.gc.ca/eng/com500/faq500.htm).
- Calgary is the primary city; mention other Canadian cities naturally (Edmonton, Red Deer, Toronto, Vancouver, Ottawa, Winnipeg, Halifax, Montreal and so on). No keyword stuffing, no fake local claims (we work remotely; office location is Cochrane, Alberta).

## Research first
- Search the topic, find search intent, primary keyword, 5-10 secondary keywords, People Also Ask style questions, and gaps in competitor articles.
- Never invent statistics, reviews, results, prices or studies. Only cite figures from a reliable source you have checked, and link it.

## Structure (every post)
1. H1 (the post title) answering a real search.
2. Intro that names the reader's problem (a short real-life scene works well).
3. Direct answer box near the top (`<div class="tldr">`), 3-6 points.
4. H2/H3 sections, many phrased as questions (good for Google and AI search).
5. Practical steps or tips (use `.bl-step` cards for numbered steps, `.bl-tips` grid for mistakes/tips, `.bl-two`/`.bl-three` cards for comparisons, `.prompt` for sample wording, `.bl-note` for a key callout).
6. Comparison, costs or process where relevant (no invented prices).
7. Common mistakes.
8. A Canadian example section (Calgary first, mention another city).
9. `<!--SERIES-->` then `<!--FAQ-->` (5-8 FAQs in the JSON, answers 1-3 sentences, add an internal link in at least two answers).
10. `.bl-final` "Final thoughts" then the dark CTA box (`.ai-cta.bl-cta`) with "Book a free call" (book-a-call.html) plus a link to the most relevant service page.

## Internal links (at least 6 per post)
- The series service page (AI receptionist series: ai-receptionist-for-cleaning-companies.html; GEO series: generative-engine-optimization-for-cleaning-companies.html)
- Earlier posts in the series (only ones already live) and older blog posts that fit.
- Relevant service pages: google-ads-for-cleaning-companies.html, booking-system-for-cleaning-companies.html, web-design-for-cleaning-companies.html, local-seo-for-cleaning-companies.html, google-business-profile-for-cleaning-companies.html, meta-ads-for-cleaning-companies.html, cleaning-company-marketing-calgary-alberta.html, cleaning-company-marketing-canada.html
- Only link to files that exist in the repo. build_post.py refuses keep_reading targets that are not live.
- 1-3 external links to credible sources (government, HBR, Google help docs), opened in a new tab.

## Images
- 4-5 infographics per post made with `_blog-tools/illus.py` (cover, steps, compare, checklist, chat, stat_row). Write them in `_blog-tools/posts/<slug>.images.py`, save to `assets/blog/<short-prefix>-<name>.webp`.
- Each `<figure class="post-fig bk-ill">` gets a descriptive alt, a title and a short figcaption. File names use keywords.
- Keep infographic text short and true. Example business names must be invented and generic (e.g. "Sparkle Clean Calgary"), never a real company.

## Voice
- Written for cleaning company owners in plain, simple English. Short paragraphs. Talk like a helpful person who has run a cleaning business, not like an AI.
- No em dashes anywhere (build_post.py rejects them). No hype words (revolutionary, game-changer, unlock, leverage, seamless, in today's fast-paced world).
- No aggressive sales language. One soft CTA at the end, plus the hero buttons that the template already has.
- Never repeat the same intro scene, examples or sentence patterns used in earlier posts of the series. Vary structure and examples.

## SEO fields (in posts/<slug>.json)
- seo_title 50-65 characters with the primary keyword near the start.
- description 140-160 characters.
- "seo" block: primary_keyword, secondary_keywords, search_intent, target_location, external_refs, social_caption.

## CTAs and popup (automatic)
- assets/main.js adds 3 CTA boxes between the H2 sections of every blog post and a small "book a free call" popup (after 35% scroll or 30 s, hidden for 3 days once closed). Do not add extra mid-article CTA boxes by hand; just keep the final CTA box.
