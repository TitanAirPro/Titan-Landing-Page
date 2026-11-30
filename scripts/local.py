import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import areamap, json, mapui2 as mapui
JOBS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jobs_loc.json')))
src, out = sys.argv[1], sys.argv[2]; h = open(src).read()
def rep(a, b, n=1):
    global h
    assert h.count(a) == n, (h.count(a), a[:80])
    h = h.replace(a, b)
PH = 'href="tel:+14253079165"'
CALL = '<a class="btn btn-call btn-big" %s><span class="l1"><svg class="ico"><use href="#i-phone"/></svg>Call (425) 307-9165</span><span class="l2">Call now to get scheduled</span></a>' % PH
LIVE = '<span class="live" data-live="short" hidden></span>'

# hero: more local kicker + live phone status
rep('<p class="kicker">Seattle Gas Fireplace Repair</p>', '<p class="kicker">Seattle-Area Gas Fireplace Repair</p>')

# hero: the visitor's own city from Google Ads (Final URL suffix: loc={loc_physical_ms}&iloc={loc_interest_ms})
# city_ids.json = Google Ads location IDs for our 60 cities (geotargets-2026-10-06.csv). City name only, no office claims.
# each entry: [city, its 4 nearest service cities] -> the page names the city and 'nearby ...' in case Google's guess is a town off
CITY_IDS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'city_ids.json')))['cities']
assert len(CITY_IDS) == 60
CITYJS = ('<script>(function(){var C=%s;'
  'var q=new URLSearchParams(location.search),r=C[q.get("iloc")]||C[q.get("loc")],t=(q.get("city")||"").toLowerCase();'
  'for(var k in C)if(C[k][0].toLowerCase()===t)r=C[k];if(!r)return;'
  'var c=r[0],n=r[1].slice(0,-1).join(", ")+", and "+r[1][r[1].length-1];'
  'var P={};for(var k in C)P[C[k][0]]=[C[k][2],C[k][3]];'
  'window.__TITAN_CITY={c:c,ll:[r[2],r[3]],pts:[[r[2],r[3]]].concat(r[1].map(function(x){return P[x];}))};'
  'var x="Gas Fireplace Repair in "+c;document.title=x+" | Titan Chimney & Fireplace";'
  'function set(){var e=document.querySelector(".hero .kicker");if(e)e.textContent=x;'
  '[].forEach.call(document.querySelectorAll("[data-city]"),function(d){d.textContent=d.getAttribute("data-city").replace("{c}",c).replace("{n}",n);d.hidden=false;});}'
  'set();document.addEventListener("DOMContentLoaded",function(){setTimeout(set,0);var a=window.__titanApply;'
  'if(a)window.__titanApply=function(){a.apply(this,arguments);set();};});})();</script>') % json.dumps(CITY_IDS, separators=(',', ':'))
rep('<p class="kicker">Seattle-Area Gas Fireplace Repair</p>', '<p class="kicker">Seattle-Area Gas Fireplace Repair</p>' + CITYJS)
rep('<strong>Free gas fireplace inspections in Seattle.</strong>', '<strong>Free gas fireplace inspections <span data-city="in {c} and nearby.">in the Seattle area.</span></strong>')
rep('<p class="cta-note"><span>Free inspection</span><span>A real person answers</span><span>Sun–Fri 7:30 AM – 10:30 PM</span></p>',
    '<p class="cta-note"><span class="live" data-live="long">Sun–Fri 7:30 AM – 10:30 PM</span><span>Free inspection</span><span>A real person answers</span></p>')

# trust strip: local team instead of OEM (OEM stays in services + reviews)
rep('<li><span class="ib"><svg class="ico"><use href="#i-gear"/></svg></span><span>OEM parts<small>Whenever available</small></span></li>',
    '<li><span class="ib"><svg class="ico"><use href="#i-pin"/></svg></span><span>Local team<small data-city="{c} &amp; nearby">Our own techs</small></span></li>')

# problems: seasonal, local framing
rep('<p>Tap the one that sounds like yours. We hear every one of these.</p>',
    '<p>The first cold, wet nights of the season are when fireplaces act up. Tap the one that sounds like yours.</p>')

# live status next to every hours line
rep('<p class="hours">Sun–Fri, 7:30 AM – 10:30 PM</p>', '<p class="hours">%sSun–Fri, 7:30 AM – 10:30 PM</p>' % LIVE, 2)
rep('<p class="hours">Sun–Fri, 7:30 AM – 10:30 PM · Closed Saturday</p>', '<p class="hours">%sSun–Fri, 7:30 AM – 10:30 PM · Closed Saturday</p>' % LIVE)

# booking box: one helpful (not required) detail that makes the call faster
rep("You'll get every answer in one visit.</span></div>",
    "You'll get every answer in one visit.</span></div>\n        <div class=\"tip\"><svg class=\"ico\"><use href=\"#i-flame\"/></svg><span><b>Helpful, not required:</b> the brand name. It's usually on a sticker behind the lower grille.</span></div>")

# video: neighbors
rep('<h2>Hear It From Seattle Homeowners</h2>\n      <p>Real customers, in their own homes, talking about what happened when they called.</p>',
    '<h2>Hear It From Your Neighbors</h2>\n      <p>Seattle-area homeowners, in their own homes, talking about what happened when they called.</p>')

