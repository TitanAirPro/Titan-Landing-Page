"""Final step for the GAS fireplace page (owner, Nov 30): the same changes made on the chimney page,
adjusted for gas. Runs after the chimney page has been made from the shared base, so it doesn't affect it.

Usage: python3 gaspage.py tmp/s3.html site/variant-src/index.html

- no line under the problems heading, no "Helpful, not required" tip
- the 6 big service cards become "Our Work" (before/after photos, wood-to-gas first) + a compact tap-to-call
  list of gas services; the gas brands strip stays (it's gas-specific trust)
- FAQ cut to the 7 most relevant (the gas-smell safety answer always stays)
"""
import re, sys

src, out = sys.argv[1], sys.argv[2]
h = open(src, encoding='utf-8').read()


def cut(pattern, flags=re.S):
    global h
    h, k = re.subn(pattern, '', h, count=1, flags=flags)
    assert k == 1, pattern[:70]


cut(r'\n?<p>The first cold, wet nights of the season are when fireplaces act up\. Tap the one that sounds like yours\.</p>')
cut(r'<div class="tip"><svg class="ico"><use href="#i-flame"/></svg><span><b>Helpful, not required:</b>[^<]*</span></div>\s*')

# ---------- services section ----------
PH = 'tel:+14254934140'
SVC = [('Gas fireplace repair', "Won't turn on, won't stay lit, or clicks but won't light", 'flame'),
       ('Pilot light &amp; ignition', 'Thermocouples, thermopiles, igniters, and gas valves', 'spark'),
       ('Service &amp; cleaning', 'Burner, pilot, logs, and glass cleaned and checked', 'wrench'),
       ('Gas log sets', 'Logs cleaned, repaired, or replaced', 'home'),
       ('Glass &amp; gaskets', 'Cloudy glass cleaned, worn gaskets replaced', 'cloud'),  # 10th tile, Dec 1 (even rows)
       ('Remotes, switches &amp; blowers', 'Remotes, wall switches, thermostats, and fans', 'fan'),
       ('Gas inserts &amp; installs', 'New fireplaces and inserts, venting, and gas line', 'box'),
       ('Wood-to-gas conversion', 'Permits, plans, parts, and the full install', 'swap'),
       ('Vent &amp; chimney check', 'The vent or chimney your fireplace runs through', 'shield'),
       ('Visual inspection', 'Free visual inspection, written price for anything more', 'search')]
i = h.index('<h2>Old, New, or Never Used. We Fix Gas Fireplaces.</h2>')
a = h.rfind('<section', 0, i); b = h.index('</section>', i) + len('</section>')
sec = h[a:b]
ba = re.search(r'<div class="bas">.*?</figure></div>', sec, re.S)
brands = re.search(r'<div class="brands">.*?</p></div>', sec, re.S)
assert brands
svl = ('<div class="svl">' + ('<h3>Services we do</h3>' if ba else '') + '<div class="svl-grid">' + ''.join(
    '<a class="svl-i" href="%s"><span class="svl-ic"><svg class="ico"><use href="#i-%s"/></svg></span><span><b>%s</b><small>%s</small></span>'
    '<svg class="ico svl-ph"><use href="#i-phone"/></svg></a>' % (PH, ic, t, d) for t, d, ic in SVC)
    + '</div><p class="svl-more">Don\'t see it? <a href="%s">Call (425) 493-4140</a> and ask.</p></div>' % PH)
h = h[:a] + ('<section class="sec svc2" id="work">\n<div class="wrap">\n<div class="sec-head"><h2>%s</h2><p>%s</p></div>\n%s\n%s\n%s\n</div>\n</section>'
             % ('Our Work' if ba else 'Services We Do',
                'Gas fireplaces are our specialty. Real jobs from our crew, before and after.' if ba else 'Tap any service to call us about it.',
                ba.group(0) if ba else '', svl, brands.group(0))) + h[b:]
_e = h.rindex('</style>')
h = h[:_e] + '''
.svc2 .sec-head{margin-bottom:22px}
.svc2 .brands{margin-top:26px}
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
''' + h[_e:]

# ---------- FAQ: the 7 most relevant ----------
for q in ('How do I get scheduled?', 'Are you really a local company?', 'Do you work on condo and townhome fireplaces?',
          'Who should be home for the visit?', 'Is a smell normal the first time we turn it on in the fall?'):
    h, k = re.subn(r'<details><summary>%s</summary>.*?</details>\s*' % re.escape(q), '', h, count=1, flags=re.S)
    assert k == 1, q
assert h.count('<details><summary>') == 7, h.count('<details><summary>')
assert 'I smell gas. What should I do?' in h

sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__))); import dropsections
h = dropsections.drop(h)  # owner + map sections removed (owner, Dec 1)
import heroslim
h = heroslim.slim(h, 'Seattle-Area Gas Fireplace Repair', 'Seattle-Area Gas Fireplace Repair', 'Gas Fireplace Repair in ', 'Gas Fireplace Repair in ',
                  'Get It Working Again. No Surprise Bill.', 'Free visual inspection. Written price first.')
# the preview-only ad-version switcher rewrites the hero on load: keep its default ("repair") in step
for _a, _b in (('b:"Get It Working Again Without a Surprise Bill.",l:"One call books your visit. We look it over for free, and you get a written price before any testing or repair. No pressure."',
                'b:"Get It Working Again. No Surprise Bill.",l:"Free visual inspection. Written price first."'),):
    if _a in h: h = h.replace(_a, _b)
import conv
h = conv.apply(h, ['Burner &amp; flame', 'Pilot &amp; ignition', 'Logs &amp; embers', 'Glass &amp; gasket', 'Vent &amp; vent cap', 'Gas valve &amp; controls', 'Remote &amp; switch', 'Blower fan', 'Soot &amp; odor signs'], 'Turning on your gas fireplace this season? Have it checked first.')
import ux2
h = ux2.apply(h)
h = ux2.reorder(h)
h = ux2.cards(h)
# gas hero on phones: call buttons fully on the first screen (owner goal), also with the winter line on top
_e = h.rindex('</style>'); h = h[:_e] + '@media (max-width:640px){html[data-font] .hero .h1a{font-size:clamp(2rem,9.2vw,2.4rem);line-height:1.02}html[data-font] .hero .h1b{font-size:clamp(1rem,5vw,1.35rem);white-space:normal}html .hero .wrap{padding-top:calc(55.86vw - 56px)}html .hero-copy{gap:8px}}@media (max-width:640px) and (max-height:600px){html .hero .wrap{padding-top:calc(55.86vw - 96px)}html[data-font] .hero .h1a{font-size:1.75rem}}' + h[_e:]
open(out, 'w', encoding='utf-8').write(h)
print('gas page: %d bytes' % len(h))
