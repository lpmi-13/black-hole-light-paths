#!/usr/bin/env python3
"""Build the site's pages from one source file.

src/site.html holds the whole site: the head, the styles, every chapter and the script. This splits it into one page
per chapter, all sharing one stylesheet and one script:

    index.html             1  The picture (with the site's header)
    interstellar/index.html 2 Interstellar
    time/index.html        3  Time
    trip/index.html        4  The trip
    planet/index.html      5  The planet
    dive/index.html        6  The dive
    maths/index.html       7  The maths
    assets/site.css, assets/app.js
    sitemap.xml            each page with the date its content last changed

Links between chapters (href="#id") are pointed at the page that now holds the id. The script finds the elements of
chapters on other pages as stand-ins (BH_STUBS), so it runs unchanged on every page. The dates in sitemap.xml come
from tools/sitemap-dates.json: a page's date moves to today only when its content changes.

Run from the repository root:  python3 tools/build.py
"""
import datetime, hashlib, json, os, re, sys
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://nader-eloshaiker.github.io/black-hole-light-paths/'
SRC = open(os.path.join(ROOT, 'src/site.html'), encoding='utf-8').read()

# ---- the pages, in route order ----
ICONS = {
    # a black hole with its disk bent over the top
    'picture': '<circle cx="12" cy="12" r="3.2" fill="currentColor" stroke="none"/><ellipse cx="12" cy="13" rx="9.5" ry="2.6"/><path d="M5.2 11.2a7 7 0 0 1 13.6 0"/>',
    # a clock
    'millers-planet': '<circle cx="12" cy="12" r="8.5"/><path d="M12 7v5l3.2 2"/>',
    # a ring station turning in space
    'interstellar': '<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="1.8"/><path d="M12 4v6.2M12 13.8V20M4 12h6.2M13.8 12H20"/>',
    # a trajectory falling inwards
    'survive': '<path d="M3.5 5.5c6 0 11 3.5 12.5 9"/><path d="M13.6 13.4l2.6 2.4 1.4-3.3"/><circle cx="18.5" cy="18.5" r="2" fill="currentColor" stroke="none"/>',
    # a planet with a wave across it
    'planet': '<circle cx="12" cy="12" r="8.5"/><path d="M4.2 13.2c1.9-1.6 3.9-1.6 5.8 0s3.9 1.6 5.8 0 2.9-1.3 4-.6"/>',
    # a small craft falling straight down into a hole
    'dive-chapter': '<ellipse cx="12" cy="18" rx="8.5" ry="2.4"/><circle cx="12" cy="17.6" r="2.2" fill="currentColor" stroke="none"/><path d="M12 3.5v8.5"/><path d="M9.2 9.4l2.8 2.8 2.8-2.8"/>',
    # an integral sign
    'maths': '<path d="M15.5 4.5c-1.6-.8-3.3 0-3.6 2l-1.8 11c-.3 2-2 2.8-3.6 2"/><path d="M8.5 11.5h6"/>',
}
PAGES = [
    dict(id='picture', slug='', nav='The picture',
         title=None, desc=None,  # the root keeps the source's own title and description
         blurb='Trace light around a spinning black hole, and see the far side of the disk bent over and under it.'),
    dict(id='interstellar', slug='interstellar/', nav='Interstellar',
         title='Interstellar Explained: Why Gargantua Looks Like That · Black Hole Light Paths',
         desc='Why Interstellar&#39;s Gargantua has a halo over the top and an arch underneath, why an hour on Miller&#39;s planet costs seven years, and why that needs a black hole spinning almost as fast as physics allows.',
         blurb='Why Gargantua looks the way it does, and why it has to spin so fast.'),
    dict(id='millers-planet', slug='time/', nav='Time',
         title='Time Dilation Near a Black Hole: Miller&#39;s Planet · Black Hole Light Paths',
         desc='Watch clocks near a black hole run slow, live. See why an hour on Interstellar&#39;s Miller&#39;s planet costs seven years, and how deep you must go to lose that time.',
         blurb='Watch clocks drift apart, and see why an hour on Miller&#8217;s planet costs seven years.'),
    dict(id='survive', slug='trip/', nav='The trip',
         title='Could You Survive a Trip to Miller&#39;s Planet? · Black Hole Light Paths',
         desc='Could a crew survive the trip to Miller&#39;s planet? The slingshot in, the disk&#39;s X-rays and heat, and tidal forces up close.',
         blurb='Gravity, X-rays and heat on the way in, one leg at a time.'),
    dict(id='planet', slug='planet/', nav='The planet',
         title='Life on Miller&#39;s Planet: Why It Never Falls In, and Its Giant Waves · Black Hole Light Paths',
         desc='Why Miller&#39;s planet never falls into Gargantua, why a black hole is no cosmic vacuum cleaner, and how its tides raise kilometre-tall waves in knee-deep water.',
         blurb='Why the planet never falls in, and what raises its kilometre-tall waves.'),
    dict(id='dive-chapter', slug='dive/', nav='The dive',
         title='Falling Into a Black Hole: Cooper&#39;s Dive Into Gargantua · Black Hole Light Paths',
         desc='Ride along as Cooper falls into Gargantua, ray-traced live from the Ranger: what he sees ahead and behind, and how the Endurance sees him redden, fade and freeze.',
         blurb='Ride along as Cooper falls into Gargantua, and see what the Endurance sees of him.'),
    dict(id='maths', slug='maths/', nav='The maths',
         title='The Maths of a Spinning Black Hole · Black Hole Light Paths',
         desc='The equations behind the simulator: Kerr light paths, clock rates, orbits and tidal forces around a spinning black hole, with sources and where the page simplifies.',
         blurb='The formulas behind every picture, clock and orbit, with their sources.'),
]
# anchors that moved off a page: old page id -> {old anchor: new anchor}; links to them are sent on
MOVED = {'survive': {'leg4': 'stay-in-orbit'}, 'interstellar': {'why-waves': 'why-waves'}}
# each FAQ answer lives on the page that explains it
FAQ_PAGE = {'look like that': 'interstellar', 'seven years': 'interstellar', 'realistic': 'interstellar', 'waves on': 'planet',
            'spaghettified': 'survive', 'X-rays': 'survive', 'Sun became': 'planet', 'light slow down': 'millers-planet'}