# services: cleaner headline + brands we work on
rep('<h2>Old, New, or Never Used, We Fix Gas Fireplaces</h2>', '<h2>Old, New, or Never Used. We Fix Gas Fireplaces.</h2>')
rep('<p>Repairs, yearly service, inserts, and wood-to-gas conversions. It all starts with a free inspection.</p>', '<p>Gas fireplaces are our specialty, and we also take care of what they sit in: the chimney or vent it runs through and the firebox around it. Repairs, yearly service, inserts, and wood-to-gas conversions. It all starts with a free inspection.</p>')
rep('    <div class="revs revs-tight">',
    '    <div class="brands"><span>Brands we work on</span><p><b>Heat &amp; Glo</b><b>Lennox</b><b>Majestic</b><b>Napoleon</b><b>Regency</b><b>Mendota</b><b>Travis (Lopi, Avalon, FPX)</b><b>Valor</b><b>Heatilator</b><b>Kozy Heat</b><b>and more</b></p></div>\n    <div class="revs revs-tight">')

# NEW: where we work (service-area map)
GROUPS = [
 ("Snohomish County", "Arlington, Smokey Point, Marysville, Granite Falls, Lake Stevens, Snohomish, Monroe, Everett, Mukilteo, Mill Creek, Lynnwood, Edmonds, Mountlake Terrace, Brier"),
 ("King County", "Shoreline, Lake Forest Park, Kenmore, Bothell, Woodinville, Duvall, Kirkland, Redmond, Sammamish, Issaquah, Bellevue, Mercer Island, Newcastle, Seattle, Renton, Tukwila, SeaTac, Burien, Normandy Park, Des Moines, Kent, Covington, Maple Valley, Black Diamond, Auburn, Algona, Pacific, Federal Way"),
 ("Pierce County", "Milton, Fife, Edgewood, Sumner, Bonney Lake, Puyallup, South Hill, Frederickson, Orting, Graham, Spanaway, Parkland, Lakewood, University Place, Fircrest, Steilacoom, Tacoma, Gig Harbor"),
]
CITIES = [c for g, l in GROUPS for c in l.split(", ")]
assert len(CITIES) == 60, len(CITIES)
area = '''<!-- WHERE WE WORK -->
<section class="sec area" id="area">
  <div class="wrap area-grid">
    <div class="area-head">
      <span class="eyebrow">Where We Work</span>
      <h2><span data-city="Your {c} Gas Fireplace Team">Your Local Gas Fireplace Team</span>.</h2>
      <p data-city="We work in {c} and nearby {n}." hidden></p>
      <p>The technician who comes to your home works for Titan. One phone number, one team.</p>
    </div>
    %s
    <div class="area-rest">
      <details class="cities"><summary>See all 60 cities we serve</summary><div class="cities-in">%s</div></details>
      <div class="area-cta">%s<p class="hours">Not sure you're in our area? Call and ask.</p></div>
    </div>
  </div>
</section>

''' % (mapui.FIG, ''.join('<div><h4>%s</h4><p>%s</p></div>' % g for g in GROUPS), CALL)
rep('<!-- OWNER -->', area + '<!-- OWNER -->')

# owner: local, own team
rep("conversions, and new installs.</p>\n      <p>Every job starts",
    "conversions, and new installs.</p>\n      <p>We're one company with our own team<span data-city=\", working in {c} and nearby\"></span>. When you call (425) 307-9165, you reach our own office, not a call center.</p>\n      <p>Every job starts")

# FAQ: local questions
rep('</p></details>\n      <details><summary>Who should be home for the visit?</summary>',
    '</p></details>\n      <details><summary>Do you come to my area?</summary><p><span data-city="Yes. We work in {c} and nearby {n}, plus the rest of our 60 cities across Snohomish, King, and Pierce counties.">We cover 60 cities across Snohomish, King, and Pierce counties: from Arlington and Lake Stevens through Seattle and the Eastside to Kent, Puyallup, and Gig Harbor.</span> <strong>Not sure? Call and ask.</strong></p></details>'
    '\n      <details><summary>Are you really a local company?</summary><p><span data-city="Yes. Our team works in {c} and nearby.">Yes.</span> We\'re one company with our own team and one phone number. We never sell your information. The person who answers works for Titan, and so does the technician who comes to your home.</p></details>'
    '\n      <details><summary>Do you work on condo and townhome fireplaces?</summary><p>Yes. We work on direct-vent gas fireplaces in condos and townhomes. If your building has rules for contractors, tell us when you call and we\'ll follow them.</p></details>'
    '\n      <details><summary>Who should be home for the visit?</summary>')
rep('<details><summary>I smell gas. What should I do?</summary>',
    '<details><summary>Is a smell normal the first time we turn it on in the fall?</summary><p>A light, dusty smell for the first hour of the season is common. It\'s dust burning off the burner. If the smell is strong, keeps coming back, or the glass turns black, have it checked. <strong>If it smells like rotten eggs, that\'s gas. See the next question.</strong></p></details>\n      <details><summary>I smell gas. What should I do?</summary>')

# footer + schema: name the cities
rep('conversions in Seattle.</p>', 'conversions.</p>')
rep('<p>Seattle and surrounding areas</p>', '<p data-city="{c} and nearby {n}, plus the rest of our 60 cities in Snohomish, King, and Pierce counties">60 cities in Snohomish, King, and Pierce counties</p>')
rep('"areaServed": {"@type": "City", "name": "Seattle, WA"}', '"areaServed": [%s]' % ', '.join('{"@type": "City", "name": "%s, WA"}' % c for c in CITIES))

# sticky bar: show "Open now" when phones are open
rep('Call Now · Free Inspection</span><span class="l2">(425) 307-9165</span>', 'Call Now · Free Inspection</span><span class="l2">(425) 307-9165%s</span>' % LIVE)

css = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'areamap.css')).read() + '''
/* live phone status */
.live{display:inline-flex;align-items:center;gap:7px}
.live[hidden]{display:none!important}
.live.is-open::before{content:"";width:8px;height:8px;border-radius:50%;background:#2fd27a;flex:none;animation:livep 2.4s ease-out infinite}
@keyframes livep{0%{box-shadow:0 0 0 0 rgba(47,210,122,.55)}70%,100%{box-shadow:0 0 0 7px rgba(47,210,122,0)}}
@media (prefers-reduced-motion:reduce){.live.is-open::before{animation:none}}
.hero .live.is-open{color:#c4f5da;font-weight:700}
.hours .live{margin-right:10px;font-weight:700;color:#178048}
.split .hours .live,.final .hours .live,.plan-call .hours .live{color:#8ff0bb}
.mbar .live{margin-left:10px;font:700 .74rem/1 var(--body);letter-spacing:.02em;color:#fff}
.mbar .live.is-open::before{background:#b9ffd6}
/* brands */
.brands{margin-top:30px;padding:18px 22px;border:1px solid var(--cream-line);border-radius:14px;background:var(--cream);display:grid;gap:8px;text-align:center}
.brands span{font:700 .76rem/1 var(--body);letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
.brands p{display:flex;flex-wrap:wrap;justify-content:center;gap:6px 20px;font:700 1.05rem/1.5 var(--display);color:var(--navy)}
.brands b{font-weight:inherit;white-space:nowrap}

/* where we work */
'''+mapui.CSS+'''.cities{border-top:1px solid var(--cream-line);border-bottom:1px solid var(--cream-line)}
.cities summary{list-style:none;cursor:pointer;display:flex;align-items:center;justify-content:space-between;gap:12px;padding:15px 2px;font:700 .95rem/1.2 var(--body);color:var(--navy)}
.cities summary::-webkit-details-marker{display:none}
.cities summary::after{content:"";width:8px;height:8px;margin-right:4px;border-right:2px solid var(--orange);border-bottom:2px solid var(--orange);transform:translateY(-3px) rotate(45deg);transition:transform .25s}
.cities[open] summary::after{transform:translateY(2px) rotate(225deg)}
.cities-in{display:grid;grid-template-columns:1fr 1fr;gap:16px 26px;padding:2px 2px 18px}
.cities h4{margin:0 0 5px;font:700 .72rem/1 var(--body);letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
.cities-in p{margin:0;font-size:.88rem;line-height:1.55;color:var(--text)}
@media (max-width:640px){.cities-in{grid-template-columns:1fr;gap:14px}}
.area{background:linear-gradient(180deg,#fff 0%,var(--cream) 100%)}
.area-grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.02fr);grid-template-areas:"head map" "rest map";gap:26px 56px;align-items:start}
.area-head{grid-area:head;display:grid;gap:12px;justify-items:start}
.area-head p{color:var(--muted);font-size:1.02rem;max-width:62ch}
.area-mapw{grid-area:map;margin:0;border-radius:20px;overflow:hidden;background:#fbf7f0;border:1px solid var(--cream-line);box-shadow:0 34px 60px -36px rgba(29,49,87,.6)}
.area-rest{grid-area:rest;display:grid;gap:26px}
@media (min-width:861px){.area-grid{grid-template-rows:auto 1fr}.area-rest{align-self:start}}
.hoods h3,.homes-h{margin:0 0 12px;font:700 .76rem/1 var(--body);letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
.hoods ul{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:7px}
.hoods li{font:600 .86rem/1 var(--body);color:var(--navy);background:#fff;border:1px solid var(--line);border-radius:999px;padding:8px 12px}
.homes{list-style:none;margin:0;padding:0;display:grid;gap:16px}
.homes li{display:flex;gap:14px;align-items:flex-start}
.homes .ico{width:30px;height:30px;color:var(--red);margin-top:1px}
.homes b{display:block;color:var(--navy);font:700 1.08rem/1.25 var(--display);margin-bottom:2px}
.homes span{display:block;color:var(--text);font-size:.96rem;line-height:1.5}
.area-cta{display:grid;gap:10px;justify-items:start}
.area-cta .hours{color:var(--muted);font-size:.9rem;margin:0}
@media (max-width:860px){
  .area-grid{grid-template-columns:1fr;grid-template-areas:"head" "map" "rest";gap:24px}
  .area-head{justify-items:center;text-align:center}
  .hoods{text-align:center}.hoods ul{justify-content:center}
  .area-cta{justify-items:stretch;text-align:center}.area-cta .btn-call{width:100%}
}
@media (max-width:640px){.hoods li{font-size:.8rem;padding:7px 10px}.brands p{font-size:.98rem}.brands p{gap:4px 16px}
  .cta-note .live{flex-basis:100%;justify-content:center}.cta-note .live+span::before{content:none}
  .m-city{font-size:17px}.m-city.m-big{font-size:27px}.m-hood{font-size:12.5px}.m-water{font-size:17px}.m-water.m-sm{font-size:13px}.m-sh text{font-size:11px}}
'''
rep('\n/* footer */', css + '\n/* footer */')

js = '''<script>
(function(){
  var D=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'];
  function now(){try{var o={};new Intl.DateTimeFormat('en-US',{timeZone:'America/Los_Angeles',weekday:'short',hour:'2-digit',minute:'2-digit',hourCycle:'h23'}).formatToParts(new Date()).forEach(function(x){o[x.type]=x.value;});var d=D.indexOf(o.weekday);return d<0?null:{d:d,m:(+o.hour%24)*60+(+o.minute)};}catch(e){return null;}}
  function paint(){
    var t=now();if(!t)return;
    var open=t.d!==6&&t.m>=450&&t.m<1350,msg;
    if(open)msg='Open now till 10:30 PM';
    else if(t.d!==6&&t.m<450)msg='Phones open at 7:30 AM';
    else if(t.d===5||t.d===6)msg='Phones open Sunday 7:30 AM';
    else msg='Phones open tomorrow 7:30 AM';
    [].forEach.call(document.querySelectorAll('[data-live]'),function(e){
      var s=e.getAttribute('data-live')==='short';
      e.textContent=s?'Open now':msg;e.hidden=s&&!open;e.classList.toggle('is-open',open);
    });
  }
  paint();setInterval(paint,60000);
})();
</script>
'''
rep('</body>', js + mapui.JS + '</body>')

