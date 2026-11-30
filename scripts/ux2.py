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
    h = h.replace(o, o + '<p class="mbar-rate" aria-label="Rated 4.9 out of 5 from 849 reviews"><span aria-hidden="true">★★★★★</span> <b>4.9</b> · 849 reviews</p>\n')
    _e = h.rindex('</style>')
    h = h[:_e] + '.mbar-rate{margin:-2px 0 6px;text-align:center;font:600 .8rem/1 var(--body);color:var(--muted)}.mbar-rate span{color:#f5a623;letter-spacing:.06em}.mbar-rate b{color:var(--navy)}\n' + h[_e:]
    # owner, Dec 1: two 'We never...' lines not needed
    for t in ("We never push you to decide.", "We never leave a mess. That's our No-Mess Guarantee."):
        h, k = re.subn(r'<li><span class="x">✕</span><div><strong>%s</strong>.*?</li>\n?' % re.escape(t), '', h, count=1, flags=re.S); assert k == 1, t
    if hero_img:
        assert h.count('img/tech-fireplace.jpg') == 4
        h = h.replace('<link rel="preload" as="image" href="img/tech-fireplace.jpg"', '<link rel="preload" as="image" href="%s"' % hero_img)
        h, k = re.subn(r'url\("img/tech-fireplace\.jpg"\)', 'url("%s")' % hero_img, h); assert k == 2
    return h
