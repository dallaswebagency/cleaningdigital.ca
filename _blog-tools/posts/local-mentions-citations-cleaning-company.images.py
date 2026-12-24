# Infographics for this post. Run from repo root: python3 _blog-tools/posts/<slug>.images.py
import sys; sys.path.insert(0, '_blog-tools'); import illus as I
P = 'assets/blog/mentions-'
I.save(P+'cover', I.cover('Local mentions for cleaning companies', 'Get talked about, not just listed',
    ['Sponsor and help where you work', 'Be useful to local media', 'Make sure it shows up online'],
    chat=[('in', 'Who sponsored the rink clean-up this year?'),
          ('out', 'A local cleaning company. The community newsletter thanked them by name.'),
          ('in', 'Nice. I will look them up.')]))
I.save(P+'listing-vs-mention', I.compare('Listings and mentions do different jobs', ['', 'Listing', 'Mention'], [
    ['Where it lives', 'A directory profile', 'News, blogs, sponsor pages'],
    ['Who writes it', '~You do', '+Someone else'],
    ['How fast', '+The same day', '~Weeks or months'],
    ['Hard to fake', '~Somewhat', '+Very'],
    ['What it shows', 'Who and where you are', 'That people know you']],
    kicker='You need both'))
I.save(P+'ideas', I.checklist('Mention ideas that fit a cleaning company', [
    ('Sponsor a local team or event', 'Minor hockey, a community event, a fun run'),
    ('Donate a clean through a charity', 'Ask what they really need first'),
    ('Join and take part', 'Chamber of commerce, BOMA, your BIA'),
    ('Help local reporters', 'Seasonal tips with a real local angle')],
    kicker='Genuine, local, and easy to repeat', cols=2))
I.save(P+'sponsorship-steps', I.steps('Turn a sponsorship into an online mention', [
    ('Ask', 'Will sponsors be named on a web page?'),
    ('Supply', 'Exact name, website, one line.'),
    ('Show up', 'Take part and take photos.'),
    ('Share', 'Post it and add it to your site.'),
    ('Log', 'Note the link and check it later.')],
    kicker='Five small steps most owners skip'))
I.save(P+'owner-chat', I.chat('From one banner to five mentions', [
    ('in', 'We sponsor a hockey team. Nobody online knows.'),
    ('out', 'Does the club list sponsors on its website?'),
    ('in', 'Yes, but they have our old name.'),
    ('out', 'Send them the right name and website.'),
    ('in', 'The community hall wants a spring clean too.'),
    ('out', 'Do it, then ask if the newsletter can say thanks.')],
    side_note=('What they did', ['Fixed the sponsor page', 'Cleaned the hall', 'Joined the chamber', 'Sent one tip to local news', 'Added a community page']),
    kicker='Invented company and conversation'))
print('images done')
