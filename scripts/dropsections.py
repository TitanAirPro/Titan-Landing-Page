"""Owner, Dec 1: remove the owner section ("My Name Is on Every Job") and the Where We Work map section
from both Titan pages, plus the map's scripts (nothing left to draw)."""
import re


def drop(h):
    i = h.index('<div class="wrap owner">'); a = h.rfind('<section', 0, i); b = h.index('</section>', i) + len('</section>')
    h = h[:a] + h[b:].lstrip('\n')
    h, k = re.subn(r'<section class="sec area" id="area">.*?</section>\s*', '', h, count=1, flags=re.S); assert k == 1
    h, k = re.subn(r'<script>/\* @preserve\n \* Leaflet.*?</script>\s*<script>window\.__TITAN_MAPDATA__=.*?</script>\s*'
                   r'<script>\(function\(\)\{\nvar f=document\.querySelector\(\'\.area-mapw\'\).*?</script>\s*', '', h, count=1, flags=re.S)
    assert k == 1
    assert 'wrap owner' not in h and 'id="area"' not in h and '__TITAN_MAPDATA__' not in h
    return h
