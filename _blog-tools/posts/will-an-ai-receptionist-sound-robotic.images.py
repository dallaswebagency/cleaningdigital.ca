# Infographics for this post. Run from repo root: python3 _blog-tools/posts/<slug>.images.py
import sys; sys.path.insert(0, '_blog-tools'); import illus as I
P = 'assets/blog/ai-receptionist-robotic-'
I.save(P+'cover', I.cover('AI receptionist worries', 'Will an AI receptionist sound robotic?',
    ['Honest answers to 6 common worries', 'What it should hand to you', 'Privacy and French in Canada'],
    chat=[('in', 'Hi, do you do carpet cleaning in Okotoks?'),
          ('out', 'We do! Is it for a few rooms or the whole home?'),
          ('in', 'Living room and stairs. Any time next week?')]))
I.save(P+'handoff-table', I.compare('What the AI answers vs what it hands to you', ['Type of question', 'AI answers', 'Your team'], [
    ['Hours and service areas', 'Yes', 'No need'],
    ['Services you offer', 'Yes', 'No need'],
    ['Price ranges you approved', 'Yes', 'Final quote'],
    ['Custom or large jobs', 'Collects details', 'Quotes it'],
    ['Complaints or damage', 'Takes a message', 'Calls back'],
    ['Anything it is unsure of', 'Says so', 'Follows up']], kicker='Set the rules once'))
I.save(P+'custom-quote-chat', I.chat('A custom quote handed off the right way', [
    ('in', 'How much to clean a 3 bed house after a reno? Lots of drywall dust.'),
    ('out', 'Post-reno cleans are quoted by the owner after a quick look. Can I get your address and a good time to call?'),
    ('in', 'Varsity, NW. After 5 today works.'),
    ('out', 'Thanks! Jordan will call you after 5 today with a quote.')],
    side_note=('A good hand-off', ['No guessed price', 'Collects the key details', 'Names who calls back', 'Gives a time']), kicker='Example'))
I.save(P+'test-checklist', I.checklist('Test it before customers hear it', [
    ('Call it yourself', 'Ask the 10 questions you hear most.'),
    ('Ask something odd', 'Check it admits what it does not know.'),
    ('Try a price question', 'It should only give ranges you approved.'),
    ('Test a hand-off', 'Make sure the message reaches a real person.'),
    ('Try French', 'If you serve Quebec or francophone clients.'),
    ('Read the transcripts', 'Fix wording in week one, then monthly.')], kicker='Before launch', cols=3))
I.save(P+'privacy-checklist', I.checklist('Privacy basics for AI calls in Canada', [
    ('Say you record', 'Tell callers at the start of the call.'),
    ('Say why', 'Give a clear, narrow purpose.'),
    ('Offer another way', 'Text, email or a callback from a person.'),
    ('Collect the basics', 'Name, address, job details.'),
    ('Limit retention', 'Delete what you no longer need.'),
    ('Check your vendor', 'Your rules apply to them too.')], kicker='General information, not legal advice', cols=3))
print('images done')