# ---------- Washington symbols (inside the scenes) ----------
import wasym
import mural
_a = h.index('<div class="pnw pnw-night"'); _b = h.index('\n</div>', _a)
h = h[:_b] + '\n  ' + wasym.lighthouse2() + h[_b:]
rep('<!-- FAQ -->', mural.build() + '<!-- FAQ -->')
rep('\n/* footer */', mural.CSS + '\n/* footer */')
rep('service, and conversions.</p>', 'service, and conversions.</p>' + wasym.wa_outline2())
rep('<svg class="ico"><use href="#i-check"/></svg>', '<svg class="ico ev"><use href="#i-tree"/></svg>', 4)
rep('\n/* footer */', wasym.CSS2 + '\n/* footer */')

# ---------- reviews at the top: 849 reviews, 4.9 average (all platforms) ----------
rep('<span class="hdr-proof"><span class="stars">★★★★★</span>5-star reviews · Licensed &amp; insured</span>',
    '<span class="hdr-proof"><span class="stars" aria-hidden="true">★★★★★</span><b>4.9</b>&nbsp;from 849 reviews · Licensed &amp; insured</span>')
_k = h.index('<p class="kicker">')
h = h[:_k] + '<p class="rate" aria-label="Rated 4.9 out of 5 from 849 reviews"><span class="rate-stars" aria-hidden="true">★★★★★</span><b>4.9</b><span class="rate-n">849 reviews</span></p>\n      ' + h[_k:]
rep('\n/* footer */', '''
.hero .rate{margin:0;display:inline-flex;align-items:center;gap:8px;padding:7px 14px 7px 12px;border-radius:999px;background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.18);backdrop-filter:blur(6px);color:#fff;font:600 .9rem/1 var(--body)}
.hero .rate-stars{color:#ffc24b;letter-spacing:.06em;font-size:.95rem}
.hero .rate b{font:800 1rem/1 var(--body);color:#fff}
.hero .rate-n{color:#dfe5f0;font-weight:500}
.hero .rate-n::before{content:"·";margin-right:8px;color:#9aa6bd}
.hdr-proof b{color:var(--navy);font-weight:800;margin-left:2px}
@media (max-width:640px){.hero .rate{font-size:.82rem;padding:6px 12px 6px 10px;gap:6px}.hero .rate b{font-size:.92rem}.hero .rate-stars{font-size:.85rem}}
''' + '\n/* footer */')

# ---------- reviewer names + photos ----------
for _ic, _cls, _title, _img, _name in [
    ('i-search', 'av', 'Gas fireplace inspection', 'rv1', 'Jessica Brown'),
    ('i-wrench', 'av c2', 'Gas valve &amp; pilot assembly replaced', 'rv2', 'Mohit Parul'),
    ('i-flame', 'av c3', '37-year-old gas fireplace restored', 'rv3', 'Ashley Scheer'),
    ('i-swap', 'av c4', 'Wood-to-gas conversion', 'rv4', 'Elizabeth Phelps')]:
    rep('<span class="%s"><svg class="ico"><use href="#%s"/></svg></span><div><b>%s</b><small>Customer review</small></div>' % (_cls, _ic, _title),
        '<img class="av-img" src="img/%s.png" alt="%s" width="44" height="44" loading="lazy"><div><b>%s</b><small>%s</small></div>' % (_img, _name, _name, _title))
rep('Integrity like this is rare.&rdquo;</blockquote></figure>', 'Integrity like this is rare.&rdquo; <cite>— Jessica B.</cite></blockquote></figure>')
rep('\n/* footer */', '''
.av-img{width:44px;height:44px;border-radius:50%;object-fit:cover;flex:none;display:block;box-shadow:0 0 0 2px #fff,0 2px 6px rgba(29,49,87,.25);background:#e8ecf2}
.who b{font-size:.95rem}
.hero-proof cite{font-style:normal;font-weight:700;color:#fff;white-space:nowrap}
''' + '\n/* footer */')

# ---------- company name: Titan Chimney & Fireplace (this page = the gas fireplace page) ----------
rep('<title>Titan Gas Fireplace Service &amp; Repair</title>', '<title>Titan Chimney &amp; Fireplace | Gas Fireplace Service &amp; Repair</title>')
rep('og:title" content="Titan Gas Fireplace Service &amp; Repair"', 'og:title" content="Titan Chimney &amp; Fireplace | Gas Fireplace Service &amp; Repair"')
rep('apple-mobile-web-app-title" content="Titan Gas"', 'apple-mobile-web-app-title" content="Titan"')
rep('"name": "Titan Gas Fireplace Service & Repair"', '"name": "Titan Chimney & Fireplace"')
rep('<b>Titan Gas Fireplace</b><small>Service &amp; Repair · Seattle</small>', '<b>Titan Chimney &amp; Fireplace</b><small>Gas Fireplace Service &amp; Repair</small>')
rep('<div class="fname">Titan Gas Fireplace<br>Service &amp; Repair</div>', '<div class="fname">Titan Chimney &amp; Fireplace<br>Gas Fireplace Service &amp; Repair</div>')
rep('<div class="copy">© Titan Gas Fireplace Service &amp; Repair</div>', '<div class="copy">© Titan Chimney &amp; Fireplace</div>')
rep("I run Titan Gas Fireplace. We focus on gas fireplaces: pilots, valves, ignition, service, conversions, and new installs.",
    "I run Titan Chimney &amp; Fireplace. Our gas fireplace work covers pilots, valves, ignition, service, conversions, and new installs.")
