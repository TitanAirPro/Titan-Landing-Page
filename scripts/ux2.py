"""Owner, Dec 1 (from the ServiceTitan article): both Titan pages.
- "Our Work" (before/after + services) moves up to right after the reviews
- the bottom call bar on phones shows "4.9 stars, 849 reviews"
- two "We never..." lines removed (push to decide, mess)
- hero_img: a different hero background photo (chimney page: the Titan van, c11)"""
import re


def apply(h, hero_img=None):
    # move #work right after #reviews
    a = h.index('<section class="sec svc2" id="work">'); b = h.index('</section>', a) + len('</section>')
    work = h[a:b]; h = h[:a] + h[b:].lstrip('\n')
    r = h.index('<section class="sec revsec" id="reviews">'); e = h.index('</section>', r) + len('</section>')
    h = h[:e] + '\n' + work + h[e:]
    # review line in the phone call bar
    o = '<div class="mbar">\n'
    assert h.count(o) == 1
    h = h.replace(o, o + '<p class="mbar-rate"><span class="mr-a" aria-label="Rated 4.9 out of 5 from 849 reviews"><span class="mr-st" aria-hidden="true">★★★★★</span> <b>4.9</b> · 849 reviews</span>'
                  '<span class="mr-b"><span class="mr-sn" aria-hidden="true">❄</span> Winter hours: open till <b>10:30 PM</b>, Sun–Fri</span></p>\n')
    # owner, Dec 1: the winter-hours line also rotates in the sticky call bar on phones (seen while scrolling)
    _b = h.rindex('</body>')
    h = h[:_b] + '<script>(function(){var r=document.querySelector(".mbar-rate");if(!r||(window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches))return;setInterval(function(){r.classList.toggle("alt")},4000);})();</script>\n' + h[_b:]
    _e = h.rindex('</style>')
    h = h[:_e] + '.mbar-rate{position:relative;height:1em;margin:-2px 0 6px;text-align:center;font:600 .8rem/1 var(--body);color:var(--muted);overflow:hidden}.mbar-rate>span{position:absolute;left:0;right:0;top:0;white-space:nowrap;transition:opacity .5s ease,transform .5s ease}.mbar-rate .mr-b{opacity:0;transform:translateY(6px)}.mbar-rate.alt .mr-a{opacity:0;transform:translateY(-6px)}.mbar-rate.alt .mr-b{opacity:1;transform:none}.mr-st{color:#f5a623;letter-spacing:.06em}.mr-sn{color:#3b8fd9}.mbar-rate b{color:var(--navy)}\n' + h[_e:]
    # owner, Dec 1: two 'We never...' lines not needed
    for t in ("We never push you to decide.", "We never leave a mess. That's our No-Mess Guarantee."):
        h, k = re.subn(r'<li><span class="x">✕</span><div><strong>%s</strong>.*?</li>\n?' % re.escape(t), '', h, count=1, flags=re.S); assert k == 1, t
    # owner, Dec 1: reviews take less room on phones (same look: navy band, white card, orange quote badge)
    _e = h.rindex('</style>')
    h = h[:_e] + """@media (max-width:640px){
html .revsec{padding-top:34px!important;padding-bottom:34px}
html .revsec .sec-head{margin-bottom:6px;gap:4px}
html .revsec .sec-head h2{font-size:1.55rem}
html .rv-score{gap:8px;font-size:.88rem}
html .rv-score b{font-size:1.6rem}
html .rv-stars{font-size:1rem}
html .revsec .rsl{padding-top:20px}
html .revsec .rcard{padding:24px 18px 16px;gap:10px;border-radius:16px}
html .revsec .rcard::before{top:-16px;width:34px;height:34px;margin-left:-17px;background-size:16px}
html .revsec .rcard .stars{font-size:.95rem;letter-spacing:.12em}
html .revsec .rcard blockquote{font-size:1rem;line-height:1.42}
html .revsec .who{flex-direction:row;justify-content:center;align-items:center;gap:10px;min-height:0;padding-top:12px;border-top:1px solid #eef0f4;text-align:left}
html .revsec .who>div{gap:1px}
html .revsec .av-img{width:42px;height:42px;box-shadow:0 0 0 2px #fff,0 0 0 4px rgba(255,122,28,.55)}
html .revsec .who b{font-size:.95rem}
html .revsec .who small{font-size:.78rem}
html .revsec .rsl-dots{margin-top:12px}
html .revsec .rcard blockquote{display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:5;overflow:hidden;align-self:center}
html .revsec .rcard.open blockquote{display:block;-webkit-line-clamp:unset}
.rv-more{display:block;margin:-4px auto 0;padding:4px 8px;border:0;background:none;font:700 .85rem/1 var(--body);color:var(--orange-dark);cursor:pointer}
}
@media (min-width:641px){.rv-more{display:none}}
""" + h[_e:]
    # long reviews on phones: first 5 lines, "Read full review" shows the rest (the words are never changed)
    _b = h.rindex('</body>')
    h = h[:_b] + """<script>(function(){
if(!matchMedia('(max-width:640px)').matches)return;var r=document.querySelector('.rsl');if(!r)return;
[].forEach.call(r.querySelectorAll('.rcard'),function(c){var q=c.querySelector('blockquote');
var sl=c.closest('.rsl-slide'),was=sl.classList.contains('is-on');sl.style.visibility='visible';var long=q.scrollHeight>q.clientHeight+2;sl.style.visibility='';if(!long)return;
var b=document.createElement('button');b.type='button';b.className='rv-more';b.textContent='Read full review';q.after(b);
b.onclick=function(){var o=c.classList.toggle('open');b.textContent=o?'Show less':'Read full review';if(o)r.dispatchEvent(new Event('mouseenter'));};
new MutationObserver(function(){if(!sl.classList.contains('is-on')&&c.classList.contains('open')){c.classList.remove('open');b.textContent='Read full review';}}).observe(sl,{attributes:true,attributeFilter:['class']});});
})();</script>
""" + h[_b:]
    # owner, Dec 1: the "What We Check on Your Visit" box is not wanted (both pages)
    h, k = re.subn(r'<div class="wwc">.*?</div><p class="wwc-badge">.*?</p></div>\s*', '', h, count=1, flags=re.S); assert k == 1
    # owner, Dec 1: the crew photos + "Local Technicians in Your Home" go where that box was: right after the steps (#call)
    a = h.index('<section class="split">'); b = h.index('</section>', a) + len('</section>')
    split = h[a:b]; h = h[:a] + h[b:].lstrip('\n')
    c = h.index('<section class="sec cream" id="call">'); e = h.index('</section>', c) + len('</section>')
    h = h[:e] + '\n' + split + h[e:]
    # owner, Dec 1: the iPhone's own video buttons stayed stuck on the video after "Tap for sound".
    # No native controls: tap the video to pause/play (a short icon shows), thin progress line, "Watch again" at the end.
    o = "v.muted=false;v.currentTime=0;v.loop=false;v.controls=true;v.play().catch(function(){});b.classList.add('off');"
    assert h.count(o) == 1
    h = h.replace(o, "v.muted=false;v.currentTime=0;v.loop=false;v.play().catch(function(){});b.classList.add('off');v.parentNode.classList.add('live');")
    o = '<span>Tap for sound</span></button>'
    assert h.count(o) == 1
    h = h.replace(o, o + '<span class="vflash" aria-hidden="true"></span><span class="vbar" aria-hidden="true"><i></i></span>')
    _e = h.rindex('</style>')
    h = h[:_e] + """.vframe video{cursor:pointer}
.vflash{position:absolute;left:50%;top:50%;width:64px;height:64px;margin:-32px 0 0 -32px;border-radius:50%;background:rgba(16,28,51,.6) center/26px no-repeat;opacity:0;pointer-events:none;transition:opacity .35s}
.vflash.show,.vframe.live.paused .vflash{opacity:1}
.vframe.paused .vflash{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath fill='%23fff' d='M8 5v14l11-7z'/%3E%3C/svg%3E")}
.vframe:not(.paused) .vflash{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath fill='%23fff' d='M6 5h4v14H6zM14 5h4v14h-4z'/%3E%3C/svg%3E")}
.vbar{position:absolute;left:0;right:0;bottom:0;height:4px;background:rgba(255,255,255,.25);opacity:0;transition:opacity .3s;pointer-events:none}
.vbar i{display:block;height:100%;width:0;background:var(--orange)}
.vframe.live .vbar{opacity:1}
""" + h[_e:]
    _b = h.rindex('</body>')
    h = h[:_b] + """<script>(function(){
var v=document.querySelector('.tvid'),b=document.querySelector('.vsound');if(!v||!b)return;var f=v.parentNode,fl=f.querySelector('.vflash'),bar=f.querySelector('.vbar i'),t=0;
v.removeAttribute('controls');
function flash(){fl.classList.add('show');clearTimeout(t);t=setTimeout(function(){fl.classList.remove('show');},650);}
v.addEventListener('click',function(){if(!f.classList.contains('live')){b.click();return;}if(v.paused){v.play().catch(function(){});}else{v.pause();}flash();});
v.addEventListener('pause',function(){if(f.classList.contains('live'))f.classList.add('paused');});
v.addEventListener('play',function(){f.classList.remove('paused');});
v.addEventListener('timeupdate',function(){if(v.duration)bar.style.width=(100*v.currentTime/v.duration)+'%';});
v.addEventListener('ended',function(){f.classList.remove('live','paused');bar.style.width='0';b.querySelector('span').textContent='Watch again';b.classList.remove('off');});
})();</script>
""" + h[_b:]
    # owner, Dec 1: steps section shorter and punchier (people don't read long lines); less gap above it on phones
    h, k = re.subn(r'(<h2>Here\'s Exactly What Happens When You Call\.</h2>)\n<p>[^<]*</p>', r'\1', h, count=1); assert k == 1
    _what = 'your gas fireplace and its vent' if 'Gas Fireplace Service &amp; Repair' in h[:h.index('</header>')] else 'your fireplace and chimney'
    h, k = re.subn(r'<ol class="plan-steps">.*?</ol>', lambda m: '<ol class="plan-steps">'
                   '<li><div><h3>You call</h3><p>A real local person answers. <b>Not a call center.</b></p></div></li>'
                   '<li><div><h3>We book your visit</h3><p>We go over your situation, match you with the right technician, and set a day and time.</p></div></li>'
                   '<li><div><h3>Inspection time</h3><p>Our specialist checks %s, then gives you everything you need to make a smart decision.</p></div></li>'
                   '</ol>' % _what, h, count=1, flags=re.S); assert k == 1
    h, k = re.subn(r'<span><b>Make the visit count:</b>[^<]*</span>',
                   '<span><b>Tip:</b> if someone else helps decide, have them there. You&rsquo;ll get every answer in one visit.</span>', h, count=1); assert k == 1
    _e = h.rindex('</style>')
    h = h[:_e] + """@media (max-width:640px){
html #work{padding-bottom:18px}
html #call{padding-top:34px}
html #call .sec-head{margin-bottom:16px}
html .plan{gap:20px}
html .plan-steps{gap:8px}
html .plan-steps li{padding:11px 14px;grid-template-columns:32px 1fr;gap:12px;align-items:center}
html .plan-steps li::before{width:32px;height:32px;font-size:1rem}
html .plan-steps h3{font-size:1.05rem;margin-bottom:1px}
html .plan-steps p{font-size:.88rem;line-height:1.35}
html .plan-steps p b{color:var(--navy)}
}
""" + h[_e:]
    # owner, Dec 1: FAQ. No "Do you come to my area?" (the page already shows the visitor's own city).
    h, k = re.subn(r'<details><summary>Do you come to my area\?</summary>.*?</details>\s*', '', h, count=1, flags=re.S); assert k == 1
    if 'Why does smoke come back into the room?' in h:   # chimney page
        o = "<strong>We'll find the cause when we come out.</strong>"
        i = h.index('Why does smoke come back into the room?'); j = h.index(o, i)
        h = h[:j] + "<strong>We'll do our best to find the exact cause when we come to your house.</strong>" + h[j + len(o):]
        o = '<details><summary>How often should a chimney be cleaned?</summary>'
        assert h.count(o) == 1
        h = h.replace(o, '<details><summary>Do you repair chimneys and fireplaces?</summary><p><strong>Absolutely.</strong> Fixing, repairing, rebuilding, touching up, '
                      'maintaining, and preventing problems: we do everything chimney, from the bottom up. We have our own scaffolding, we\'re licensed, bonded, and insured, '
                      'and our crew is trained and experienced. Whatever you need, you get a fair price and clean, professional work.</p></details>\n' + o)
    # small winter-hours line at the very top (owner: explains why we answer so late)
    o = '<header class="top">'
    assert h.count(o) == 1
    h = h.replace(o, '<div class="winter-bar"><span aria-hidden="true">❄</span> <b class="wb-l">Winter hours: we answer until 10:30 PM, Sunday to Friday, for urgent fireplace and chimney calls.</b><b class="wb-s">Winter hours: open till 10:30 PM, Sun–Fri, for urgent calls</b></div>\n' + o)
    _e = h.rindex('</style>')
    h = h[:_e] + ".winter-bar{background:var(--navy-deep);color:#e6ebf4;text-align:center;font:600 .8rem/1.35 var(--body);padding:7px 14px}.winter-bar span{color:#9fd3ff;margin-right:4px}\n.winter-bar b{font-weight:600}.wb-s{display:none}@media (max-width:340px){.winter-bar{font-size:.62rem}html .hero-cta .btn-big .l1{font-size:1.2rem}html .hero .btn-book{padding-left:8px;padding-right:8px}html .hero>.wrap,html .hero-copy{min-width:0;max-width:100%}}@media (max-width:640px){.winter-bar{font-size:.72rem;padding:5px 8px;white-space:nowrap;overflow:hidden}.wb-l{display:none}.wb-s{display:inline}}\n" + h[_e:]
    # owner, Dec 1: no "60 cities" talk; the footer names the visitor's city and its neighbors
    o = '<p data-city="{c} and nearby {n}, plus the rest of our 60 cities in Snohomish, King, and Pierce counties">60 cities in Snohomish, King, and Pierce counties'
    assert h.count(o) == 1
    h = h.replace(o, '<p data-city="{c} and nearby {n}">Snohomish, King, and Pierce counties')
    # owner, Dec 1: "extensive" - only the basic visual look is free
    o = 'Diagnostics, testing, and repairs cost money, and you get the price in writing first.'
    assert h.count(o) == 1
    h = h.replace(o, 'Extensive diagnostics and inspections, testing, and repairs cost money, and you get the price in writing first.')
    # owner, Dec 1: the nearby list ends with "and more" ("Kent and nearby Des Moines, Auburn, SeaTac, Federal Way, and more")
    o = 'n=r[1].slice(0,-1).join(", ")+", and "+r[1][r[1].length-1]'
    assert h.count(o) == 1
    h = h.replace(o, 'n=r[1].join(", ")+", and more"')
    if hero_img:
        assert h.count('img/tech-fireplace.jpg') == 4
        h = h.replace('<link rel="preload" as="image" href="img/tech-fireplace.jpg"', '<link rel="preload" as="image" href="%s"' % hero_img)
        h, k = re.subn(r'url\("img/tech-fireplace\.jpg"\)', 'url("%s")' % hero_img, h); assert k == 2
    return h


