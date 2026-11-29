"""Owner, Dec 1: a calmer, shorter hero so the call button shows on the first phone screen.
One-line kicker, short gold line, one-line offer, number-only button, one short note line."""
import re


def slim(h, kicker_old, kicker_new, city_old, city_new, h1b_new, lede_new):
    def rep(a, b, n=1):
        nonlocal h
        assert h.count(a) == n, (h.count(a), a[:60])
        h = h.replace(a, b)
    rep('<p class="kicker">%s</p>' % kicker_old, '<p class="kicker">%s</p>' % kicker_new)
    rep('var x="%s"+c' % city_old, 'var x="%s"+c' % city_new)
    h, k = re.subn(r'<span class="h1b">[^<]*</span>', '<span class="h1b">%s</span>' % h1b_new, h, count=1); assert k == 1
    h, k = re.subn(r'<p class="lede">.*?</p>', '<p class="lede">%s</p>' % lede_new, h, count=1, flags=re.S); assert k == 1
    # hero button: just the number (fits one line on every phone)
    i = h.index('<div class="hero-cta">'); j = h.index('</div>', i)
    seg = h[i:j]
    seg, k = re.subn(r'(</svg>)Call (\(425\) 493-4140)</span>', r'\1\2</span>', seg, count=1); assert k == 1
    seg, k = re.subn(r'<span>Free visual inspection</span>', '', seg, count=1); assert k == 1
    h = h[:i] + seg + h[j:]
    _e = h.rindex('</style>')
    h = h[:_e] + '''
.hero .lede{font-weight:600;color:#fff}
@media (max-width:640px){
  .hero-copy{gap:9px}
  .hero .lede{font-size:.98rem}
  .hero-cta .btn-big .l1{font-size:1.55rem;white-space:nowrap}
  .hero .cta-note{font-size:.8rem}
  .hero-proof{margin-top:2px}
}
''' + h[_e:]
    return h
