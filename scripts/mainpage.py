"""Main landing page: chimney & fireplace (wood-burning focus, gas too), made from the finished gas page.

Usage: python3 mainpage.py site/variant-src/index.html site/main-src/index.html

Same design, map, city personalization, reviews and offer structure as the gas page.
Only the words change: headline, problems, services, FAQ, titles. No preview bar and no
keyword-swap script on this page.

Offer (owner, Nov 20): only the basic visual inspection is free, for chimneys and fireplaces alike; diagnostics and repairs are priced in writing first.
Services named here are only ones the job mix shows (chimney, gas fireplace); owner Nov 30: never mention pellet stoves
plus what the gas page already says (conversions, inserts).
"""
import re, sys

src, out = sys.argv[1], sys.argv[2]
h = open(src, encoding='utf-8').read()

def rep(a, b, n=1):
    global h
    assert h.count(a) == n, (h.count(a), a[:90])
    h = h.replace(a, b)

def cut(pattern, flags=re.S):
    global h
    h, k = re.subn(pattern, '', h, count=1, flags=flags)
    assert k == 1, pattern[:60]

# ---------- no preview bar, no keyword swap ----------
cut(r'<div class="pv">.*?</label></div>\s*(?=<header class="top">)')
cut(r'<script>\(function\(\)\{\nvar V=\{\nrepair:.*?\}\)\(\);</script>\s*')

# ---------- head ----------
rep('<title>Titan Chimney &amp; Fireplace | Gas Fireplace Service &amp; Repair</title>',
    '<title>Titan Chimney &amp; Fireplace | Chimney Sweep, Inspection &amp; Fireplace Repair</title>')
rep('og:title" content="Titan Chimney &amp; Fireplace | Gas Fireplace Service &amp; Repair"',
    'og:title" content="Titan Chimney &amp; Fireplace | Chimney Sweep, Inspection &amp; Fireplace Repair"')