def reorder(h):
    """Owner, Dec 1: section order on both pages. Problem cards removed; the services list gets its own
    section near the end (kept for search relevance); the before/after photos stay as "Our Work".
    top, video, reviews, Our Work, steps, Book Online, price, crew, [amber band + Sound scene], questions,
    [mural], services, [lighthouse scene], final call"""
    def span(start):
        a = h.index(start); return a, h.index('</section>', a) + len('</section>')
    S = {}
    for k, v in (('problems', '<section class="sec" id="problems">'), ('video', '<section class="sec vid" id="video">'),
                 ('reviews', '<section class="sec revsec" id="reviews">'), ('work', '<section class="sec svc2" id="work">'),
                 ('call', '<section class="sec cream" id="call">'), ('book', '<section class="sec book" id="book">'),
                 ('crew', '<section class="split">'), ('price', '<section class="sec deep" id="price">')):
        S[k] = span(v)
    i = h.index('<h2>Questions People Ask Before They Call</h2>'); S['faq'] = (h.rfind('<section', 0, i), h.index('</section>', i) + len('</section>'))
    sec = {k: h[a:b] for k, (a, b) in S.items()}
    top_end = h.index('</div>', h.index('<div class="signwrap">')) + len('</div>')
    assert h.index('<section class="sec" id="problems">') == h.index('<section', top_end)
    band = h[h.index('<div class="band">'):S['price'][0]]
    mural = h[S['price'][1]:S['faq'][0]]
    final = h.index('<section class="sec final">')
    night = h[S['faq'][1]:final]
    assert 'pnw-sound' in band and 'wa-mural' in mural and 'pnw-night' in night
    assert band.count('<section') == mural.count('<section') == night.count('<section') == 0
    # split Our Work: photos stay; the tap-to-call list (+ gas brands) becomes "Services We Do"
    w = sec['work']
    svl = re.search(r'<div class="svl">.*?</p></div>', w, re.S).group(0)
    brands = re.search(r'<div class="brands">.*?</p></div>', w, re.S)
    w = w.replace(svl, '')
    if brands: w = w.replace(brands.group(0), '')
    sec['work'] = w
    svc = ('<section class="sec svc2" id="services">\n<div class="wrap">\n<div class="sec-head"><h2>Services We Do</h2><p>Tap any service to call us about it.</p></div>\n'
           + svl.replace('<h3>Services we do</h3>', '') + '\n' + (brands.group(0) if brands else '') + '\n</div>\n</section>')
    # owner, Dec 1: the price promise goes right under Book Online
    mid = '\n'.join([sec['video'], sec['reviews'], sec['work'], sec['call'], sec['book'], sec['price'], sec['crew'], band.strip(),
                     sec['faq'], mural.strip(), svc, night.strip()])
    return h[:top_end] + '\n' + mid + '\n' + h[final:]