def fail(msg):
    sys.exit('build: ' + msg)


# ---- cut the source into its parts ----
def between(s, a, b, start=0):
    i = s.index(a, start) + len(a)
    return s[i:s.index(b, i)], i


head = SRC[SRC.index('<head>') + 6:SRC.index('</head>')]
css_m = re.search(r'<style>\n(/\* Layout:.*?)</style>\n', head, re.S) or fail('main <style> not found')
CSS = css_m.group(1)
head = head.replace(css_m.group(0), '')
body = SRC[SRC.index('<body>') + 6:SRC.index('</body>')]
js_i = body.rindex('<script>\n')
JS = body[js_i + 9:body.rindex('</script>')]
body = body[:js_i]
noscript = re.search(r'<noscript>.*?</noscript>', body, re.S).group(0)
header = re.search(r'\n  <header>.*?</header>\n', body, re.S).group(0)
footer = re.search(r'\n  <footer class="site-foot">.*?</footer>\n', body, re.S).group(0)
ldjson = re.findall(r'<script type="application/ld\+json">\n(.*?)\n</script>\n', head, re.S)
head = re.sub(r'<script type="application/ld\+json">\n.*?\n</script>\n', '', head, flags=re.S)


def sections(s):
    """top-level chapter sections, matched by depth (sections nest)"""
    out = {}
    for m in re.finditer(r'\n  <section class="[^"]*chapter[^"]*" id="([^"]+)"', s):
        i = m.start() + 1
        depth, j = 0, i
        for t in re.finditer(r'<(/?)section\b', s[i:]):
            depth += -1 if t.group(1) else 1
            if depth == 0:
                j = i + t.end() + s[i + t.end():].index('>') + 1
                break
        out[m.group(1)] = s[i:j]
    return out