rep('alt="Zachary, owner of Titan Gas Fireplace, outside the shop"', 'alt="Zachary, owner of Titan Chimney &amp; Fireplace, outside the shop"')
rep('alt="Titan Gas Fireplace sign"', 'alt="Titan Chimney &amp; Fireplace sign on the shop wall"')  # new sign photo Nov 29
# the longer name still fits beside the Call button on small phones
rep('\n/* footer */', '\n@media (max-width:389px){.logo{gap:7px}.logo b{font-size:.9rem}.logo small{font-size:.5rem;letter-spacing:.04em}.mark{width:34px;height:29px}}\n@media (max-width:350px){.logo{gap:5px}.logo b{font-size:.74rem}.logo small{font-size:.42rem}.mark{width:30px;height:26px}}\n@media (max-width:350px){.mbar a.btn-call.btn-big .l1{font-size:1.08rem}}\n' + '\n/* footer */')
# footer: no 'Owner: Zachary' line under the phone number (owner asked, Nov 15)
rep('\n<p style="margin-top:6px">Owner: Zachary</p>', '') if '\n<p style="margin-top:6px">Owner: Zachary</p>' in h else rep('<p style="margin-top:6px">Owner: Zachary</p>', '')
# ---------- plain words clients use (owner, Nov 15): no industry or marketing talk ----------
for _a, _b, _n in (
    ('Written flat-rate price', 'Written price up front', 2),
    ('Flat-rate price', 'Upfront price', 1),
    ('hands you a written flat-rate price', 'hands you a written price', 1),
    ('a written, flat-rate price', 'a written price', 2),
    ('Written, before any work', 'In writing, before any work', 1),
    ('Our own techs', 'Our own technicians', 1),
    ('Our tech checks it', 'Our technician checks it', 1),
    ('Local Techs in Your Home. Not a Call Center.', 'Local Technicians in Your Home. Not a Call Center.', 1),
    ('Licensed and insured, with real Titan techs', 'Licensed and insured Titan technicians', 1),
    ('Gas fireplace specialists, not generalists', 'Gas fireplace specialists', 1),
    ('Black glass or lazy flames', 'Black glass or weak, yellow flames', 1),
    ("Pilot assemblies, thermocouples, thermopiles, gas valves, and ignition systems. Fixed with OEM parts whenever they're available.",
     "Pilot lights, gas valves, and ignition parts like thermocouples and thermopiles. Fixed with original manufacturer parts whenever they're available.", 1),
    ('Code-compliant, tested, and walked through with you.', 'Installed to code, tested, and explained to you.', 1),
    ('the chimney or vent it runs through and the firebox around it', 'the chimney or vent pipe and the fireplace box around it', 1),
):
    assert h.count(_a) == _n, (_a, h.count(_a))
    h = h.replace(_a, _b)
import re as _re2
# ---------- online booking (owner, Nov 20 -> Nov 30): its own step-by-step section; calls stay first ----------
import booking
_t = "<b>Helpful, not required:</b> the brand name. It's usually on a sticker behind the lower grille.</span></div>"
rep(_t, _t + '\n        <a class="cb-link bk-link" href="#book">Prefer to book online? Pick a time</a>')
_c = '<span>Free inspection</span><span>A real person answers</span></p>'
rep(_c, _c + '\n          <a class="cb-link" href="#book">Prefer to book online? Pick a time</a>')
rep('<section class="sec vid" id="video">', booking.html() + '<section class="sec vid" id="video">')
rep('\n/* footer */', """
.cb-link{display:inline-block;margin-top:2px;font:600 .84rem/1.3 var(--body);color:#dfe5f0;text-decoration:underline;text-underline-offset:3px}
.plan-call .bk-link{justify-self:center}
@media (max-width:640px){.cb-link{align-self:center;text-align:center}}
""" + booking.CSS + '\n/* footer */')
rep('</body>', booking.JS + '</body>')

# ---------- reviews: one slideshow right after the problem cards (owner, Nov 30) ----------
_cards = _re2.findall(r'<div class="rcard">.*?</small></div></div></div>', h, flags=_re2.S)
assert len(_cards) == 4, len(_cards)
# owner's newer reviews (Dec 1), names from the owner
_NEW = [  # (photo, text, job, name)
        ('rv5', "I had my old fireplace flue to clean and shut off. They did a great job cleaning out the mossy flue line and tree droppings. Zachary also did a great job sealing off the chimney flue from the top and sealing the bottom (the opening in our wall). Really great guys to deal with! Give them a call! They are simply the best.", 'Flue cleaning &amp; sealing', 'Ashley Williams'),
        ('rv7', "Zachary did a gas fireplace repair successfully. Was super nice to work with, know his thing. I already booked an appointment for him with in my mom&rsquo;s house, he&rsquo;s great. Thanks guys!", 'Gas fireplace repair', 'Jack Toland'),
        ('rv6', "Absolutely incredible experience from start to finish. The team inspected, provided inspection report. Did a great job! Was super nice to work with. I trust them and definitely recommend to anybody that needs a service for their chimney.", 'Chimney inspection', 'Annie Garcia')]