# owner, Dec 1: before/after jobs become service cards (like the competitor's, but short):
# job name, photos, 3 short points, Call + Book buttons. Points are written plainly in Titan's words.
POINTS = {
    'Chimney sweep': ('Smoke or a smoky smell in the room', 'Soot or black flakes in the firebox', 'No cleaning in the last year'),
    'Chimney restoration': ('Bricks crumbling, cracked, or stained', 'Worn-out mortar between the bricks', 'Old crown and flashing letting water in'),
    'Crown rebuild': ('Cracks or crumbling on top of the chimney', 'Moss growing on top of the chimney', 'Water stains near the fireplace'),
    'Chase cover replacement': ('Rust spots on top of the chimney cover', 'Water dripping into the firebox', 'Cover sagging or holding water'),
    'Flashing replacement': ('Water stains on the ceiling near the chimney', 'Damp smell after rain', 'Flashing that is lifted, rusted, or loose'),
    'Wood-to-gas conversion': ('Fire at the flip of a switch', 'No more wood, smoke, or ash', 'Permits, plans, parts, and the full install'),
    'Gas log set cleaning &amp; repair': ('Soot on the logs or glass', 'Weak or uneven flames', 'Logs cracked, broken, or out of place'),
    'Gas fireplace cleaning &amp; repair': ("Won't light, or the pilot goes out", 'Cloudy or dirty glass', "Clicks but won't light"),
}
CHECK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.2 4.2L19 7" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def cards(h):
    def one(m):
        fig = m.group(0)
        cap = re.search(r'<figcaption>(.*?)</figcaption>', fig).group(1)
        pts = POINTS[cap]
        pair = re.search(r'<div class="bas-pair".*?</div></div>', fig, re.S).group(0)
        return ('<article class="bas-job svcard"><h3>%s</h3>%s<ul class="sv-pts">%s</ul>'
                '<div class="sv-btns"><a class="btn btn-call" href="tel:+14254934140"><svg class="ico"><use href="#i-phone"/></svg>Call Now</a>'
                '<a class="btn sv-book" href="#book">Book Online</a></div></article>'
                % (cap, pair, ''.join('<li>%s%s</li>' % (CHECK, p) for p in pts)))
    h, k = re.subn(r'<figure class="bas-job">.*?</figure>', one, h, flags=re.S)
    assert k >= 3, k
    _e = h.rindex('</style>')
    h = h[:_e] + """
.svcard{background:#fff;border:1px solid var(--line);border-radius:16px;padding:16px;box-shadow:0 18px 36px -28px rgba(29,49,87,.45)}
.svcard h3{margin:0 0 12px;font:700 1.25rem/1.2 var(--display);color:var(--navy)}
.sv-pts{list-style:none;margin:14px 0 0;padding:0;display:grid;gap:7px}
.sv-pts li{display:flex;gap:9px;align-items:flex-start;font:500 .95rem/1.35 var(--body);color:var(--text)}
.sv-pts svg{width:18px;height:18px;flex:none;margin-top:1px;color:var(--orange)}
.sv-btns{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:16px;padding-top:14px;border-top:1px solid var(--line)}
.sv-btns .btn{justify-content:center;padding:12px 10px;font-size:.98rem;width:100%;box-sizing:border-box}
.sv-btns .btn .ico{width:18px;height:18px}
.sv-book{background:#fff;color:var(--navy);border:2px solid var(--navy);font-family:var(--display);font-weight:700}
.sv-book:hover{background:var(--navy);color:#fff}
/* services list: names only, small tiles */
#services .svl-i small,#services .svl-ph{display:none}
#services .svl-i{padding:10px 12px;gap:10px}
#services .svl-ic{width:30px;height:30px}#services .svl-ic .ico{width:16px;height:16px}
#services .svl-i b{font-size:.92rem}
#services .svl-grid{grid-template-columns:1fr 1fr;max-width:760px;margin:0 auto}
@media (max-width:640px){
.svcard{padding:14px}
.svcard h3{font-size:1.15rem;margin-bottom:10px}
.sv-pts li{font-size:.9rem}
#services .svl-grid{grid-template-columns:1fr 1fr;gap:8px}
#services .svl-i{padding:9px 10px;gap:8px}
#services .svl-ic{width:26px;height:26px;border-radius:8px}
#services .svl-i b{font-size:.84rem;line-height:1.2}
}
""" + h[_e:]
    return h