SECS = sections(body)
for p in PAGES:
    if p['id'] not in SECS:
        fail('chapter #%s not found' % p['id'])
# the SVG symbols live in one chapter but are used on several pages: put them on every page
sprite_m = re.search(r'\n    <svg width="0" height="0" style="position:absolute".*?</svg>', SECS['survive'], re.S) or fail('sprite not found')
SPRITE = sprite_m.group(0).strip()
SECS['survive'] = SECS['survive'].replace(sprite_m.group(0), '')


# ---- every element with an id: which page holds it, and its start tag (for the script's stand-ins) ----
class Ids(HTMLParser):
    VOID = {'input', 'br', 'img', 'hr', 'meta', 'link', 'source', 'wbr', 'col', 'area', 'base', 'embed', 'track'}

    def __init__(self, text):
        super().__init__(convert_charrefs=False)
        self.text, self.found, self.open = text, {}, []
        self.lines = [0]
        for ln in text.split('\n'):
            self.lines.append(self.lines[-1] + len(ln) + 1)
        self.feed(text)

    def off(self):
        ln, col = self.getpos()
        return self.lines[ln - 1] + col

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        start = self.off()
        tag_text = self.get_starttag_text()
        if tag in self.VOID:
            if a.get('id'):
                self.found[a['id']] = (tag, tag_text, tag_text)
            return
        self.open.append((tag, a.get('id'), start, tag_text))

    def handle_startendtag(self, tag, attrs):
        a = dict(attrs)
        if a.get('id'):
            t = self.get_starttag_text()
            self.found[a['id']] = (tag, t, t)

    def handle_endtag(self, tag):
        for k in range(len(self.open) - 1, -1, -1):
            if self.open[k][0] == tag:
                t, i, start, tag_text = self.open[k]
                del self.open[k:]
                if i:
                    end = self.off() + len('</%s>' % tag)
                    self.found[i] = (t, tag_text, self.text[start:end])
                return


WHERE = {}   # id -> page id
STUBS = {}
for p in PAGES:
    for i, (tag, start, full) in Ids(SECS[p['id']]).found.items():
        WHERE[i] = p['id']
        # a chooser keeps its options, so reading its value still works; everything else needs only its start tag
        STUBS[i] = full if tag == 'select' else start
for i, (tag, start, full) in Ids(header + footer + SPRITE).found.items():
    STUBS.setdefault(i, full if tag == 'select' else start)
for p in PAGES:
    WHERE[p['id']] = p['id']
BY_ID = {p['id']: p for p in PAGES}


def base(p):
    return '' if not p['slug'] else '../'


def href_to(p, q, anchor=None):
    """link from page p to page q, at anchor if given"""
    path = (base(p) + q['slug']) or './'
    if q is p:
        path = ''
    return path + ('#' + anchor if anchor else '') or './'


def relink(p, html):
    def fix(m):
        anchor = m.group(1)
        q = BY_ID.get(WHERE.get(anchor))
        if not q or q is p:
            return m.group(0)
        return 'href="%s"' % href_to(p, q, None if anchor == q['id'] else anchor)
    html = re.sub(r'href="#([^"]+)"', fix, html)
    html = html.replace('href="privacy.html"', 'href="%sprivacy.html"' % base(p))
    return html


def heading(p):
    m = re.search(r'<h2 id="[^"]+">(.*?)</h2>', SECS[p['id']])
    return m.group(1)


