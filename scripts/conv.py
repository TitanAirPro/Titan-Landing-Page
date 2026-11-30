"""Owner, Dec 1 (from the competitor study): two buttons side by side in the hero, a "What we check" checklist
that sets up on-the-spot approvals, a named No-Mess Guarantee, "licensed, bonded & insured", and one small
seasonal safety line. No timing promises, no prices, no third-party certifications (Titan has none)."""
import re

CHECK_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.2 4.2L19 7" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def apply(h, checks, season_line):
    def rep(a, b, n=1):
        nonlocal h
        assert h.count(a) == n, (h.count(a), a[:70])
        h = h.replace(a, b)

    # 1) hero: Call + Book Online side by side (replaces the text link)
    i = h.index('<div class="hero-cta">'); j = h.index('</div>', i)
    seg = h[i:j]
    seg, k = re.subn(r'(<a class="btn btn-call btn-big" href="tel:\+14254934140">.*?</a>)',
                     r'<div class="hero-btns">\1<a class="btn btn-book" href="#book"><span class="l1">Book Online</span><span class="l2">Pick a time</span></a></div>', seg, count=1, flags=re.S)
    assert k == 1
    seg, k = re.subn(r'\s*<a class="cb-link" href="#book">[^<]*</a>', '', seg, count=1); assert k == 1
    h = h[:i] + seg + h[j:]

    # 2) trust strip: No-Mess Guarantee (the written price is already in the first item); bonded
    rep('<span>Upfront price<small>In writing, before any work</small></span>', '<span>No-Mess Guarantee<small>Floors covered, cleaned up after</small></span>')
    rep('<span>Licensed &amp; insured<small>Lic. ', '<span>Licensed, bonded &amp; insured<small>L&amp;I Lic. ')
    rep('<li><span class="x">✕</span><div><strong>We never leave a mess.</strong><span>Floor protection on every job. We leave it cleaner than we found it.',
        '<li><span class="x">✕</span><div><strong>We never leave a mess. That\'s our No-Mess Guarantee.</strong><span>Floor protection on every job. We leave it cleaner than we found it.')

    # 3) "What we check" + what you get, inside the steps section (sets up yes-on-the-spot)
    block = ('<div class="wwc">'
             '<p class="wwc-season">%s</p>'
             '<h3>What We Check on Your Visit</h3>'
             '<ul class="wwc-list">%s</ul>'
             '<div class="wwc-get"><b>You get:</b> photos of anything we find, an honest explanation, and a written price. '
             'Approve the work right there, or take your time to decide. No pressure.</div>'
             '<p class="wwc-badge"><span>No-Mess Guarantee</span> Floors covered, cleaned up after, every visit.</p>'
             '</div>') % (season_line, ''.join('<li>%s%s</li>' % (CHECK_SVG, c) for c in checks))
    i = h.index('<section class="sec cream" id="call">'); j = h.index('</section>', i)
    k = h.rindex('</div>\n</div>', i, j)
    h = h[:k] + block + '\n' + h[k:]

    _e = h.rindex('</style>')
    h = h[:_e] + '''
/* hero: two buttons */
.hero-btns{display:grid;grid-template-columns:1.55fr 1fr;gap:10px;width:100%;max-width:520px}
.hero-btns .btn-call{width:100%}
.btn-book{display:grid;align-content:center;justify-items:center;gap:3px;text-decoration:none;border:2px solid rgba(255,255,255,.75);border-radius:14px;color:#fff;background:rgba(255,255,255,.06);padding:10px 12px;transition:background .15s,border-color .15s}
.btn-book:hover{background:rgba(255,255,255,.14);border-color:#fff}
.btn-book .l1{font:700 1.15rem/1.1 var(--display)}.btn-book .l2{font:500 .8rem/1 var(--body);color:#c9d2e3}
@media (max-width:640px){.hero-btns{grid-template-columns:1.6fr 1fr;gap:8px}.hero-cta .hero-btns .btn-big .l1{font-size:1.18rem}.hero-btns .btn-big .l2{font-size:.72rem}.btn-book .l1{font-size:1rem}.btn-book .l2{font-size:.7rem}}
/* what we check */
.wwc{margin:30px auto 0;max-width:820px;background:#fff;border:1px solid var(--cream-line);border-radius:18px;padding:26px 28px;box-shadow:0 20px 40px -30px rgba(29,49,87,.45)}
.wwc-season{margin:0 0 6px;font:italic 500 .92rem/1.4 var(--body);color:var(--muted);text-align:center}
.wwc h3{margin:0 0 16px;text-align:center;font:700 1.35rem/1.2 var(--display);color:var(--navy)}
.wwc-list{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:10px 18px}
.wwc-list li{display:flex;align-items:center;gap:9px;font:600 .95rem/1.3 var(--body);color:var(--navy)}
.wwc-list svg{width:20px;height:20px;flex:none;color:#fff;background:var(--orange);border-radius:50%;padding:3px;box-sizing:border-box}
.wwc-get{margin-top:18px;padding:14px 16px;border-radius:12px;background:var(--cream);font-size:.95rem;line-height:1.5;color:var(--text);text-align:center}
.wwc-get b{color:var(--navy)}
.wwc-badge{margin:14px 0 0;text-align:center;font-size:.9rem;color:var(--muted)}
.wwc-badge span{display:inline-block;margin-right:6px;padding:4px 10px;border-radius:999px;background:var(--navy);color:#fff;font:700 .78rem/1.3 var(--body);letter-spacing:.02em}
@media (max-width:860px){.wwc-list{grid-template-columns:1fr 1fr}}
@media (max-width:640px){.wwc{padding:22px 18px}.wwc h3{font-size:1.2rem}.wwc-list{gap:9px 12px}.wwc-list li{font-size:.88rem}}
''' + h[_e:]
    return h