h, k = re.subn(r'<meta name="description" content="[^"]*">', '<meta name="description" content="Chimney sweeping, inspections, and repairs for wood-burning chimneys and fireplaces in the Seattle area. Free visual inspection. Call (425) 493-4140 to get on the schedule.">', h); assert k == 1
h, k = re.subn(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="Chimney sweeping, inspections, and fireplace repair in the Seattle area. Call (425) 493-4140.">', h); assert k == 1
h, k = re.subn(r'"description": "Gas fireplace repair,[^"]*"', '"description": "Chimney sweeping, inspections, and repairs for wood-burning chimneys and fireplaces in the Seattle area. Gas fireplace service too."', h); assert k == 1

# ---------- header + hero ----------
rep('<b>Titan Chimney &amp; Fireplace</b><small>Gas Fireplace Service &amp; Repair</small>',
    '<b>Titan Chimney &amp; Fireplace</b><small>Sweep · Inspection · Repair</small>')
rep('<p class="kicker">Seattle-Area Gas Fireplace Repair</p>', '<p class="kicker">Seattle-Area Chimney &amp; Fireplace Service</p>')
rep('var x="Gas Fireplace Repair in "+c;', 'var x="Chimney & Fireplace Service in "+c;')
rep('<span class="h1a">Gas Fireplace Won\'t Light?</span> <span class="h1b">Get It Working Again Without a Surprise Bill.</span>',
    '<span class="h1a">Chimney Problems?</span> <span class="h1b">Get It Swept, Inspected, and Fixed Without a Surprise Bill.</span>')
h, k = re.subn(r'<p class="lede">.*?</p>', '<p class="lede">One call books your visit. We sweep, inspect, and repair wood-burning chimneys and fireplaces. The visual inspection is free, and you get a written price before any repair. No pressure.</p>', h, flags=re.S); assert k == 1

# ---------- problems ----------
rep('<h2>What Is Your Fireplace Doing?</h2>', "<h2>What's Going On With Your Chimney or Fireplace?</h2>")
cut(r'\n?<p>The first cold, wet nights of the season are when fireplaces act up\. Tap the one that sounds like yours\.</p>')  # owner, Nov 30: not needed
PROBS = [
    ('cal',   "It hasn't been cleaned in years", "We can't remember the last time the chimney was swept."),
    ('cloud', 'Smoke comes back into the room', 'When we light a fire, smoke comes out the front.'),
    ('home',  'We just bought the house', 'Is the chimney and fireplace safe to use?'),
    ('alert', 'A smell from the fireplace', "A smoky or damp smell, even when it's not in use."),
    ('flame', 'We need help with a gas fireplace', "It won't light, or it hasn't been serviced in years."),
    ('search', "Something doesn't look right", 'Stains, cracks, or loose bricks we want checked.'),
]
a = h.index('<div class="probs">'); b = h.index('</div>\n</div>\n</section>', a)
one = re.search(r'<a class="prob".*?</a>', h[a:b], re.S).group(0)
assert '#i-off' in one and "It won't turn on" in one
cards = []
for ic, t, q in PROBS:
    c = one.replace('#i-off', '#i-' + ic).replace("It won't turn on", t).replace('I flip the switch and nothing happens.', q)
    assert c.count(t) == 1 and c.count(q) == 1
    cards.append(c)
h = h[:a] + '<div class="probs">\n' + '\n'.join(cards) + '\n' + h[b:]

# ---------- how it works ----------

rep('<p>Tell us what your fireplace is doing. We answer your questions right there on the phone.</p>',
    "<p>Tell us what's going on with your chimney or fireplace. We answer your questions right there on the phone.</p>")
cut(r'<div class="tip"><svg class="ico"><use href="#i-flame"/></svg><span><b>Helpful, not required:</b>[^<]*</span></div>\s*')  # owner, Nov 30: not needed

# ---------- band ----------
rep('<strong>Gas fireplace repair and service <span', '<strong>Chimney and fireplace service <span')

# ---------- services ----------
rep('<h2>Old, New, or Never Used. We Fix Gas Fireplaces.</h2>', '<h2>Wood-Burning Chimneys and Fireplaces Are What We Do.</h2>')
rep("<p>Gas fireplaces are our specialty, and we also take care of what they sit in: the chimney or vent pipe and the fireplace box around it. Repairs, yearly service, inserts, and wood-to-gas conversions. It all starts with a free visual inspection.</p>",
    '<p>Sweeping, inspections, and repairs for wood-burning chimneys and fireplaces. We service gas fireplaces too.</p>')
CARDS = [
    ('Gas Fireplace Repair',
     "Pilot lights, gas valves, and ignition parts like thermocouples and thermopiles. Fixed with original manufacturer parts whenever they're available.",
     'Call About Repair',
     'Chimney Sweep &amp; Cleaning',
     'We sweep the chimney from top to bottom and clear out soot and buildup. Floor protection goes down before we start.',
     'Call About a Sweep'),
    ('Service &amp; Cleaning',
     'Yearly tune-up. We clean the burner, pilot, logs, and glass, check the safety controls, and test everything before we leave.',
     'Call About Service',
     'Chimney Repair',
     'Crowns, flashing, brickwork, tuckpointing, dampers, caps, and more. We fix what the inspection finds, with a written price first.',
     'Call About a Repair'),
    ('Visual Inspection',
     'We look over your gas fireplace and tell you what we see, at no charge. If it needs testing or diagnostics, you get the price first.',
     'Book an Inspection',
     'Chimney Inspection',
     'We look over your chimney and fireplace and tell you what we see, at no charge. If it needs testing or repair, you get the price first.',
     'Book an Inspection'),
    ('Wood-to-Gas Conversion',
     'Turn a wood fireplace into push-button heat. We handle permits, plans, parts, and the full install as one company.',
     'Call About Conversion',
     'Wood Fireplace Service &amp; Repair',
     'Cleaning, a safety check, and repairs for wood-burning fireplaces, so you can light a fire without worrying about it.',
     'Call About Your Fireplace'),
    ('Gas Inserts &amp; Installs',
     'New gas fireplaces and inserts, venting, and gas line hookup. Installed to code, tested, and explained to you.',
     'Call About Installs',
     'Gas Fireplaces Too',
     "Have a gas fireplace that won't light or needs service? We repair and service those as well.",
     'Call About Gas Fireplaces'),
    ('Logs, Remotes &amp; Blowers',
     'Gas log sets, remotes, wall switches, thermostats, and blower fans, repaired or replaced.',
     'Call for a Price',
     'Wood-to-Gas Conversion',
     'Turn a wood fireplace into push-button heat. We handle permits, plans, parts, and the full install as one company.',
     'Call About Conversion'),
]
for t0, p0, b0, t1, p1, b1 in CARDS:
    old = '<h3>%s</h3><p>%s</p>' % (t0, p0)
    assert h.count(old) == 1, t0
    i = h.index(old); j = h.index('</article>', i)
    seg = h[i:j].replace(old, '<h3>%s</h3><p>%s</p>' % (t1, p1))
    assert seg.count('</svg>' + b0 + '</a>') == 1, b0
    seg = seg.replace('</svg>' + b0 + '</a>', '</svg>' + b1 + '</a>')
    h = h[:i] + seg + h[j:]

# ---------- crew slideshow: ONLY the owner's own chimney photos (Nov 29) ----------
# c01..c10 in scripts order; a photo is used only once its file is in site/variant-src/img.
import os
IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site', 'variant-src', 'img')
NEWC = [('c01', 'Two Titan technicians fitting a new chase cover on a chimney'),
        ('c02', 'Titan technician sealing a chimney crown on the roof'),
        ('c03', 'Chimney camera inspection set up at a fireplace'),
        ('c04', 'Titan technician installing a new chimney cap'),
        ('c05', 'Titan technician inspecting a wood fireplace with floor protection down'),
        ('c06', 'Titan technician sealing the pipe on a new metal chase cover'),
        ('c07', 'Titan technician applying a waterproofing treatment to a brick chimney'),
        ('c08', 'Titan technician photographing a brick chimney during an inspection'),
        ('c09', 'Titan technicians installing a chimney liner and cap'),
        ('c10', 'Titan crew replacing roof decking and flashing around a brick chimney'),
        ('c11', 'Titan Chimney & Fireplace technician talking with a homeowner beside the company van')]
from PIL import Image as _Im
have = [(n, alt) + _Im.open(os.path.join(IMG, n + '.jpg')).size for n, alt in NEWC if os.path.exists(os.path.join(IMG, n + '.jpg'))]
assert len(have) >= 5, have
figs = re.findall(r'<figure class="slide(?: is-on)?"><img src="img/w\d\d\.jpg"[^>]*></figure>', h)
assert len(figs) == 13
a = h.index(figs[0]); b = h.index(figs[-1]) + len(figs[-1])
h = h[:a] + '\n'.join('<figure class="slide%s"><img src="img/%s.jpg" alt="%s" width="%d" height="%d"></figure>' % (' is-on' if k == 0 else '', n, alt, w, ht) for k, (n, alt, w, ht) in enumerate(have)) + h[b:]
_e = h.rindex('</style>'); h = h[:_e] + '.slides-track{aspect-ratio:1200/670}' + h[_e:]  # frame = the wide photos' shape
# fixed 4:3 frame for every photo (owner, Nov 30: changing size looked sloppy). Photos show in full; leftover space is a soft blur of the same photo.

rep('</svg>Gas fireplace specialists</li>', '</svg>Chimney and wood fireplace specialists</li>')

# ---------- where we work + owner ----------
rep('<span data-city="Your {c} Gas Fireplace Team">Your Local Gas Fireplace Team</span>',
    '<span data-city="Your {c} Chimney &amp; Fireplace Team">Your Local Chimney &amp; Fireplace Team</span>')
rep('Our gas fireplace work covers pilots, valves, ignition, service, conversions, and new installs.</p>',
    'We sweep, inspect, and repair wood-burning chimneys and fireplaces, and we service gas fireplaces too.</p>')
rep("If your fireplace is fine, we tell you it's fine. And if something", "If everything is fine, we tell you it's fine. And if something")

# ---------- FAQ ----------
rep('we look over your fireplace and tell you what we see.', 'we look over your chimney and fireplace and tell you what we see.')
rep('asks a few questions about your fireplace, and books', 'asks a few questions about your chimney or fireplace, and books')
NEWQ = ('<details><summary>How often should a chimney be cleaned?</summary><p>The national fire safety standard (NFPA 211) says chimneys, fireplaces, and vents should be inspected at least once a year and cleaned when needed. <strong>If you burn wood often, have it checked before each season.</strong></p></details>\n'
    '<details><summary>What is creosote, and why does it matter?</summary><p>Creosote is the black, tar-like buildup that wood smoke leaves inside a chimney. It can catch fire, which is why chimneys need regular sweeping.</p></details>\n'
    '<details><summary>Why does smoke come back into the room?</summary><p>The most common causes are a dirty or blocked chimney, a damper that is closed or stuck, or a draft problem. <strong>We\'ll find the cause when we come out.</strong></p></details>\n'
    '<details><summary>Water is getting in around my chimney. Can you fix it?</summary><p>Yes. Leaks usually come from the crown, the flashing, the cap, or the brickwork. We find where the water gets in and give you a written price to fix it.</p></details>\n'
    '<details><summary>Will the cleaning make a mess?</summary><p>No. Floor protection goes down before we start, and we leave the area cleaner than we found it.</p></details>\n'
    '<details><summary>Do you work on gas fireplaces too?</summary><p>Yes. We repair and service gas fireplaces and check their vents.</p></details>\n')
# gas-only questions from the gas page come out; the new wood questions go in their place
for q in ('Do you work on condo and townhome fireplaces?', "Why won't my gas fireplace pilot stay lit?", 'Is a smell normal the first time we turn it on in the fall?'):
    k = h.count('<details><summary>%s</summary>' % q); assert k == 1, q
    a = h.index('<details><summary>%s</summary>' % q); b = h.index('</details>', a) + len('</details>')
    h = h[:a] + (NEWQ if q.startswith('Why') else '') + h[b:].lstrip('\n') if q.startswith('Why') else h[:a] + h[b:].lstrip('\n')

# gas-only pieces that stay on the gas page: the gas brand strip and the 'I smell gas' question
# the gas brand strip becomes the list of chimney repairs (owner's list, Nov 20)
cut(r'<details><summary>I smell gas\. What should I do\?</summary>.*?</details>\s*')

rep('<span class="eyebrow">Gas Fireplace Service</span>', '<span class="eyebrow">Chimney &amp; Fireplace Service</span>')

# ---------- "Our Work" section (owner, Nov 30): before & after photos + a compact list of services to call about ----------
# Replaces the 6 big service cards and the repair strip, which repeated the problem cards.
# Before/after pairs come from scripts/beforeafter.json (files in site/variant-src/img/); with none listed, the gallery is left out.
import json as _json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import baviews
_BA = baviews.pairs('pairs', IMG)
SVC = [('Chimney sweep &amp; cleaning', 'Soot and creosote cleaned out, floor protected', 'wrench'),
       ('Chimney inspection', 'Free visual inspection, written price for anything more', 'search'),
       ('Chimney repair', 'Crowns, flashing, brickwork, tuckpointing', 'shield'),
       ('Brickwork &amp; tuckpointing', 'Loose bricks and worn mortar joints repaired', 'building'),  # 10th tile, owner Dec 1 (even rows)
       ('Waterproofing', 'Stops water from soaking into the brick', 'cloud'),
       ('Caps, chase covers &amp; storm collars', 'Keeps rain, birds, and debris out', 'home'),
       ('Dampers &amp; pipe replacement', 'Damper installation and new chimney pipe', 'gear'),
       ('Wood fireplace service &amp; repair', 'Cleaning, safety check, and repairs', 'flame'),
       ('New installations &amp; wood-to-gas', 'Permits, plans, parts, and the full install', 'box'),
       ('Gas fireplaces too', "Won't light, pilot goes out, or needs service", 'spark')]
_ba_html = baviews.html(_BA) if _BA else ''
_svc_html = '<div class="svl">' + ('<h3>Services we do</h3>' if _BA else '') + '<div class="svl-grid">' + ''.join(
    '<a class="svl-i" href="tel:+14254934140"><span class="svl-ic"><svg class="ico"><use href="#i-%s"/></svg></span><span><b>%s</b><small>%s</small></span><svg class="ico svl-ph"><use href="#i-phone"/></svg></a>' % (ic, t, d)
    for t, d, ic in SVC) + '</div><p class="svl-more">Don\'t see it? <a href="tel:+14254934140">Call (425) 493-4140</a> and ask.</p></div>'
i = h.index('<h2>Wood-Burning Chimneys and Fireplaces Are What We Do.</h2>'); a0 = h.rfind('<section', 0, i); b0 = h.index('</section>', i) + len('</section>')
h = h[:a0] + ('<section class="sec svc2" id="work">\n<div class="wrap">\n<div class="sec-head"><h2>%s</h2><p>%s</p></div>\n%s\n%s\n</div>\n</section>'
              % ('Our Work' if _BA else 'Services We Do', 'Real jobs from our crew, before and after.' if _BA else 'Tap any service to call us about it.', _ba_html, _svc_html)) + h[b0:]
_e = h.rindex('</style>'); h = h[:_e] + """
.svc2 .sec-head{margin-bottom:22px}""" + baviews.CSS + """
.ba-frame{position:relative;aspect-ratio:var(--r);border-radius:14px;overflow:hidden;background:#0c1528;--p:50%;box-shadow:0 22px 44px -30px rgba(29,49,87,.55)}
.ba-frame img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block}
.ba-before{position:absolute;inset:0;clip-path:inset(0 calc(100% - var(--p)) 0 0)}
.ba-frame::after{content:"";position:absolute;top:0;bottom:0;left:var(--p);width:3px;margin-left:-1.5px;background:#fff;box-shadow:0 0 6px rgba(0,0,0,.4);pointer-events:none}
.ba-tag{position:absolute;top:10px;font:700 .72rem/1 var(--body);letter-spacing:.06em;text-transform:uppercase;color:#fff;background:rgba(16,28,51,.7);padding:6px 9px;border-radius:6px;pointer-events:none}
.bav{max-width:440px;margin:0 auto 38px}
.bav-tabs{display:flex;flex-wrap:wrap;justify-content:center;gap:8px;margin-bottom:14px}
.bav-tab{border:1px solid var(--line);background:#fff;color:var(--navy);border-radius:999px;padding:9px 14px;font:600 .88rem/1 var(--body);cursor:pointer}
.bav-tab.on{background:var(--navy);border-color:var(--navy);color:#fff}
.bav-pair{margin:0}.bav-pair[hidden]{display:none}
.ba-frame{touch-action:pan-y;user-select:none;cursor:ew-resize}
.ba-knob{position:absolute;top:50%;left:var(--p);width:42px;height:42px;margin:-21px 0 0 -21px;border-radius:50%;background:#fff;box-shadow:0 2px 10px rgba(0,0,0,.35);display:grid;place-items:center;z-index:2}
.ba-knob:focus-visible{outline:3px solid var(--orange)}
.bav-hint{margin:10px 0 0;text-align:center;font-size:.85rem;color:var(--muted)}
.ba-tb{left:10px}.ba-ta{right:10px;background:rgba(255,122,28,.9)}
.svl h3{margin:0 0 14px;font:700 1.2rem/1.2 var(--display);color:var(--navy);text-align:center}
.svl-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
.svl-i{display:flex;align-items:center;gap:12px;padding:13px 14px;border:1px solid var(--line);border-radius:12px;background:#fff;text-decoration:none;color:var(--text);transition:border-color .15s,box-shadow .15s}
.svl-i:hover{border-color:var(--orange);box-shadow:0 10px 22px -16px rgba(29,49,87,.45)}
.svl-i>span:nth-child(2){flex:1;min-width:0}
.svl-i b{display:block;font:700 .98rem/1.25 var(--display);color:var(--navy)}
.svl-i small{display:block;margin-top:2px;font-size:.82rem;line-height:1.35;color:var(--muted)}
.svl-ic{width:36px;height:36px;flex:none;border-radius:10px;background:#fff1e6;color:var(--orange);display:grid;place-items:center}.svl-ic .ico{width:19px;height:19px}
.svl-ph{width:18px;height:18px;flex:none;color:var(--orange)}
.svl-more{margin:16px 0 0;text-align:center;font-size:.95rem;color:var(--muted)}.svl-more a{color:var(--navy);font-weight:700}
@media (max-width:860px){.svl-grid{grid-template-columns:1fr 1fr}}
@media (max-width:640px){.svl-grid{grid-template-columns:1fr}}
""" + h[_e:]
if _BA:
    rep('</body>', """<script>
</script>
</body>""")

# ---------- FAQ: only the most relevant (owner, Nov 30) ----------
for _q in ('How do I get scheduled?', 'Are you really a local company?', 'Who should be home for the visit?',
           'What is creosote, and why does it matter?', 'Will the cleaning make a mess?',
           'Is my old fireplace worth fixing?', 'Can you convert my wood fireplace to gas?'):
    h, _k = re.subn(r'<details><summary>%s</summary>.*?</details>\s*' % re.escape(_q), '', h, count=1, flags=re.S)
    assert _k == 1, _q

# ---------- footer ----------
rep('<div class="fname">Titan Chimney &amp; Fireplace<br>Gas Fireplace Service &amp; Repair</div>',
    '<div class="fname">Titan Chimney &amp; Fireplace<br>Sweep · Inspection · Repair</div>')
rep('Gas fireplace inspection, repair, service, and conversions.</p>',
    'Sweeping, inspections, and repairs for wood-burning chimneys and fireplaces.</p>')

# booking service order on this page (owner, Dec 1): sweep, repair, wood inspection, gas inspection
_m = re.search(r'(<div class="bk-svcs">)(.*?)(</div></div>\s*<div class="bk-panel" data-step="1">)', h, re.S)
_btn = dict(re.findall(r'(<button type="button" class="bk-svc" data-v="([^"]*)".*?</button>)', _m.group(2), re.S)[i][::-1] for i in range(4))
assert len(_btn) == 4, _btn.keys()
h = h[:_m.start(2)] + ''.join(_btn[k] for k in ('Chimney sweep', 'Chimney repair', 'Wood fireplace inspection', 'Gas fireplace inspection')) + h[_m.end(2):]

sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__))); import dropsections
h = dropsections.drop(h)  # owner + map sections removed (owner, Dec 1)
import heroslim
h = heroslim.slim(h, 'Seattle-Area Chimney &amp; Fireplace Service', 'Seattle-Area Chimney Service', 'Chimney & Fireplace Service in ', 'Chimney Service in ',
                  'Swept, Inspected, and Fixed. No Surprise Bill.', 'Free visual inspection. Written price first.')
