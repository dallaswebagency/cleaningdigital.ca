# Infographics for this post. Run from repo root: python3 _blog-tools/posts/<slug>.images.py
import sys; sys.path.insert(0, '_blog-tools'); import illus as I
P = 'assets/blog/ai-receptionist-google-ads-'
I.save(P+'cover', I.cover('Google Ads leads', 'Get more from every paid click',
    ['Every ad call and chat answered', 'Track calls, chats and forms', 'Teach Google which leads book'],
    chat=[('in', 'Saw your ad. How much for a move-out clean, 2 bed condo?'),
          ('out', 'Happy to help! Is it empty, and are appliances included?'),
          ('in', 'Empty. Oven and fridge too, please.'),
          ('out', 'Thanks! I have the 28th or 29th open. Which works?')]))
I.save(P+'click-to-booking', I.steps('From paid click to booked clean', [
    ('Click', 'Someone taps your ad. You pay.'),
    ('Contact', 'They call, chat or fill a form.'),
    ('Answer', 'Seconds, or the lead moves on.'),
    ('Qualify', 'Right service, right area.'),
    ('Book', 'A date in your calendar.')], kicker='Five links, one budget'))
I.save(P+'conversions', I.compare('What to count as a conversion', ['Lead type', 'Weak signal', 'Better signal'], [
    ['Ad calls', '~Any call over 60 seconds', '+Qualified or booked calls'],
    ['Website calls', '-Not tracked at all', '+Forwarding number, tied to the click'],
    ['Chat', '-Chat window opened', '+Details collected or job booked'],
    ['Lead forms', '~Form submitted', '+Form that became a booking'],
    ['Results', '-Calls and clicks', '+Booked cleans and their value']],
    kicker='Teach Google what a good lead is'))
I.save(P+'evening-call', I.chat('An evening ad chat, answered and tracked', [
    ('in', 'Hi, saw your ad on Google. Can you clean my place before I move out on the 30th?'),
    ('out', 'Yes, we can help. How many bedrooms and bathrooms, and will it be empty?'),
    ('in', '2 bed, 1 bath, empty by the 29th.'),
    ('out', 'I can book the 29th at 1 pm. You will get a text to confirm. Does that work?')],
    side_note=('What gets logged', ['Source: Google Ads click', 'Service: move-out clean', 'Outcome: booked for the 29th', 'Sent back to Google Ads']),
    kicker='7:40 pm, team off for the day'))
I.save(P+'transcripts', I.checklist('What transcripts tell you about your ads', [
    ('Job seekers', 'Add jobs and hiring as negatives.'),
    ('Out-of-area callers', 'Tighten location settings.'),
    ('Services you skip', 'Exclude those search terms.'),
    ('Price shock', 'Fix the ad or landing page.'),
    ('Repeat questions', 'Answer them on the page.'),
    ('Best hours', 'Adjust your ad schedule.')], kicker='Read a week of ad calls', cols=2))
print('images done')