_cards += ['<div class="rcard"><span class="stars">★★★★★</span><blockquote>%s</blockquote><div class="who"><img class="av-img" src="img/%s.png" alt="%s" width="44" height="44" loading="lazy"><div><b>%s</b><small>%s</small></div></div></div>' % (t, i, nm, nm, j) for i, t, j, nm in _NEW]
for _p in (r'<div class="spot"><div class="rcard">.*?</small></div></div></div></div>\s*',
           r'<div class="spot spot-dark"><div class="rcard">.*?</small></div></div></div></div>\s*',
           r'<div class="revs revs-tight">.*?</small></div></div></div></div>\s*'):
    h, _k = _re2.subn(_p, '', h, count=1, flags=_re2.S); assert _k == 1, _p[:40]
assert '<div class="rcard">' not in h
_rev = ('<section class="sec revsec" id="reviews">\n<div class="wrap">\n<div class="sec-head">\n<h2>What Our Customers Say</h2>\n'
        '<p class="rv-score"><b>4.9</b><span class="rv-stars" aria-hidden="true">★★★★★</span><span>from 849 reviews</span></p>\n</div>\n<div class="rsl" aria-roledescription="carousel" aria-label="Customer reviews">\n'
        '<button type="button" class="rsl-arr rsl-prev" aria-label="Previous review">&#8249;</button>\n<div class="rsl-track">'
        + ''.join('<div class="rsl-slide%s" role="group" aria-label="Review %d of %d">%s</div>' % (' is-on' if n == 0 else '', n + 1, len(_cards), c) for n, c in enumerate(_cards))
        + '</div>\n<button type="button" class="rsl-arr rsl-next" aria-label="Next review">&#8250;</button>\n<div class="rsl-dots"></div>\n</div>\n</div>\n</section>\n')
rep('<section class="sec cream" id="call">', _rev + '<section class="sec cream" id="call">')
rep('\n/* footer */', """
/* review slideshow: one card at a time, fixed height (the tallest card), no jumping */
/* premium look (owner, Nov 30): dark band, big score, large quote */
.vframe{width:min(100%,340px,calc((100svh - 230px) * 9 / 16))}
.revsec{background:radial-gradient(ellipse 60% 70% at 50% 0%,rgba(255,122,28,.16),rgba(255,122,28,0) 70%),linear-gradient(180deg,#14223f 0%,#1d3157 100%);color:#dfe5f0;padding-top:64px!important;padding-bottom:64px}
.revsec .sec-head h2{color:#fff}
.rv-score{display:flex;align-items:center;justify-content:center;gap:12px;flex-wrap:wrap;margin:6px 0 0;color:#c9d2e3;font:500 1rem/1 var(--body)}
.rv-score b{font:700 2.6rem/1 var(--display);color:#fff}
.rv-stars{color:#ffc24b;font-size:1.35rem;letter-spacing:.08em}
.revsec .rcard{position:relative;background:#fff;border:0;border-radius:20px;padding:40px 40px 30px;box-shadow:0 30px 60px -30px rgba(0,0,0,.55);text-align:center;gap:18px}
.revsec .rcard::before{content:"";position:absolute;top:-22px;left:50%;width:46px;height:46px;margin-left:-23px;border-radius:50%;background:var(--orange) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath fill='%23fff' d='M10 7H6a2 2 0 0 0-2 2v4a2 2 0 0 0 2 2h2v1a2 2 0 0 1-2 2H5v2h1a4 4 0 0 0 4-4V7zm10 0h-4a2 2 0 0 0-2 2v4a2 2 0 0 0 2 2h2v1a2 2 0 0 1-2 2h-1v2h1a4 4 0 0 0 4-4V7z'/%3E%3C/svg%3E") center/22px no-repeat;box-shadow:0 8px 18px -6px rgba(255,122,28,.7)}
.revsec .rcard .stars{color:#f5a623;font-size:1.25rem;letter-spacing:.14em}
.revsec .rcard blockquote{font:600 1.22rem/1.5 var(--display);color:var(--navy)}
.revsec .who{flex-direction:column;justify-content:flex-end;align-items:center;gap:8px;border-top:0;padding-top:4px;text-align:center;min-height:118px}
.revsec .who>div{display:grid;gap:3px}
.revsec .rcard{grid-template-rows:auto 1fr auto}
.revsec .rcard blockquote{display:flex;align-items:center;justify-content:center}
.revsec .rsl-slide{transition:opacity .6s ease,visibility .6s}
.revsec .av-img{width:56px;height:56px;box-shadow:0 0 0 3px #fff,0 0 0 5px rgba(255,122,28,.55)}
.revsec .who b{font-size:1rem}.revsec .who small{font-size:.82rem}
.revsec .rsl-arr{background:rgba(255,255,255,.1);border-color:rgba(255,255,255,.25);color:#fff;box-shadow:none}
.revsec .rsl-arr:hover{background:rgba(255,255,255,.2)}
.revsec .rsl-dots button{background:rgba(255,255,255,.3)}.revsec .rsl-dots button.on{background:var(--orange)}
.revsec .rsl{padding-top:22px}.revsec .rsl-arr{top:calc(50% - 10px)}
@media (max-width:640px){.revsec .rcard{padding:34px 20px 24px}.revsec .rcard blockquote{font-size:1.05rem}.rv-score b{font-size:2.2rem}}
.revsec{padding-top:8px}
.rsl{position:relative;max-width:720px;margin:0 auto;padding:0 56px}
.rsl-track{display:grid}
.rsl-slide{grid-area:1/1;opacity:0;visibility:hidden;transition:opacity .45s ease,visibility .45s}
.rsl-slide.is-on{opacity:1;visibility:visible}
.rsl-slide .rcard{height:100%;box-sizing:border-box}
.rsl-arr{position:absolute;top:calc(50% - 30px);width:42px;height:42px;border-radius:50%;border:1px solid var(--line);background:#fff;color:var(--navy);font:700 1.5rem/1 var(--body);cursor:pointer;box-shadow:0 6px 16px -10px rgba(29,49,87,.5)}
.rsl-prev{left:0}.rsl-next{right:0}
.rsl-dots{display:flex;justify-content:center;gap:8px;margin-top:16px}
.rsl-dots button{width:9px;height:9px;padding:0;border:0;border-radius:50%;background:#d5dae3;cursor:pointer}
.rsl-dots button.on{background:var(--orange);width:22px;border-radius:5px}
@media (max-width:640px){.rsl{padding:0}.rsl-arr{display:none}}
@media (prefers-reduced-motion:reduce){.rsl-slide{transition:none}}
""" + '\n/* footer */')
rep('</body>', """<script>
(function(){
  var r=document.querySelector('.rsl');if(!r)return;
  var s=[].slice.call(r.querySelectorAll('.rsl-slide')),dots=r.querySelector('.rsl-dots'),i=0,tm=0;
  var still=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  s.forEach(function(_,k){var b=document.createElement('button');b.type='button';b.setAttribute('aria-label','Review '+(k+1));b.onclick=function(){go(k);restart();};dots.appendChild(b);});
  function go(k){s[i].classList.remove('is-on');dots.children[i].classList.remove('on');i=(k+s.length)%s.length;s[i].classList.add('is-on');dots.children[i].classList.add('on');}
  function restart(){clearInterval(tm);if(!still)tm=setInterval(function(){go(i+1);},6000);}
  r.querySelector('.rsl-prev').onclick=function(){go(i-1);restart();};r.querySelector('.rsl-next').onclick=function(){go(i+1);restart();};
  var x0=null;r.addEventListener('touchstart',function(e){x0=e.touches[0].clientX;},{passive:true});
  r.addEventListener('touchend',function(e){if(x0==null)return;var d=e.changedTouches[0].clientX-x0;if(Math.abs(d)>40){go(i+(d<0?1:-1));restart();}x0=null;});
  r.addEventListener('mouseenter',function(){clearInterval(tm);});r.addEventListener('mouseleave',restart);
  go(0);restart();
})();
</script>
</body>""")

