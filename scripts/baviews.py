"""Plain before/after photos (no interaction), shared by both Titan pages.
Each pair shows its two photos side by side at the same height; column widths follow
each photo's own width, so nothing is cropped."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))


def pairs(key, img_dir):
    J = json.load(open(os.path.join(HERE, 'beforeafter.json'), encoding='utf-8'))
    return [p for p in J.get(key, []) if os.path.exists(os.path.join(img_dir, p['before'])) and os.path.exists(os.path.join(img_dir, p['after']))]


def html(ps):
    return '<div class="bas">' + ''.join(
        '<figure class="bas-job"><div class="bas-pair" style="grid-template-columns:%dfr %dfr">'
        '<div class="bas-ph" style="aspect-ratio:%d/%d"><img src="img/%s" alt="%s, before" loading="lazy"><span class="ba-tag ba-tb">Before</span></div>'
        '<div class="bas-ph" style="aspect-ratio:%d/%d"><img src="img/%s" alt="%s, after" loading="lazy"><span class="ba-tag ba-ta">After</span></div>'
        '</div><figcaption>%s</figcaption></figure>'
        % (p['bw'], p['aw'], p['bw'], p['h'], p['before'], p['label'], p['aw'], p['h'], p['after'], p['label'], p['label'].replace('&', '&amp;'))
        for p in ps) + '</div>'


CSS = '''
.bas{display:grid;grid-template-columns:repeat(2,1fr);gap:22px 26px;max-width:1000px;margin:0 auto 38px}
.bas-job{margin:0}
.bas-job:last-child:nth-child(odd){grid-column:1/-1;width:calc(50% - 13px);justify-self:center}
.bas-pair{display:grid;gap:6px}
.bas-ph{position:relative;border-radius:12px;overflow:hidden;background:#0c1528}
.bas-ph img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block}
.ba-tag{position:absolute;top:10px;font:700 .72rem/1 var(--body);letter-spacing:.06em;text-transform:uppercase;color:#fff;background:rgba(16,28,51,.7);padding:6px 9px;border-radius:6px;pointer-events:none}
.ba-tb{left:10px}.ba-ta{right:10px;background:rgba(255,122,28,.9)}
.bas-job figcaption{margin-top:9px;text-align:center;font:700 1rem/1.3 var(--display);color:var(--navy)}
@media (max-width:640px){.bas{grid-template-columns:1fr;gap:20px}.bas-job:last-child:nth-child(odd){width:auto;justify-self:stretch}}
'''
