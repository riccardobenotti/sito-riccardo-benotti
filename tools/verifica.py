"""Controlli sul sito generato in public/, da eseguire dopo `python3 src/build.py`.
Gira anche nel workflow di GitHub prima della pubblicazione: se trova un errore, la pubblicazione si ferma
e resta online la versione precedente. Uso: python3 tools/verifica.py"""
import collections, json, pathlib, re, sys
from html.parser import HTMLParser
from xml.etree import ElementTree as ET

PUB = pathlib.Path(__file__).resolve().parent.parent / 'public'
SITE = 'https://riccardobenotti.it'
VUOTI = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr'}
err = collections.defaultdict(list)


class Pagina(HTMLParser):
    def __init__(self):
        super().__init__()
        self.pila, self.sbilanciati, self.ids, self.a, self.img, self.link = [], [], [], [], [], []
        self.ld, self._ld, self.h1, self.lang, self.csp = [], False, 0, None, False

    def handle_starttag(self, t, attrs):
        d = dict(attrs)
        if t not in VUOTI:
            self.pila.append(t)
        if 'id' in d: self.ids.append(d['id'])
        if t == 'html': self.lang = d.get('lang')
        if t == 'h1': self.h1 += 1
        if t == 'a': self.a.append(d)
        if t == 'img': self.img.append(d)
        if t == 'link': self.link.append(d)
        if t == 'meta' and d.get('http-equiv') == 'Content-Security-Policy': self.csp = True
        if t == 'script' and d.get('type') == 'application/ld+json': self._ld = True

    def handle_endtag(self, t):
        if t in VUOTI:
            return
        if self.pila and self.pila[-1] == t:
            self.pila.pop()
        elif t in ('b', 'i', 'em', 'strong', 'a', 'span', 'div', 'section', 'article', 'nav', 'ul', 'ol', 'figure', 'h1', 'h2', 'h3', 'h4'):
            self.sbilanciati.append(t)  # tag chiuso fuori ordine: marcatura incrociata o non chiusa
            if t in self.pila:
                while self.pila and self.pila.pop() != t:
                    pass
        if t == 'script': self._ld = False

    def handle_data(self, x):
        if self._ld: self.ld.append(x)


pagine = {}
for f in sorted(PUB.rglob('*.html')):
    if f.name.startswith('google'):
        continue
    rel = '/' + f.relative_to(PUB).as_posix()
    pagine[rel[:-10] if rel.endswith('/index.html') else rel] = f

esiste = lambda u: (PUB / u.lstrip('/')).is_file() or (PUB / u.lstrip('/') / 'index.html').is_file()
lette = {}
for url, f in pagine.items():
    p = Pagina(); p.feed(f.read_text(encoding='utf-8')); lette[url] = p
    if p.sbilanciati: err['tag chiusi fuori ordine'].append((url, p.sbilanciati[:4]))
    if p.h1 != 1: err['numero di h1 diverso da 1'].append((url, p.h1))
    if not p.lang: err['manca lang'].append(url)
    if not p.csp: err['manca la Content-Security-Policy'].append(url)
    doppi = [i for i, n in collections.Counter(p.ids).items() if n > 1]
    if doppi: err['id ripetuti'].append((url, doppi[:3]))
    for im in p.img:
        if 'alt' not in im: err['immagine senza alt'].append((url, im.get('src')))
        s = (im.get('src') or '').split('?')[0]
        if s.startswith('/') and not (PUB / s.lstrip('/')).is_file(): err['immagine mancante'].append((url, s))
    for a in p.a:
        h = a.get('href') or ''
        if 'vaticannews.va' in h and '/filo/' in url: err['link a vaticannews.va nel Filo'].append((url, h))
        if h.startswith('/'):
            u, _, anc = h.partition('#'); u = u.split('?')[0]
            if u and not esiste(u): err['link interno rotto'].append((url, h))
        elif h.startswith('#') and len(h) > 1 and h[1:] not in p.ids:
            err['ancora inesistente'].append((url, h))
    for blocco in p.ld:
        try: json.loads(blocco)
        except ValueError as e: err['dati strutturati non validi'].append((url, str(e)[:60]))
    if url != '/404.html':
        can = [l.get('href') for l in p.link if l.get('rel') == 'canonical']
        if can != [SITE + url]: err['canonical diverso dall\'indirizzo'].append((url, can))
        p.alt = {l.get('hreflang'): l.get('href') for l in p.link if l.get('rel') == 'alternate' and l.get('hreflang')}

for url, p in lette.items():  # hreflang: ogni versione deve rimandare all'altra
    for lingua, h in getattr(p, 'alt', {}).items():
        u = h[len(SITE):]
        if u not in lette: err['hreflang verso pagina inesistente'].append((url, h))
        elif lingua in ('it', 'en') and SITE + url not in lette[u].alt.values(): err['hreflang non reciproco'].append((url, h))

ns = {'s': 'http://www.sitemaps.org/schemas/sitemap/0.9'}
in_sitemap = {e.find('s:loc', ns).text[len(SITE):] for e in ET.parse(PUB / 'sitemap.xml').getroot().findall('s:url', ns)}
for u in in_sitemap - set(pagine): err['sitemap: pagina inesistente'].append(u)
for u in set(pagine) - in_sitemap - {'/404.html', '/newsletter/controlla-la-posta/', '/newsletter/benvenuto/'}: err['pagina fuori dalla sitemap'].append(u)
for feed in ('filo/feed.xml', 'en/filo/feed.xml', 'sitemap-news.xml'):
    try: ET.parse(PUB / feed)
    except ET.ParseError as e: err['XML non valido'].append((feed, str(e)))

if err:
    for k, v in err.items():
        print(f'ERRORE · {k}: {len(v)}')
        for x in v[:5]: print('   ', x)
    sys.exit(1)
print(f'Verifica superata: {len(pagine)} pagine, {len(in_sitemap)} indirizzi in sitemap')