# ---------- WA contractor license (from the owner, Nov 20) ----------
LICENSE = 'TITANAD757LQ'
rep('<span>Licensed &amp; insured<small>Full coverage</small></span>', '<span>Licensed &amp; insured<small>Lic. %s</small></span>' % LICENSE)
rep('<div class="copy">© Titan Chimney &amp; Fireplace</div>', '<div class="copy">© Titan Chimney &amp; Fireplace · WA Contractor License %s</div>' % LICENSE)
rep('</svg>Licensed and insured Titan technicians</li>', '</svg>Licensed and insured Titan technicians (WA License %s)</li>' % LICENSE)

# ---------- the offer, said accurately (owner, Nov 20) ----------
# Only the basic VISUAL inspection is free. Diagnostics, testing and repairs cost money, priced in writing first.
# "Free" is no longer the loud selling point (it attracts price shoppers): no "Free Means Free", no "What's the catch?".
for _a, _b, _n in (
    ("<h2>Free Means Free. Here's Exactly What Happens.</h2>", "<h2>Here's Exactly What Happens When You Call.</h2>", 1),
    ('<p>No catch. The inspection costs you nothing, and you never owe us for saying no.</p>',
     '<p>Three simple steps. The visual inspection is free. If it needs testing or repair, you get the price in writing first.</p>', 1),
    ('<h3>We book your free inspection</h3>', '<h3>We book your visit</h3>', 1),
    ('<h3>Book Your Free Inspection</h3>', '<h3>Book Your Visit</h3>', 1),
    ("One call books your <b>free inspection</b>. We show you what's wrong and give you a written price before any work starts. No pressure.",
     'One call books your visit. We look it over for free, and you get a written price before any testing or repair. No pressure.', 2),
    ('<span>Free inspection</span><span>A real person answers</span>', '<span>Free visual inspection</span><span>A real person answers</span>', 1),
    ('<span class="lbl">Free inspection<br>Call now</span>', '<span class="lbl">Call now<br>to get scheduled</span>', 1),
    ('<span>Free inspection<small>No charge, no obligation</small></span>', '<span>Free visual inspection<small>Written price for anything more</small></span>', 1),
    ('<strong>Free gas fireplace inspections <span', '<strong>Gas fireplace repair and service <span', 1),
    ('It all starts with a free inspection.</p>', 'It all starts with a free visual inspection.</p>', 1),
    ('<h3>Free Inspection</h3><p>A full safety and operation check of your gas fireplace. We show you what we find. No charge and no obligation.</p>',
     '<h3>Visual Inspection</h3><p>We look over your gas fireplace and tell you what we see, at no charge. If it needs testing or diagnostics, you get the price first.</p>', 1),
    ('</svg>Book Free Inspection</a>', '</svg>Book an Inspection</a>', 1),
    ('Every job starts with a free inspection. We show you what we find and give you a written price before we start.',
     'Every job starts with a free visual inspection. If it needs diagnostics or repair, you get a written price before we start.', 1),
    ('<summary>Is the inspection really free?</summary><p>Yes. No charge and no obligation. We check your fireplace, show you what we find, and give you a written price if anything needs work. <strong>You decide from there.</strong></p>',
     '<summary>Is the inspection free?</summary><p>The visual inspection is free: we look over your fireplace and tell you what we see. Diagnostics, testing, and repairs cost money, and you get the price in writing first. <strong>You decide from there.</strong></p>', 1),
    ("<strong>We'll find the cause during your free inspection.</strong>", "<strong>We'll find the cause when we come out.</strong>", 1),
    ('<span class="eyebrow">Free Inspection</span>', '<span class="eyebrow">Gas Fireplace Service</span>', 1),
    ('Call Now · Free Inspection</span>', 'Call Now to Get Scheduled</span>', 1),
    ('content="Free gas fireplace inspection in Seattle. Repair, service, pilot, ignition, gas valves and wood-to-gas conversions. Call (425) 307-9165 to get on the schedule."',
     'content="Gas fireplace repair and service in the Seattle area: pilot, ignition, gas valves and wood-to-gas conversions. Free visual inspection. Call (425) 307-9165 to get on the schedule."', 1),
    ('content="Free gas fireplace inspection in Seattle. Call (425) 307-9165."', 'content="Gas fireplace repair and service in the Seattle area. Call (425) 307-9165."', 1),
    ('"description": "Free gas fireplace inspection in Seattle. Gas fireplace repair,', '"description": "Gas fireplace repair,', 1),
):
    assert h.count(_a) == _n, (_a[:70], h.count(_a))
    h = h.replace(_a, _b)
