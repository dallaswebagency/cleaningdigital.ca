# Infographics for this post. Run from repo root: python3 _blog-tools/posts/<slug>.images.py
import sys; sys.path.insert(0, '_blog-tools'); import illus as I
P = 'assets/blog/apple-vs-google-'
def _side(name, tag, lines, dark=False):
    li = ''.join(f'<p style="margin-top:14px;font-size:24px;font-weight:600;{"color:#F3DADF" if dark else "color:#1F1416"}">{x}</p>' for x in lines)
    return f'<div class="card{" dark" if dark else ""}" style="padding:34px 36px"><span class="pill">{tag}</span><h3 style="margin-top:18px;font-size:34px">{name}</h3>{li}</div>'
I.save(P+'cover', '<div class="wrap" style="display:flex;align-items:center;gap:70px"><div style="flex:1"><div class="k">For Canadian cleaning companies</div>'
    '<h1 style="margin-top:20px">Apple Maps vs Google Business Profile</h1><p style="margin-top:26px;font-size:28px">Which listing should you set up first?</p></div>'
    '<div style="width:620px;display:grid;gap:26px">' + _side('Google Business Profile', 'Start here', ['Works for home-based cleaners', 'Hide your address, list your areas'], True)
    + _side('Apple Maps', 'Add next, if you qualify', ['Needs a place customers can visit', 'Shows in Maps, Siri and Spotlight']) + '</div></div>')
I.save(P+'compare', I.compare('Google and Apple have different rules', ['', 'Google Business Profile', 'Apple Maps'], [
    ['Home-based company', '+Yes, address can be hidden', '-Residential addresses ruled out'],
    ['Service area only', '+Yes, list your areas', '-Mobile businesses ruled out'],
    ['Office customers can visit', '+Yes', '+Yes'],
    ['Cost of a basic listing', '+Free', '+Free']], kicker='Who gets on the map'))
I.save(P+'steps', I.steps('Which listing comes first?', [
    ('Google', 'Complete your profile fully.'),
    ('Address', 'Can customers visit you?'),
    ('Search', 'Look for an old Apple pin.'),
    ('Claim', 'Set up Apple if you qualify.'),
    ('Match', 'Same details everywhere.')], kicker='A simple order to follow'))
I.save(P+'match', I.checklist('Match these on Google and Apple', [
    ('Business name', 'The name on your sign and website.'),
    ('Phone number', 'One main number that gets answered.'),
    ('Hours', 'Include Canadian holidays.'),
    ('Website', 'The same link on both listings.')], kicker='Four details to check after any change'))