def route(p):
    k = PAGES.index(p)
    items = []
    for j, q in enumerate(PAGES):
        cls = ' class="here"' if q is p else ' class="done"' if j < k else ''
        cur = ' aria-current="page"' if q is p else ''
        items.append('<li%s><a href="%s"%s><span class="stop"><svg viewBox="0 0 24 24" aria-hidden="true">%s</svg></span>'
                     '<span class="lab"><i>%02d</i><span>%s</span></span></a></li>'
                     % (cls, href_to(p, q) or './', cur, ICONS[q['id']], j + 1, q['nav']))
    return ('  <nav class="route" aria-label="Pages">\n'
            '    <a class="route-home" href="%s"><b>Black Hole</b><span>Light Paths</span></a>\n'
            '    <ol>%s</ol>\n'
            '    <p class="route-count" aria-hidden="true">Stop <b>%02d</b> of %02d · %s</p>\n'
            '  </nav>\n') % (href_to(p, PAGES[0]) or './', ''.join(items), k + 1, len(PAGES), p['nav'])


def onward(p):
    k = PAGES.index(p)
    out = []
    if k > 0:
        q = PAGES[k - 1]
        out.append('<a class="prev%s" href="%s"><small>&#8592; Back to stop %02d</small><b>%s</b></a>'
                   % ('' if k < len(PAGES) - 1 else '', href_to(p, q), k, heading(q)))
    if k < len(PAGES) - 1:
        q = PAGES[k + 1]
        out.append('<a class="next%s" href="%s"><small>Next stop · %02d of %02d</small><b>%s</b><span>%s</span></a>'
                   % ('' if k > 0 else ' only', href_to(p, q), k + 2, len(PAGES), heading(q), q['blurb']))
    else:
        out.append('<a class="next" href="%s"><small>Back to the start · 01 of %02d</small><b>%s</b><span>%s</span></a>'
                   % (href_to(p, PAGES[0]), len(PAGES), heading(PAGES[0]), PAGES[0]['blurb']))
    return '  <nav class="onward" aria-label="Next page">\n    %s\n  </nav>\n' % '\n    '.join(out)


def page_head(p):
    h = head
    url = SITE + p['slug']
    if p['title']:
        h = re.sub(r'<title>.*?</title>', '<title>%s</title>' % p['title'], h)
        h = re.sub(r'(<meta name="description" content=")[^"]*', r'\g<1>' + p['desc'], h)
        for k in ('og:title', 'twitter:title'):
            h = re.sub(r'(<meta (?:property|name)="%s" content=")[^"]*' % k, r'\g<1>' + p['title'].split(' · ')[0], h)
        for k in ('og:description', 'twitter:description'):
            h = re.sub(r'(<meta (?:property|name)="%s" content=")[^"]*' % k, r'\g<1>' + p['desc'], h)
    h = re.sub(r'(<link rel="canonical" href=")[^"]*', r'\g<1>' + url, h)
    h = re.sub(r'(<meta property="og:url" content=")[^"]*', r'\g<1>' + url, h)
    for a in ('favicon.ico', 'favicon.svg', 'assets/apple-touch-icon.png'):
        h = h.replace('href="%s"' % a, 'href="%s%s"' % (base(p), a))
    # structured data: the app on the home page; each page names its place on the route; FAQ answers where they are
    ld = []
    if not p['slug']:
        ld.append(ldjson[0])
    else:
        ld.append(json.dumps({'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Black Hole Light Paths', 'item': SITE},
            {'@type': 'ListItem', 'position': 2, 'name': re.sub('<[^>]+>|&#8217;', lambda m: "'" if m.group(0) == '&#8217;' else '', heading(p)),
             'item': SITE + p['slug']}]}, indent=2))
    faq = json.loads(ldjson[1])
    qs = [q for q in faq['mainEntity'] if any(k in q['name'] and FAQ_PAGE[k] == p['id'] for k in FAQ_PAGE)]
    if qs:
        faq['mainEntity'] = qs
        ld.append(json.dumps(faq, indent=2, ensure_ascii=False))
    h = h.rstrip('\n') + '\n' + ''.join('<script type="application/ld+json">\n%s\n</script>\n' % x for x in ld)
    return h