h, _k = _re2.subn(r'<details><summary>What\'s the catch\?</summary>.*?</details>\s*', '', h, flags=_re2.S); assert _k == 1

# ---------- sign photo moves up: right under the trust strip (owner, Nov 29) ----------
_m = _re2.search(r'<figure class="photo"><img src="img/sign\.jpg"[^>]*></figure>\s*', h)
assert _m and h.count('img/sign.jpg') == 1
_sign = _m.group(0).strip()
h = h[:_m.start()] + h[_m.end():]
_i = h.index('<section class="sec" id="problems">')
h = h[:_i] + '<div class="signwrap">' + _sign.replace('<figure class="photo">', '<figure class="photo sign-photo">') + '</div>\n' + h[_i:]
rep('\n/* footer */', """
/* sign photo under the trust strip; last section is text only */
.signwrap{max-width:760px;margin:0 auto;padding:34px 16px 0}
.sign-photo img{box-shadow:0 22px 44px -26px rgba(16,28,51,.55)}
.final .final-grid{grid-template-columns:1fr;max-width:640px;margin-inline:auto}
@media (max-width:640px){.signwrap{padding-top:26px}}
""" + '\n/* footer */')

# ---------- photos: no right-click save, no drag, no long-press save (owner, Nov 29) ----------
# Stops casual copying only; screenshots can't be blocked by any website.
rep('\n/* footer */', """
/* photos can't be dragged, selected or long-press saved */
img,video,.slide{-webkit-user-drag:none;user-select:none;-webkit-user-select:none;-webkit-touch-callout:none}
""" + '\n/* footer */')
rep('</body>', """<script>
(function(){
  function onPhoto(e){var t=e.target;return t&&(t.tagName==='IMG'||t.tagName==='VIDEO'||(t.closest&&t.closest('.slide,.photo,.vframe')));}
  document.addEventListener('contextmenu',function(e){if(onPhoto(e))e.preventDefault();});
  document.addEventListener('dragstart',function(e){if(onPhoto(e))e.preventDefault();});
  [].forEach.call(document.querySelectorAll('img'),function(i){i.setAttribute('draggable','false');});
})();
</script>
</body>""")

# ---------- gas page before/after (owner, Nov 30): plain side-by-side, above the service cards ----------
import baviews
_gba = baviews.pairs('gas_pairs', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site', 'variant-src', 'img'))
if _gba:
    rep('<div class="cards">', '<h3 class="bas-h">Our Work, Before and After</h3>\n' + baviews.html(_gba) + '\n<div class="cards">')
    rep('\n/* footer */', baviews.CSS + '.bas-h{margin:6px 0 16px;text-align:center;font:700 1.25rem/1.2 var(--display);color:var(--navy)}\n' + '\n/* footer */')

# ---------- one font pair only: Zilla Slab headlines + Public Sans body (owner's pick, Nov 12) ----------
import re as _re
h, _k = _re.subn(r' <label style="margin-left:10px">Font: <select onchange="document.documentElement.dataset.font=this.value">.*?</select></label>', '', h, flags=_re.S)
assert _k == 1, _k
h, _k = _re.subn(r'https://fonts\.googleapis\.com/css2\?family=Zilla\+Slab[^"]*',
                 'https://fonts.googleapis.com/css2?family=Zilla+Slab:wght@600;700&amp;family=Public+Sans:wght@400;500;600;700;800&amp;display=swap', h)
assert _k == 1, _k
_OTHER = _re.compile(r'html\[data-font="(?:signage|news|current)"\]')
def _rule(m):
    sels = [x for x in m.group(1).split(',') if not _OTHER.search(x)]
    return (','.join(sels) + '{' + m.group(2) + '}') if sels else ''
def _css(m):
    return m.group(1) + _re.sub(r'([^{}@]+)\{([^{}]*)\}', _rule, m.group(2)) + m.group(3)
h = _re.sub(r'(<style>)(.*?)(</style>)', _css, h, flags=_re.S)
assert not _OTHER.search(h)
for _a, _b in (('--display:"Barlow Condensed","Arial Narrow",sans-serif;', '--display:"Zilla Slab",Rockwell,Georgia,serif;'),
               ('--body:"Barlow","Helvetica Neue",Arial,sans-serif;', '--body:"Public Sans","Helvetica Neue",Arial,sans-serif;')):
    assert h.count(_a) == 1, _a
    h = h.replace(_a, _b)
# ---------- phone number (owner, Nov 29): (425) 493-4140 everywhere ----------
_n = h.count('307-9165') + h.count('3079165')
assert _n >= 30, _n
h = h.replace('307-9165', '493-4140').replace('3079165', '4934140')
assert '307-9165' not in h and '3079165' not in h
open(out, 'w').write(h)