# headline names the services and the visitor's city (owner, Dec 1): "Chimney Inspection, Sweep & Repair in Kent".
# The city now lives in the headline, so the kicker line above it is dropped (it would say the same thing twice).
h, _k = re.subn(r'<p class="kicker">[^<]*</p>', '', h, count=1); assert _k == 1
h, _k = re.subn(r'<span class="h1a">[^<]*</span> <span class="h1b">[^<]*</span>',
                '<span class="h1a">Chimney Inspection, Sweep &amp; Repair <span class="h1city">in the Seattle Area</span></span> '
                '<span class="h1b">Done Right by a Local Crew. No Surprise Bill.</span>', h, count=1); assert _k == 1
_a = 'var e=document.querySelector(".hero .kicker");if(e)e.textContent=x;'
assert h.count(_a) == 1
h = h.replace(_a, _a + 'var g=document.querySelector(".hero .h1city");if(g){g.textContent="in "+c;if(c.length>12)document.querySelector(".hero").classList.add("longcity");}')
h = h.replace('var x="Chimney Service in "+c', 'var x="Chimney Inspection, Sweep & Repair in "+c')
_e = h.rindex('</style>'); h = h[:_e] + '.hero .h1city{white-space:nowrap}@media (max-width:640px){html[data-font] .hero .h1a{font-size:clamp(1.6rem,7.5vw,2.15rem);line-height:1.04}html[data-font] .hero.longcity .h1a{font-size:clamp(1.4rem,6.5vw,1.85rem)}}' + h[_e:]
import conv
h = conv.apply(h, ['Firebox', 'Damper', 'Flue opening', 'Chimney crown', 'Chimney cap', 'Flashing', 'Brick &amp; mortar', 'Chase cover', 'Water &amp; soot signs'], 'Using your fireplace this season? Have it checked before the first fire.')
assert 'Gas Fireplace Service &amp; Repair' not in h
import ux2
open(__import__('os').path.join(__import__('os').path.dirname(sys.argv[1]), 'main-pre-reorder.html'), 'w', encoding='utf-8').write(h)  # roofing draft is built from this (before the Dec 1 Titan-only changes)
h = ux2.apply(h, 'img/c11.jpg')  # van photo as the hero background (owner, Dec 1)
h = ux2.reorder(h)
h = ux2.cards(h)
open(out, 'w', encoding='utf-8').write(h)
print('main page: %d bytes' % len(h))