def build():
    css = CSS
    js = 'window.BH_STUBS = %s;\n%s' % (json.dumps(STUBS, ensure_ascii=False, separators=(',', ':')), JS)
    ver = lambda t: hashlib.sha1(t.encode()).hexdigest()[:10]
    cssv, jsv = ver(css), ver(js)
    os.makedirs(os.path.join(ROOT, 'assets'), exist_ok=True)
    open(os.path.join(ROOT, 'assets/site.css'), 'w', encoding='utf-8').write(css)
    open(os.path.join(ROOT, 'assets/app.js'), 'w', encoding='utf-8').write(js)
    # old single-page links (#survive, #maths, ...) still work: the home page sends them on
    legacy = {i: BY_ID[w]['slug'] + ('' if i == w else '#' + i) for i, w in WHERE.items() if w != 'picture'}
    for moves in MOVED.values():
        for old, new in moves.items():
            legacy.setdefault(old, BY_ID[WHERE[new]]['slug'] + '#' + new)
    redirect = ('<script>(function(){var m=%s,h=decodeURIComponent(location.hash.slice(1));'
                'if(h&&m[h]!==undefined)location.replace(m[h]);})();</script>\n'
                % json.dumps(legacy, separators=(',', ':')))
    out = {}
    for p in PAGES:
        sec = SECS[p['id']]
        if p['slug']:   # the chapter's heading is the page's heading
            sec = re.sub(r'<h2( id="[^"]+")>(.*?)</h2>', r'<h1\1>\2</h1>', sec, count=1)
        moved = {old: href_to(p, BY_ID[WHERE[new]], new) for old, new in MOVED.get(p['id'], {}).items()}
        here_redirect = ('<script>(function(){var m=%s,h=location.hash.slice(1);if(m[h])location.replace(m[h]);})();</script>\n'
                         % json.dumps(moved, separators=(',', ':'))) if moved else ''
        html = ('<!doctype html>\n<html lang="en">\n<head>%s<link rel="stylesheet" href="%sassets/site.css?v=%s">\n%s</head>\n'
                '<body>\n%s\n%s\n<main class="wrap">\n%s%s  %s\n%s%s</main>\n'
                '<script src="%sassets/app.js?v=%s"></script>\n</body>\n</html>\n') % (
            page_head(p), base(p), cssv, redirect if not p['slug'] else here_redirect,
            noscript, SPRITE, route(p), relink(p, header.lstrip('\n')) if not p['slug'] else '',
            relink(p, sec).strip(), onward(p), relink(p, footer.lstrip('\n')), base(p), jsv)
        path = os.path.join(ROOT, p['slug'], 'index.html')
        os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, 'w', encoding='utf-8').write(html)
        out[p['slug']] = re.sub(r'\?v=[0-9a-f]+', '', html)
    out['privacy.html'] = open(os.path.join(ROOT, 'privacy.html'), encoding='utf-8').read()
    # sitemap: a page's date changes only when its content does
    dates_f = os.path.join(ROOT, 'tools/sitemap-dates.json')
    dates = json.load(open(dates_f)) if os.path.exists(dates_f) else {}
    today = datetime.date.today().isoformat()
    for k, html in out.items():
        h = hashlib.sha1(html.encode()).hexdigest()
        if dates.get(k, {}).get('hash') != h:
            dates[k] = {'hash': h, 'lastmod': today}
    json.dump(dates, open(dates_f, 'w'), indent=2, sort_keys=True)
    urls = ''.join('  <url>\n    <loc>%s%s</loc>\n    <lastmod>%s</lastmod>\n  </url>\n' % (SITE, k, dates[k]['lastmod']) for k in out)
    open(os.path.join(ROOT, 'sitemap.xml'), 'w').write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s</urlset>\n' % urls)
    print('built %d pages; %d ids; stand-ins %.1f KB' % (len(PAGES), len(WHERE), len(json.dumps(STUBS)) / 1024))


build()
