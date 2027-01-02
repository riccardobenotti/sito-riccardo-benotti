#!/usr/bin/env python3
"""Genera il sito statico di Riccardo Benotti in public/.

Uso: python3 src/build.py
Le puntate del filo stanno in data/filo.json (testo così come esce su LinkedIn,
con i grassetti Unicode). Le pagine fisse stanno in src/body_it.html e src/body_en.html.
"""
import sys
import json, html, re, os, unicodedata, datetime, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC, PUB = ROOT / 'src', ROOT / 'public'
CFG = json.loads((ROOT / 'data' / 'config.json').read_text())
SITE = CFG['site'].rstrip('/')
LINKEDIN = 'https://www.linkedin.com/in/riccardo-benotti-0a0534362'

exec((SRC / 'filo_lib.py').read_text())  # unb, isbold, tohtml, EMO

MESI = ['gennaio', 'febbraio', 'marzo', 'aprile', 'maggio', 'giugno', 'luglio',
        'agosto', 'settembre', 'ottobre', 'novembre', 'dicembre']
MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July',
          'August', 'September', 'October', 'November', 'December']


def data_it(iso):
    y, m, d = map(int, iso.split('-'))
    return f'{d} {MESI[m-1]} {y}'


def data_en(iso):
    y, m, d = map(int, iso.split('-'))
    return f'{d} {MONTHS[m-1]} {y}'


# Paesi dei viaggi: sigla -> (nome italiano, nome inglese, Q-id Wikidata). Le bandiere sono in public/img/bandiere/<sigla>.svg.
PAESI = {'uy': ('Uruguay', 'Uruguay', 'Q77'), 'ar': ('Argentina', 'Argentina', 'Q414'), 'pe': ('Perù', 'Peru', 'Q419'),
         'fr': ('Francia', 'France', 'Q142'), 'es': ('Spagna', 'Spain', 'Q29'), 'mc': ('Principato di Monaco', 'Monaco', 'Q235'),
         'dz': ('Algeria', 'Algeria', 'Q262'), 'cm': ('Camerun', 'Cameroon', 'Q1009'), 'ao': ('Angola', 'Angola', 'Q916'),
         'gq': ('Guinea Equatoriale', 'Equatorial Guinea', 'Q983'), 'it': ('Italia', 'Italy', 'Q38')}


def bandiera(p, lingua='it'):
    """Bandierina accanto alla data quando il Papa è in viaggio all'estero. Campo "paese" (sigla) in filo.json:
    il paese in cui il Papa si trova nella giornata della puntata (non per annunci e puntate dopo il rientro)."""
    c = p.get('paese')
    if not c:
        return ''
    nome = html.escape(PAESI[c][0 if lingua == 'it' else 1])
    return f'<img class="bandiera" src="/img/bandiere/{c}.svg" width="18" height="12" alt="{nome}" title="{nome}">'


# Colori del paese: bande della bandiera ('v' = bande affiancate, 'h' = bande sovrapposte).
FASCE = {'uy': ('h', [('#FFFFFF', 1), ('#0038A8', 1)] * 4 + [('#FFFFFF', 1)]),
         'ar': ('h', [('#74ACDF', 1), ('#FFFFFF', 1), ('#74ACDF', 1)]),
         'pe': ('v', [('#D91023', 1), ('#FFFFFF', 1), ('#D91023', 1)]),
         'fr': ('v', [('#002654', 1), ('#FFFFFF', 1), ('#CE1126', 1)]),
         'es': ('h', [('#AA151B', 1), ('#F1BF00', 2), ('#AA151B', 1)]),
         'mc': ('h', [('#CE1126', 1), ('#FFFFFF', 1)]),
         'dz': ('v', [('#006233', 1), ('#FFFFFF', 1)]),
         'cm': ('v', [('#007A5E', 1), ('#CE1126', 1), ('#FCD116', 1)]),
         'ao': ('h', [('#CC092F', 1), ('#000000', 1)]),
         'gq': ('h', [('#3E9A00', 1), ('#FFFFFF', 1), ('#E32118', 1)]),
         'it': ('v', [('#009246', 1), ('#FFFFFF', 1), ('#CE2B37', 1)])}


def fascia(c):
    """Gradiente a bande nette con l'orientamento vero della bandiera."""
    verso, segs = FASCE[c]
    tot = sum(w for _, w in segs)
    a, st = 0.0, []
    for col, w in segs:
        b = a + w / tot * 100
        st.append(f'{col} {a:.2f}% {b:.2f}%')
        a = b
    return f'linear-gradient({90 if verso == "v" else 180}deg, ' + ', '.join(st) + ')'


def attr_paese(p):
    c = p.get('paese')
    if not c:
        return ''
    return f' data-paese="{c}" style="--bn:{fascia(c)}"'


def nome_paese(p):
    c = p.get('paese')
    return f'<span class="paese-nome">{html.escape(PAESI[c][0])}</span>' if c else ''


SEGNO_HOME = re.search(r"^SEGNO = '(.*)'$", (pathlib.Path(__file__).parent / 'archivio.py').read_text(), re.M).group(1)
ROME = __import__('zoneinfo').ZoneInfo('Europe/Rome')


def taglia(t, n):
    t = re.sub(r'\s+', ' ', t).strip()
    if len(t) <= n:
        return t
    return t[:n].rsplit(' ', 1)[0].rstrip(',;:.–—') + '…'


def typo(s):
    s = s.replace("'", '’').replace('"', '§')
    out, o = '', True
    for ch in s:
        if ch == '§':
            out += '“' if o else '”'
            o = not o
        else:
            out += ch
    return out


def puntata(p):
    titolo = html.escape(typo(unicodedata.normalize('NFC', unb(p['titolo']))), quote=False)
    paras = [EMO.sub('', typo(x)).strip() for x in p['testo'].split('\n') if x.strip()]
    paras_html = [f'<p>{tohtml(x)}</p>' for x in paras]
    plain = html.unescape(re.sub(r'<[^>]+>', '', paras_html[0])) if paras_html else ''
    # descrizione per i motori di ricerca: l'attacco della puntata, completato con il primo tema se è troppo breve
    desc = typo(p['sintesi']) if p.get('sintesi') else plain
    if p.get('descrizione_seo'):  # descrizione scritta apposta per i motori (es. con i nomi delle persone)
        desc = p['descrizione_seo']
    for altro in paras_html[1:]:
        if len(desc) >= 140:
            break
        desc += ' ' + html.unescape(re.sub(r'<[^>]+>', '', altro))
    titolo_txt = html.unescape(titolo)
    pub = datetime.datetime.fromtimestamp((int(p['urn']) >> 22) / 1000, ROME) if p.get('urn') else None
    return {**p, 'titolo_html': titolo, 'titolo_txt': titolo_txt, 'paras': paras_html, 'sommario': plain,
            'descrizione': taglia(desc, 158),
            'pubblicato': pub.isoformat(timespec='seconds') if pub else (p.get('pubblicato') or datetime.datetime.fromisoformat(p['data'] + 'T19:00:00').replace(tzinfo=ROME).isoformat()),
            'parole': len(re.sub(r'<[^>]+>', ' ', ' '.join(paras_html)).split()),
            'url': f'/filo/{p.get("slug") or p["data"]}/',
            'linkedin': f'https://www.linkedin.com/feed/update/urn:li:activity:{p["urn"]}/' if p.get('urn') else LINKEDIN + '/recent-activity/all/'}


def fonti_html(p):
    if not p.get('fonti'):
        return ''
    li = ''.join(f'<li><a href="{html.escape(u)}">{html.escape(t)}</a></li>' for t, u in p['fonti'])
    return f'<div class="fonti"><span class="label">Fonti</span><ul>{li}</ul></div>'


def credito_foto(p, lang='it'):
    """Riga del credito sotto la foto. Con «credito_ia» (immagini rielaborate con l'IA: testo per lingua) la dicitura è intera e non si premette «Foto»."""
    if p.get('credito_ia'):
        return html.escape(p['credito_ia'][lang])
    return {'it': 'Foto', 'en': 'Photo', 'es': 'Foto'}[lang] + ' ' + html.escape(p['credito'])


def credito_ld(p, lang='it'):
    """Credito nei dati strutturati. Le immagini rielaborate con l'IA sono dichiarate come tali e senza licenza del sito."""
    if p.get('credito_ia'):
        return {"creditText": p['credito_ia'][lang], "digitalSourceType": "https://schema.org/CompositeWithTrainedAlgorithmicMediaDigitalSource"}
    if not p.get('credito'):
        return {}
    return {"creditText": p['credito'], "copyrightNotice": "© " + p['credito'], "creator": {"@type": "Organization", "name": p['credito']},
            "license": SITE + "/crediti/", "acquireLicensePage": SITE + "/crediti/"}


def meta_html(p):
    foto = f'<span>{credito_foto(p)}</span>' if p.get('credito') else ''
    return f'<div class="meta">{foto}<a href="{p["linkedin"]}">Leggi su LinkedIn</a></div>'


def fuoco(p):
    """Punto di ritaglio per le anteprime 3:2. Campo "fuoco" in filo.json (es. "50% 20%"), "intera": true per non ritagliare;
    per le foto verticali, se manca, si tiene la parte alta, dove di solito c'è il volto."""
    if not p.get('foto'):
        return ''
    if p.get('intera'):  # grafiche con testo (es. collage): nessun ritaglio, proporzioni originali
        return ' style="aspect-ratio:auto;height:auto;object-fit:contain"'
    if p.get('fuoco'):
        return f' style="object-position:{p["fuoco"]}"'
    from PIL import Image
    w, h = Image.open(PUB / 'img' / 'filo' / p['foto']).size
    return ' style="object-position:50% 22%"' if h > w * 0.8 else ''


def figura(p, cls='foto', lazy=True, grande=False):
    if not p.get('foto'):
        return ''
    from PIL import Image
    w, h = Image.open(PUB / 'img' / 'filo' / p['foto']).size
    alt = html.escape(p.get('alt') or ('Foto della puntata del ' + data_it(p['data']) + ': ' + p['titolo_txt'])[:180])
    srcset = ''
    if grande:  # puntata del giorno in home: foto larga, con la versione a 1200 px per gli schermi nitidi
        g = p['foto'].rsplit('.', 1)[0] + '-1200.webp'
        if (PUB / 'img' / 'filo' / g).exists():
            gw = Image.open(PUB / 'img' / 'filo' / g).size[0]
            srcset = f' srcset="/img/filo/{p["foto"]} {w}w, /img/filo/{g} {gw}w" sizes="(max-width: 760px) 100vw, 40rem"'
    return (f'<figure class="{cls}"><img src="/img/filo/{p["foto"]}"{srcset} width="{w}" height="{h}" alt="{alt}"'
            + fuoco(p) + (' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"') + '>'
            # immagini rielaborate con l'IA: la dicitura si vede anche in home, non solo nella pagina della puntata
            + (f'<figcaption class="cr-ia">{credito_foto(p, p.get("lingua", "it"))}</figcaption>' if grande and p.get('credito_ia') else '') + '</figure>')


def apertura_html(p, data_fmt, leggi, sint_vuota, figura_html):
    """Puntata del giorno in home: data, titolo intero, sintesi scritta a mano, «Leggi la puntata», foto a destra."""
    sint = (f'<p class="sintesi">{html.escape(typo(p["sintesi"]), quote=False)}</p>' if p.get('sintesi')
            else '<p class="sintesi">' + re.sub(r'</?(?:b|i|p)>', '', p['paras'][0]) + '</p>')
    return (f'\n    <article class="apertura"{attr_paese(p)}>\n      <div class="ap-testo">'
            f'<p class="data"><time datetime="{p["data"]}">{data_fmt(p["data"])}</time>{sint_vuota(p)}</p>'
            f'<h3><a href="{p["url"]}">{p["titolo_html"]}</a></h3>{sint}'
            f'<a class="leggi" href="{p["url"]}">{leggi} <span aria-hidden="true">→</span></a></div>\n      {figura_html}\n    </article>')


def precedenti_html(punt, data_breve, etichetta, tutte, href_tutte):
    li = ''.join(f'\n        <li{attr_paese(p)}><p class="data"><time datetime="{p["data"]}">{data_breve(p["data"])}</time></p>'
                 f'<h4><a href="{p["url"]}">{p["titolo_html"]}</a></h4></li>' for p in punt)
    return (f'\n    <div class="precedenti">\n      <div class="prec-testa"><h3 class="label">{etichetta}</h3>'
            f'<a class="leggi" href="{href_tutte}">{tutte} <span aria-hidden="true">→</span></a></div>\n      <ul>{li}\n      </ul>\n    </div>\n  ')


def home_items(puntate):
    p = puntate[0]
    return (apertura_html(p, data_it, 'Leggi la puntata', nome_paese, figura(p, lazy=False, grande=True))
            + precedenti_html(puntate[1:3], lambda d: data_it(d).rsplit(' ', 1)[0], 'Le puntate precedenti',
                              f'Tutte le {len(puntate)} puntate', '/filo/'))


def _sez_filo(ident, cosa, href, corpo):
    """Sezione della home italiana con il titolo della serie: il filo della settimana, il filo del mese."""
    if not corpo.strip():
        return ''
    nodo = re.search(r'<svg class="filo-nodo".*?</svg>', (SRC / 'body_it.html').read_text(), flags=re.S).group(0)
    return (f'\n\n  <section id="{ident}" class="filo-sec filo-altra">\n    <h2 class="filo-title">{nodo}'
            f'<a class="filo-tit-link" href="{href}">Leone, <em>{cosa}</em></a></h2>{corpo}</section>')


def home_settimana():
    """Il podcast e la lettera della domenica affiancati, poi i numeri della settimana."""
    return _sez_filo('settimana', 'il filo della settimana', '/podcast/',
                     f'\n    <div class="sett-due{' sett-modulo' if NL_ON and NL_MODULO else ''}">{podcast_box_home()}{newsletter_home()}</div>{numeri_home("it")}')


# Telefono: dei pezzi in vista ne restano solo data-tel, gli altri entrano nel gruppo che segue (e il numero si aggiorna).
JS_TEL = ('<script>(function(){if(!matchMedia("(max-width:760px)").matches)return;document.querySelectorAll("ul[data-tel]").forEach(function(u){'
          'var d=u.nextElementSibling,n=+u.dataset.tel;if(!d||!d.matches("details.altri"))return;var g=d.querySelector("ul"),t=d.querySelector("summary"),'
          'v=[].slice.call(u.children,n);v.reverse().forEach(function(x){g.insertBefore(x,g.firstChild)});'
          't.textContent=t.textContent.replace(/\\d+/,function(k){return +k+v.length});if(!u.children.length)u.hidden=true})})()</script>')


def conta_altri(b):
    """Home: nei gruppi da aprire («Altri 9 articoli») il numero si conta da solo, al posto del segnaposto <!--n-->."""
    return re.sub(r'<details class="altri">.*?</details>', lambda m: m[0].replace('<!--n-->', str(len(re.findall(r'<li class="(?:voce|libro)">', m[0])))), b, flags=re.S)


def home_mese():
    return _sez_filo('mese', 'il filo del mese', '/filo/mese/', mese_home())


CSS_VER = None
STAT_VER = None
CONTA_VER = None


ROBOTS = '<meta name="robots" content="max-image-preview:large, max-snippet:-1, max-video-preview:-1">'


def head(lang, title, desc, path, alt=None, og_type='website', jsonld=None, extra=''):
    url = SITE + path
    alts = ''
    if alt:
        alt = list(alt)
        # versione spagnola della stessa pagina (se esiste): si aggiunge a tutte le pagine che indicano l'originale italiano
        it_p = next((hp for hl, hp in alt if hl == 'it'), None)
        if it_p in ES_ALT and not any(hl == 'es' for hl, _ in alt):
            alt.insert(next((i for i, (hl, _) in enumerate(alt) if hl == 'x-default'), len(alt)), ('es', ES_ALT[it_p]))
    LAST_ALT[:] = alt or []
    if alt:
        for hl, hp in alt:
            alts += f'<link rel="alternate" hreflang="{hl}" href="{SITE + hp}">\n'
    ld = f'<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False, indent=1)}</script>\n' if jsonld else ''
    loc = {'it': 'it_IT', 'en': 'en_GB', 'es': 'es_ES'}[lang]
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="msvalidate.01" content="30EC3B24ACA589BA91D97B8485001137">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
{ROBOTS}
<link rel="canonical" href="{url}">
{alts}<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="{loc}">
<meta property="og:site_name" content="Riccardo Benotti">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/img/og-2.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" media="(prefers-color-scheme: light)" content="#FCFAF5">
<meta name="theme-color" media="(prefers-color-scheme: dark)" content="#121A24">
<link rel="icon" href="/favicon.ico?v=2" sizes="48x48">
<link rel="icon" href="/favicon.svg?v=2" type="image/svg+xml">
<link rel="icon" href="/img/favicon-96.png?v=2" type="image/png" sizes="96x96">
<link rel="apple-touch-icon" sizes="180x180" href="/img/apple-touch-icon-2.png">
<link rel="manifest" href="/site.webmanifest?v=2">
<link rel="preload" href="/fonts/source-serif-4-latin-opsz-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/noto-sans-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css?v={CSS_VER}">
<link rel="alternate" type="application/rss+xml" title="Leone, il filo del giorno" href="{SITE}/filo/feed.xml">
{ld}{extra}<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{{"token": "5dbe16ea38a5458b937287b9e55afe86"}}'></script>
<script defer src="/conta-visite.js?v={CONTA_VER}" data-host-url="https://gateway.umami.is" data-website-id="0d3330b8-92c9-42f3-9a3a-1fcf07b22b20" data-domains="riccardobenotti.it" data-exclude-hash="true" data-performance="true" data-errors="true"></script>
<script defer src="/statistiche.js?v={STAT_VER}"></script>
</head>
<body>
'''


def nav(lang, home, switch):
    """Testata: ritratto, nome, motto (solo in home) e menu tra due filetti. In home il nome è l'H1."""
    pre = '' if home else '/'
    if lang == 'it':
        voci = [('filo', 'Il filo del giorno'), ('podcast', 'Podcast'), ('libri', 'Libri'), ('scritti', 'Scritti e interventi'),
                ('ricerca', 'Ricerca'), ('profilo', 'Profilo'), ('contatti', 'Contatti')]
        base, aria, sw_lab, sw_title = '/', 'Sezioni', 'EN', 'English version'
        motto = 'Seguo il Papa e la Chiesa per il SIR.<br>Studio come l’intelligenza artificiale cambia il giornalismo.'
        alt_r, menu_lab, salta = 'Ritratto di Riccardo Benotti', 'Menu', 'Vai al contenuto'
    elif lang == 'es':
        voci = [('filo', 'El hilo del día'), ('libros', 'Libros'), ('escritos', 'Escritos y conferencias'),
                ('investigacion', 'Investigación'), ('perfil', 'Perfil'), ('contacto', 'Contacto')]
        base, aria, sw_lab, sw_title = '/es/', 'Secciones', 'IT', 'Versione italiana'
        motto = 'Sigo al Papa y a la Iglesia para el SIR.<br>Estudio cómo la inteligencia artificial cambia el periodismo.'
        alt_r, menu_lab, salta = 'Retrato de Riccardo Benotti', 'Menú', 'Ir al contenido'
        pre = '' if home else '/es/'
    else:
        voci = [('filo', 'Thread of the Day'), ('books', 'Books'), ('writing', 'Writing and talks'),
                ('research', 'Research'), ('profile', 'Profile'), ('contact', 'Contact')]
        base, aria, sw_lab, sw_title = '/en/', 'Sections', 'IT', 'Versione italiana'
        motto = 'I follow the Pope and the Church for SIR.<br>I study how artificial intelligence is changing journalism.'
        alt_r, menu_lab, salta = 'Portrait of Riccardo Benotti', 'Menu', 'Skip to content'
        pre = '' if home else '/en/'
    li = ''.join(f'\n        <li><a class="link{" filo-link" if a == "filo" else ""}" href="{"/filo/" if (a == "filo" and not home and lang == "it") else "/en/filo/" if (a == "filo" and not home and lang == "en" and EN_MAP) else "/es/filo/" if (a == "filo" and not home and lang == "es") else "/podcast/" if a == "podcast" else pre + "#" + a}">{t}</a></li>' for a, t in voci)
    # lingue: le altre versioni della stessa pagina (dagli hreflang di head), altrimenti il solo rimando indicato
    altre = [(hl, hp) for hl, hp in LAST_ALT if hl in LINGUE and hl != lang]
    if not altre:
        altre = [('en' if lang == 'it' else 'it', switch)]
    lang_a = ''.join(f'<a class="lang" href="{hp}" hreflang="{hl}" lang="{hl}" title="{LINGUE[hl][1]}">{LINGUE[hl][0]}</a>'
                     for hl, hp in sorted(altre, key=lambda x: list(LINGUE).index(x[0])))
    if len(altre) > 1:
        lang_a = f'<span class="lingue">{lang_a}</span>'
    ritratto = (f'<img class="testata-foto" src="/img/ritratto-2026b-180.webp" srcset="/img/ritratto-2026b-180.webp 180w, /img/ritratto-2026b-360.webp 360w" sizes="(max-width: 760px) 3rem, 5.5rem" width="360" height="360" '
                f'alt="{alt_r if home else ""}" decoding="async">')
    # in home il nome è l'H1 della pagina (solo il testo: il ritratto resta fuori dal titolo)
    nome = (f'<div class="testata-nome">{ritratto}<h1>Riccardo Benotti</h1></div>' if home
            else f'<a class="testata-nome" href="{base}">{ritratto}<span>Riccardo Benotti</span></a>')
    mot = f'\n      <p class="motto">{motto}</p>' if home else ''
    return f'''<a class="salta" href="#contenuto">{salta}</a>
<header class="testata{" testata-home" if home else ""}" id="inizio">
  <div class="wrap">
    <div class="testata-top">
      {nome}{mot}
      <button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu">{menu_lab}<span aria-hidden="true"></span></button>
    </div>
  </div>
</header>
<nav class="menu{"" if home else " menu-interna"}" id="menu" aria-label="{aria}">
  <div class="wrap">
    <div class="menu-in">
      <ul>{li}
      </ul>
      {lang_a}
    </div>
  </div>
</nav>
<script>(function(){{var b=document.querySelector('.menu-btn'),m=document.getElementById('menu');if(!b||!m)return;m.classList.add('js');function imposta(o){{b.setAttribute('aria-expanded',String(o));m.classList.toggle('aperto',o);}}b.addEventListener('click',function(){{imposta(b.getAttribute('aria-expanded')!=='true');}});m.addEventListener('click',function(e){{if(e.target.closest('a'))imposta(false);}});document.addEventListener('keydown',function(e){{if(e.key==='Escape'&&b.getAttribute('aria-expanded')==='true'){{imposta(false);b.focus();}}}});}})();</script>
'''


def person_ld():
    return {
        "@type": "Person", "@id": SITE + "/#riccardo-benotti", "name": "Riccardo Benotti",
        "givenName": "Riccardo", "familyName": "Benotti",
        "url": SITE + "/", "mainEntityOfPage": SITE + "/",
        "image": {"@type": "ImageObject", "url": SITE + "/img/riccardo-benotti-foto.jpg", "caption": "Riccardo Benotti", "creditText": "Riccardo Benotti", "copyrightNotice": "© Riccardo Benotti", "creator": {"@id": SITE + "/#riccardo-benotti"}, "license": SITE + "/crediti/", "acquireLicensePage": SITE + "/crediti/"},
        "birthDate": "1982-12-28",
        "birthPlace": {"@type": "Place", "name": "Roma", "sameAs": "https://www.wikidata.org/wiki/Q220"},
        "hasOccupation": {"@type": "Occupation", "name": "Giornalista", "sameAs": "https://www.wikidata.org/wiki/Q1930187"},
        "jobTitle": "Caposervizio",
        "description": "Giornalista professionista e autore italiano, caposervizio dell'agenzia SIR – Servizio Informazione Religiosa, accreditato presso la Sala Stampa della Santa Sede.",
        "worksFor": {"@type": "NewsMediaOrganization", "name": "SIR – Servizio Informazione Religiosa", "url": "https://www.agensir.it",
                     "sameAs": "https://www.wikidata.org/wiki/Q12050678"},
        "memberOf": {"@type": "Organization", "name": "Commissione Film CEI", "url": "https://www.commissionefilmcei.it/"},
        "hasCredential": {"@type": "EducationalOccupationalCredential", "credentialCategory": "Dottorato di ricerca",
                          "educationalLevel": "Dottorato di ricerca in Scienze della comunicazione sociale", "dateCreated": "2025-12-17T00:00:00+01:00",
                          "recognizedBy": {"@id": SITE + "/#ups"}},
        "alumniOf": {"@type": "CollegeOrUniversity", "@id": SITE + "/#ups", "name": "Università Pontificia Salesiana",
                     "url": "https://www.unisal.it", "sameAs": "https://www.wikidata.org/wiki/Q543289"},
        "homeLocation": {"@type": "Place", "name": "Roma"},
        "nationality": {"@type": "Country", "name": "Italia"},
        "knowsLanguage": ["it", "en"],
        "knowsAbout": ["Santa Sede", "Chiesa cattolica", "Giornalismo", "Intelligenza artificiale", "Comunicazione ecclesiale", "Vita religiosa", "Disabilità e accessibilità"],
        "identifier": [
            {"@type": "PropertyValue", "propertyID": "ORCID", "value": "0009-0000-5747-2592", "url": "https://orcid.org/0009-0000-5747-2592"},
            {"@type": "PropertyValue", "propertyID": "VIAF", "value": "86365863", "url": "https://viaf.org/viaf/86365863"},
            {"@type": "PropertyValue", "propertyID": "ISNI", "value": "0000 0001 1494 8837", "url": "https://isni.org/isni/0000000114948837"},
            {"@type": "PropertyValue", "propertyID": "SBN", "value": "IT\\ICCU\\MILV\\332562", "url": "https://opac.sbn.it/risultati-autori/-/opac-autori/detail/MILV332562"},
            {"@type": "PropertyValue", "propertyID": "Library of Congress Name Authority", "value": "no2009058363", "url": "https://id.loc.gov/authorities/names/no2009058363.html"},
            {"@type": "PropertyValue", "propertyID": "BnF", "value": "16262240v", "url": "https://catalogue.bnf.fr/ark:/12148/cb16262240v"},
            {"@type": "PropertyValue", "propertyID": "Wikidata", "value": "Q141757006", "url": "https://www.wikidata.org/wiki/Q141757006"},
        ],
        "sameAs": ["https://orcid.org/0009-0000-5747-2592", "https://scholar.google.com/citations?user=HPVbAx0AAAAJ", LINKEDIN,
                   "https://www.edizionisanpaolo.it/autore/riccardo-benotti.aspx",
                   "https://www.agensir.it/author/r-benotti/", "https://www.avvenire.it/redazione/riccardo-benotti-3476"] + CFG.get('sameAs_extra', []),
    }


BOOKS = [
    ("Il disegno di Leone. Il Papa che sta cambiando la Chiesa senza alzare la voce", "Marcianum Press", "2027-01-29", "9791256272631", 280, None),
    ("Governare il patrimonio ecclesiale nell'era dell'IA. Discernimento, governance e asset management per enti religiosi", "Marcianum Press", "2026-12-04", "9791256272440", 320, "Q142019603"),
    ("Covid-19: preti in prima linea. Storie stra-ordinarie di chi ha dato la vita e di chi non si è arreso", "San Paolo", "2021", "9788892223813", 464, "Q141757041"),
    ("Viaggio nella vita religiosa. Interviste e incontri", "Libreria Editrice Vaticana", "2016", "9788820997304", 232, "Q141757042"),
    ("Viaggio nel New Journalism americano", "Aracne", "2009", "9788854822931", 143, "Q141757043"),
]


URL_LIBRI = {'9788892223813': SITE + '/libri/covid-19-preti-in-prima-linea/', '9788820997304': SITE + '/libri/viaggio-nella-vita-religiosa/', '9788854822931': SITE + '/libri/viaggio-nel-new-journalism-americano/'}


def ld_home():
    import datetime
    from zoneinfo import ZoneInfo
    oggi = datetime.datetime.now(ZoneInfo("Europe/Rome")).replace(microsecond=0).isoformat()
    g = [{"@type": "ProfilePage", "@id": SITE + "/#profilo", "url": SITE + "/", "name": "Riccardo Benotti",
          "mainEntity": {"@id": SITE + "/#riccardo-benotti"}, "isPartOf": {"@id": SITE + "/#sito"},
          "dateCreated": "2026-10-17T19:00:00+02:00", "dateModified": oggi, "inLanguage": "it"},
         person_ld(), {"@type": "WebSite", "@id": SITE + "/#sito", "url": SITE + "/", "name": "Riccardo Benotti",
                       "inLanguage": ["it", "en"], "publisher": {"@id": SITE + "/#riccardo-benotti"}}]
    for n, pub, y, isbn, pp, q in BOOKS:
        libro = {"@type": "Book", "name": n, "author": {"@id": SITE + "/#riccardo-benotti"},
                 "publisher": {"@type": "Organization", "name": pub}, "datePublished": y, "isbn": isbn,
                 "numberOfPages": pp, "inLanguage": "it"}
        if q:
            libro["sameAs"] = "https://www.wikidata.org/wiki/" + q
        if isbn == "9791256272440":
            libro["author"] = [{"@id": SITE + "/#riccardo-benotti"}, {"@type": "Person", "name": "Dario Sgrulletti"}]
            libro["contributor"] = {"@type": "Person", "name": "Giuseppe Baturi", "roleName": "Prefazione"}
            libro["image"] = SITE + "/img/cover-governare-patrimonio.webp"
            libro["bookFormat"] = "https://schema.org/Paperback"
            libro["url"] = "https://www.governareilpatrimonio.it/"
        if isbn == "9791256272631":
            libro["about"] = {"@type": "Person", "name": "Leone XIV"}
            libro["contributor"] = [{"@type": "Person", "name": "Joseph L. Farrell", "roleName": "Prefazione"}, {"@type": "Person", "name": "Carlos Castillo Mattasoglio", "roleName": "Postfazione"}]
            libro["image"] = SITE + "/img/cover-disegno-leone-600.webp"
            libro["bookFormat"] = "https://schema.org/Paperback"
            libro["url"] = "https://www.ildisegnodileone.it/"
        if isbn in URL_LIBRI:
            libro["url"] = URL_LIBRI[isbn]
        g.append(libro)
    g.append({"@type": "Thesis", "name": "Intelligenza artificiale e giornalismo. Un'indagine sui pro e contro di una possibile implementazione di sistemi IA nelle redazioni cattoliche della CEI e della Santa Sede",
              "author": {"@id": SITE + "/#riccardo-benotti"}, "datePublished": "2025-12-17", "inLanguage": "it",
              "contributor": {"@type": "Person", "name": "Fabio Pasqualetti", "roleName": "Relatore"},
              "inSupportOf": "Dottorato di ricerca in Scienze della comunicazione sociale",
              "sourceOrganization": {"@id": SITE + "/#ups"}, "sameAs": "https://www.wikidata.org/wiki/Q141757044"})
    g.append({"@type": "ScholarlyArticle", "name": "A Tool, Not a Voice: Artificial Intelligence, Human Speech, and Christian Communicative Agency",
              "author": {"@id": SITE + "/#riccardo-benotti"}, "datePublished": "2026-11-03", "inLanguage": "en",
              "isPartOf": {"@type": "Periodical", "name": "Philosophia Reformata", "issn": ["0031-8035", "2352-8230"]},
              "identifier": {"@type": "PropertyValue", "propertyID": "DOI", "value": "10.1163/23528230-bja10144"},
              "url": "https://doi.org/10.1163/23528230-bja10144",
              "sameAs": ["https://doi.org/10.1163/23528230-bja10144", "https://www.wikidata.org/wiki/Q141985776"]})
    g.append({"@type": "ScholarlyArticle", "name": "Il chierico sintetico. Autorità e atti religiosi in cinque artefatti digitali",
              "author": {"@id": SITE + "/#riccardo-benotti"}, "datePublished": "2026-12-29", "inLanguage": "it",
              "keywords": "autorità religiosa, digital religion, atti linguistici, robot religiosi, comunicazione uomo-macchina",
              "isPartOf": {"@type": "PublicationIssue", "issueNumber": "2", "datePublished": "2026-12",
                           "isPartOf": {"@type": "PublicationVolume", "volumeNumber": "28",
                                        "isPartOf": {"@type": "Periodical", "name": "Mediascapes journal", "issn": "2282-2542"}}},
              "pageStart": "181", "pageEnd": "198", "isAccessibleForFree": True,
              "license": "https://creativecommons.org/licenses/by/4.0/",
              "url": "https://rosa.uniroma1.it/rosa03/mediascapes/article/view/19572", "sameAs": "https://www.wikidata.org/wiki/Q143390795"})
    g.append({"@type": "ScholarlyArticle", "name": "Intelligenza artificiale e giornalismo. Oltre l'automazione: criteri etici e modelli alternativi di integrazione",
              "alternateName": "Artificial Intelligence and Journalism. Beyond Automation: Ethical Criteria and Alternative Integration Models",
              "author": {"@id": SITE + "/#riccardo-benotti"}, "datePublished": "2026-12", "inLanguage": "it",
              "keywords": "Artificial intelligence, Journalism, Editorial governance, Professional ethics, Catholic media",
              "isPartOf": {"@type": "PublicationIssue", "issueNumber": "3", "datePublished": "2026-12",
                           "isPartOf": {"@type": "Periodical", "name": "Problemi dell'informazione", "issn": "0390-5195"}},
              "pageStart": "351", "pageEnd": "365",
              "identifier": {"@type": "PropertyValue", "propertyID": "DOI", "value": "10.1445/122524"},
              "url": "https://doi.org/10.1445/122524", "sameAs": ["https://doi.org/10.1445/122524", "https://www.wikidata.org/wiki/Q142434962"]})
    g.append({"@type": "ScholarlyArticle", "name": "Educare al discernimento algoritmico. Responsabilità, relazione e giudizio professionale nel giornalismo cattolico",
              "alternateName": "Educating for Algorithmic Discernment: Responsibility, Relationship, and Professional Judgment in Catholic Journalism",
              "author": {"@id": SITE + "/#riccardo-benotti"}, "datePublished": "2026-11", "inLanguage": "it",
              "keywords": "intelligenza artificiale, giornalismo, discernimento algoritmico, giudizio professionale, giornalismo cattolico",
              "isPartOf": {"@type": "PublicationIssue", "issueNumber": "30", "datePublished": "2026-11",
                           "isPartOf": {"@type": "Periodical", "name": "IUSVEducation", "issn": "2283-642X"}},
              "pageStart": "36", "pageEnd": "49",
              "url": "https://iusveducation.it/educare-al-discernimento-algoritmico-responsabilita-relazione-e-giudizio-professionale-nel-giornalismo-cattolico/", "sameAs": "https://www.wikidata.org/wiki/Q142434940"})
    return {"@context": "https://schema.org", "@graph": g}


LINGUE = {'it': ('IT', 'Versione italiana'), 'en': ('EN', 'English version'), 'es': ('ES', 'Versión en español')}
LAST_ALT = []
ES_ALT = {}
ES_MAP = {}


def contatto(lang):
    email = CFG.get('email')
    if lang == 'es':
        return (f'Para presentaciones, encuentros y colaboraciones: <a href="mailto:{email}">{email}</a>. También en <a href="{LINKEDIN}">LinkedIn</a>.' if email
                else f'Para presentaciones, encuentros y colaboraciones se le puede escribir en <a href="{LINKEDIN}">LinkedIn</a>.')
    if lang == 'it':
        if email:
            return f'Per presentazioni, incontri e collaborazioni: <a href="mailto:{email}">{email}</a>. Anche su <a href="{LINKEDIN}">LinkedIn</a>.'
        return f'Per presentazioni, incontri e collaborazioni è possibile scrivergli su <a href="{LINKEDIN}">LinkedIn</a>.'
    if email:
        return f'For talks, events and collaborations: <a href="mailto:{email}">{email}</a>. Also on <a href="{LINKEDIN}">LinkedIn</a>.'
    return f'For talks, events and collaborations, you can reach him on <a href="{LINKEDIN}">LinkedIn</a>.'


def footer(lang):
    f = (SRC / f'footer_{lang}.html').read_text()
    if lang == 'it' and NL_ON:
        f = f.replace('<p class="crediti">', '<p class="crediti"><a href="/newsletter/">Newsletter</a>' + ('<a href="/newsletter/cancellazione/">Cancellazione newsletter</a>' if NL_CONFERME else ''), 1)
    return f.replace('{{CONTATTO}}', contatto(lang))


COPY_JS = '''<script>
document.querySelectorAll('[data-copia]').forEach(function (b) {
  b.addEventListener('click', function () {
    var t = document.getElementById(b.getAttribute('data-copia')).innerText;
    var done = function () { var o = b.textContent; b.textContent = b.getAttribute('data-ok'); setTimeout(function () { b.textContent = o; }, 1800); };
    var ko = function () {
      var el = document.getElementById(b.getAttribute('data-copia'));
      try { var r = document.createRange(); r.selectNodeContents(el); var s = window.getSelection(); s.removeAllRanges(); s.addRange(r); } catch (e) {}
      var o = b.textContent; b.textContent = b.getAttribute('data-ko'); setTimeout(function () { b.textContent = o; }, 4000);
    };
    if (navigator.clipboard && window.isSecureContext) { navigator.clipboard.writeText(t).then(done, ko); } else { ko(); }
  });
});
</script>
'''


def csp(content):
    """Content-Security-Policy come <meta>: GitHub Pages non permette intestazioni HTTP proprie.
    Ammette solo ciò che il sito usa davvero: file propri, gli script in pagina (per impronta, calcolata qui),
    le statistiche di Cloudflare e di Umami e le anteprime dei video da YouTube. Una risorsa esterna nuova va aggiunta qui."""
    import base64, hashlib
    inline = re.findall(r'<script(?![^>]*\bsrc=)(?![^>]*ld\+json)[^>]*>(.*?)</script>', content, flags=re.S)
    impronte = ' '.join(sorted({"'sha256-" + base64.b64encode(hashlib.sha256(x.encode()).digest()).decode() + "'" for x in inline}))
    modulo, conferma = 'class="nl-form"' in content, 'class="nl-conferma"' in content  # newsletter: il servizio si raggiunge solo da queste pagine
    stat_s, stat_c = ('', '') if conferma else (' https://static.cloudflareinsights.com', ' https://cloudflareinsights.com https://gateway.umami.is')
    regola = (f"default-src 'self'; script-src 'self'{stat_s} " + impronte + "; "
              "style-src 'self' 'unsafe-inline'; img-src 'self' data: https://i.ytimg.com; font-src 'self'; frame-src https://www.youtube-nocookie.com; "
              f"connect-src 'self'{stat_c}{' ' + NL_SRV if modulo or conferma else ''}; manifest-src 'self'; "
              f"base-uri 'self'; form-action {NL_SRV + chr(32) + SITE if modulo else chr(39) + 'none' + chr(39)}; object-src 'none'")
    return content.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta http-equiv="Content-Security-Policy" content="' + regola + '">', 1)


def write(path, content):
    p = PUB / path.lstrip('/')
    if path.endswith('/'):
        p = p / 'index.html'
    if p.suffix == '.html' and '<meta charset="utf-8">' in content:
        content = csp(content)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content)


def main():
    global CSS_VER, STAT_VER, CONTA_VER
    css = (SRC / 'style.css').read_text()
    # il foglio pubblicato è compattato (senza commenti e spazi superflui); quello in src resta leggibile
    mini = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    mini = re.sub(r'\s+', ' ', mini)
    mini = re.sub(r' ?([{};,]) ?', r'\1', mini).replace(';}', '}').strip()
    (PUB / 'style.css').write_text(mini + '\n')
    import hashlib
    CSS_VER = hashlib.md5(css.encode()).hexdigest()[:8]
    stat = (SRC / 'statistiche.js').read_text()
    (PUB / 'statistiche.js').write_text(stat)
    STAT_VER = hashlib.md5(stat.encode()).hexdigest()[:8]
    conta = (SRC / 'conta-visite.js').read_text()
    (PUB / 'conta-visite.js').write_text(conta)
    CONTA_VER = hashlib.md5(conta.encode()).hexdigest()[:8]

    puntate = [puntata(p) for p in sorted(json.loads((ROOT / 'data' / 'filo.json').read_text()),
                                          key=lambda x: (x['data'], x.get('slug', '')), reverse=True)]
    oggi = datetime.date.today().isoformat()
    urls = []
    EN_MAP.clear(); EN_MAP.update(carica_en())
    ES_MAP.clear(); ES_MAP.update(carica_es())
    ES_ALT.clear(); ES_ALT.update(calcola_es_alt(puntate, ES_MAP))

    # Home IT
    body = conta_altri((SRC / 'body_it.html').read_text()).replace('{{FILO}}</section>', home_items(puntate) + '</section>' + home_settimana() + home_mese()).replace('{{SEGNO}}', SEGNO_HOME).replace('{{CONTATTO}}', contatto('it')).replace('{{N_PUNTATE}}', str(len(puntate)))
    page = head('it', 'Riccardo Benotti – Giornalista e autore',
                'Riccardo Benotti, giornalista professionista e autore, caposervizio del SIR. Segue il Papa e la Santa Sede e studia l’intelligenza artificiale nel giornalismo.',
                '/', alt=[('it', '/'), ('en', '/en/'), ('x-default', '/')], og_type='profile', jsonld=ld_home(), extra=CSS_SPOTIFY_HOME + anno_home('it')[1])
    page += nav('it', True, '/en/') + '<main id="contenuto">' + anno_home('it')[0] + body + '</main>' + JS_TEL + footer('it') + COPY_JS + newsletter_js() + '</body>\n</html>\n'
    write('/', page); urls.append(('/', oggi))

    # Home EN
    body = conta_altri((SRC / 'body_en.html').read_text())
    punt_en0 = [puntata_en(x, EN_MAP[x['slug']]) for x in puntate if x['slug'] in EN_MAP]
    body = (body.replace('{{FILO_EN}}', home_items_en(punt_en0)).replace('{{SEGNO}}', SEGNO_HOME).replace('{{CONTATTO}}', contatto('en'))
            .replace('{{N_PUNTATE_EN}}', str(len(punt_en0))).replace('{{N_PUNTATE}}', str(len(puntate))))
    ld = {"@context": "https://schema.org", "@graph": [{**person_ld(), "jobTitle": "Senior editor",
          "description": "Italian journalist and author, senior editor at SIR – Servizio Informazione Religiosa, the news agency of the Italian Bishops' Conference, accredited to the Holy See Press Office."}]}
    page = head('en', 'Riccardo Benotti – Journalist and author',
                'Riccardo Benotti, Italian journalist and author, senior editor at SIR. He covers the Pope and the Holy See and studies how AI is changing journalism.',
                '/en/', alt=[('it', '/'), ('en', '/en/'), ('x-default', '/')], og_type='profile', jsonld=ld, extra=anno_home('en')[1])
    page += nav('en', True, '/') + '<main id="contenuto">' + anno_home('en')[0] + body + '</main>' + JS_TEL + footer('en') + COPY_JS + '</body>\n</html>\n'
    write('/en/', page); urls.append(('/en/', oggi))

    # Home ES
    punt_es0 = [puntata_es(x, ES_MAP[x['slug']]) for x in puntate if x['slug'] in ES_MAP]
    if punt_es0:
        body = conta_altri((SRC / 'body_es.html').read_text())
        body = (body.replace('{{FILO_ES}}', home_items_es(punt_es0)).replace('{{SEGNO}}', SEGNO_HOME).replace('{{CONTATTO}}', contatto('es'))
                .replace('{{N_PUNTATE}}', str(len(puntate))))
        ld = {"@context": "https://schema.org", "@graph": [{**person_ld(), "jobTitle": "Jefe de sección",
              "description": "Periodista y autor italiano, jefe de sección del SIR – Servizio Informazione Religiosa, la agencia de noticias de la Conferencia Episcopal Italiana, acreditado ante la Oficina de Prensa de la Santa Sede."}]}
        page = head('es', 'Riccardo Benotti – Periodista y autor',
                    'Riccardo Benotti, periodista y autor italiano, jefe de sección del SIR. Sigue al Papa y a la Santa Sede y estudia cómo la IA cambia el periodismo.',
                    '/es/', alt=[('it', '/'), ('en', '/en/'), ('es', '/es/'), ('x-default', '/')], og_type='profile', jsonld=ld, extra=anno_home('es')[1])
        page += nav('es', True, '/') + '<main id="contenuto">' + anno_home('es')[0] + body + '</main>' + JS_TEL + footer('es') + COPY_JS + '</body>\n</html>\n'
        write('/es/', page); urls.append(('/es/', oggi))

    EN_COPPIE.clear(); EN_COPPIE.update(coppie_en(EN_MAP))
    TEMI = calcola_temi(puntate)
    urls += archivio(puntate)
    urls += filo_mese(puntate)
    urls += filo_anno(puntate)
    u_en, punt_en = filo_en(puntate, EN_MAP)
    urls += u_en
    en_coppie = {p['url_it']: p['url'] for p in punt_en}
    if punt_en:
        en_coppie['/filo/'] = '/en/filo/'
    urls += temi(puntate, TEMI)
    urls += viaggi(puntate)
    urls += cardinali(puntate)
    urls += viaggi_pagine(puntate) + pagina_oggi(puntate) + collegio(puntate) + numeri('it', {p['slug'] for p in puntate})
    u_te = temi_en(punt_en, TEMI) + viaggi_en(punt_en)
    if punt_en:
        u_te += viaggi_pagine(punt_en, 'en') + pagina_oggi(punt_en, 'en') + collegio(None, 'en') + numeri('en', set(EN_MAP))
    urls += u_te
    fatte_en = {u for u, *_ in u_en + u_te}
    en_coppie.update({k: v for k, v in EN_COPPIE.items() if v in fatte_en})
    u_es, punt_es = filo_es(puntate, ES_MAP, EN_MAP)
    if punt_es:
        u_es += numeri('es', set(ES_MAP))
    urls += u_es
    fatte_es = {u for u, *_ in u_es} | ({'/es/'} if punt_es else set())
    es_coppie = {k: v for k, v in ES_ALT.items() if v in fatte_es}
    # editoriali del filo del mese tradotti
    en_coppie.update(MESE_EN)
    es_coppie.update(MESE_ES)
    # editoriale dell'anno
    en_coppie.update(ANNO_EN)
    es_coppie.update(ANNO_ES)
    urls += libri()
    urls += podcast()
    urls += newsletter()

    # crediti delle immagini (licenza e acquisizione per i metadati immagine)
    body = '''<div class="wrap"><main id="contenuto" class="pagina"><span class="label gold">Note</span>
    <h1>Crediti e privacy</h1>
    <h2 id="immagini">Crediti delle immagini</h2>
    <p>Il ritratto di Riccardo Benotti pubblicato su questo sito è di sua proprietà. Per utilizzarlo, ad esempio nei materiali di presentazione di un incontro, scrivere a <a href="mailto:info@riccardobenotti.it">info@riccardobenotti.it</a>.</p>
    <p>Le fotografie delle puntate di «Leone, il filo del giorno» sono di Vatican Media, salvo diversa indicazione nella didascalia, e sono pubblicate a corredo dell’informazione con il credito dell’autore. I diritti restano ai titolari: per riutilizzarle occorre rivolgersi a Vatican Media.</p>
    <p>Le copertine dei libri e delle riviste sono riprodotte per illustrare le pubblicazioni e appartengono ai rispettivi editori.</p>
    <p lang="en">Image credits: the portrait belongs to Riccardo Benotti (contact info@riccardobenotti.it for use). Photos in “Leo, the Thread of the Day” (“Leone, il filo del giorno” in Italian) are by Vatican Media unless stated otherwise. Rights remain with the copyright holders.</p>
    <h2 id="privacy">Dati e privacy</h2>
    <p>Questo sito non usa cookie, non ha moduli da compilare e non chiede dati personali.</p>
    <p>Le statistiche di visita sono aggregate e anonime. Le raccolgono Cloudflare Web Analytics e Umami (nella versione cloud con dati conservati nell’Unione europea): nessuno dei due salva cookie o altri dati nel browser, né identifica i singoli visitatori attraverso l’indirizzo IP o le caratteristiche del dispositivo.</p>
    <p>Per ogni puntata del podcast, Umami conta gli avvii del lettore, gli ascolti di almeno 30 e 60 secondi, le quote di audio riprodotto (50%, 75%, 90% e 100%) e i clic verso Spotify. I conteggi distinguono la pagina iniziale, l’elenco e la pagina della puntata. I clic verso Spotify non indicano se l’ascolto è proseguito sulla piattaforma.</p>
    <p>Umami conta anche le pagine tenute aperte almeno 20 secondi e lette fino a metà o fino in fondo, i clic verso altri siti, quelli sui libri, sui video, sugli indirizzi email e sui pulsanti di condivisione, e l’uso del modulo della newsletter. L’indirizzo email che scrivi non entra nelle statistiche. Per distinguere i lettori dai programmi automatici lo script verifica che ci sia stato un gesto, come uno scorrimento o un tocco, ma non lo registra. Umami riceve infine i tempi di caricamento delle pagine e la descrizione degli eventuali errori tecnici.</p>
    <p id="conteggio">Lo script di Umami è servito da questo sito, quindi il conteggio anonimo funziona anche quando un’estensione del browser blocca i servizi di statistica esterni. Se non vuoi che Umami conti le tue visite da questo browser, puoi escluderti qui. La scelta è l’unico dato che resta salvato nel browser, e solo se premi il pulsante.</p>
    <p class="non-contare" data-non-contare hidden><button type="button">Non contare le mie visite</button> <span role="status"></span></p>
    <p>Il sito è ospitato su GitHub Pages: GitHub registra l’indirizzo IP di chi visita le pagine, per ragioni di sicurezza. Nella pagina iniziale e negli editoriali del filo del mese le anteprime dei video sono caricate dai server di YouTube, che ricevono così l’indirizzo IP del visitatore. I video partono solo con un clic.</p>
    <p>Per qualsiasi domanda: <a href="mailto:info@riccardobenotti.it">info@riccardobenotti.it</a>.</p>
    <p lang="en">Privacy: this site uses no cookies, has no forms and asks for no personal data. Visit statistics are aggregate and anonymous (Cloudflare Web Analytics and Umami, with data kept in the European Union: neither stores anything in the browser). For each podcast episode, Umami counts playback starts, 30 and 60 seconds of playback, the share played (50%, 75%, 90% and 100%) and clicks to Spotify by page type. The site cannot tell whether a click led to playback on Spotify. Umami also counts pages kept open for at least 20 seconds and read halfway or to the end, clicks to other websites and on books, videos, email addresses and sharing buttons, and use of the newsletter form. The email address you enter is never part of the statistics. To tell readers from automated programs, the script checks that a gesture such as a scroll or a tap has taken place, without recording it. Umami also receives page loading times and a description of any technical errors. The Umami script is served from this website, so the anonymous count also works when a browser extension blocks external analytics services. You can opt out of Umami’s count with the button above (“Non contare le mie visite”): your choice is the only thing saved in your browser. The site is hosted on GitHub Pages, which logs visitors’ IP addresses for security purposes. Video thumbnails on the home page and in the monthly editorials are loaded from YouTube.</p></main></div>
'''
    page = head('it', 'Crediti e privacy | Riccardo Benotti', 'Crediti delle immagini pubblicate su riccardobenotti.it (ritratto, fotografie del Filo del giorno, copertine) e informazioni su dati e privacy: nessun cookie.', '/crediti/')
    body = newsletter_privacy(body)
    write('/crediti/', page + nav('it', False, '/en/') + body + footer('it') + '</body>\n</html>\n')
    urls.append(('/crediti/', '2027-01-02'))  # data dell'ultima modifica vera del testo: aggiornarla quando cambia

    # 404
    body = '''<div class="wrap"><main id="contenuto" class="pagina"><span class="label gold">Errore 404</span>
    <h1>Pagina non trovata</h1><p>L’indirizzo potrebbe essere cambiato. Torna alla <a href="/">home</a> o all’<a href="/filo/">archivio del filo del giorno</a>.</p>
    <p lang="en">Page not found. Go to the <a href="/en/">English home page</a>.</p></main></div>
'''
    page = head('it', 'Pagina non trovata | Riccardo Benotti', 'Pagina non trovata.', '/404.html')
    page = page.replace(ROBOTS, '<meta name="robots" content="noindex">')
    write('/404.html', page + nav('it', False, '/en/') + body + footer('it') + '</body>\n</html>\n')

    # sitemap e robots
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
    it_di = {v: k for k, v in en_coppie.items()}
    it_di.update({v: k for k, v in es_coppie.items()})
    for u, d, *img in urls:
        sm += f'  <url><loc>{SITE + u}</loc><lastmod>{d}</lastmod>'
        if img and img[0]:
            sm += f'<image:image><image:loc>{SITE}/img/{img[0]}</image:loc></image:image>'
        it_u = '/' if u in ('/', '/en/', '/es/') else (u if (u in en_coppie or u in es_coppie) else it_di.get(u))
        if it_u:
            grp = [('it', it_u), ('en', '/en/' if it_u == '/' else en_coppie.get(it_u)), ('es', es_coppie.get(it_u))]
            sm += ''.join(f'<xhtml:link rel="alternate" hreflang="{hl}" href="{SITE}{hp}"/>' for hl, hp in grp if hp)
        sm += '</url>\n'
    sm += '</urlset>\n'
    write('/sitemap.xml', sm)
    bots = ['GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'ClaudeBot', 'Claude-SearchBot', 'Claude-User',
            'PerplexityBot', 'Perplexity-User', 'Google-Extended', 'Applebot', 'Applebot-Extended',
            'Bingbot', 'Googlebot', 'DuckAssistBot', 'MistralAI-User', 'CCBot']
    robots = ''.join(f'User-agent: {b}\nAllow: /\n\n' for b in bots)
    write('/robots.txt', robots + f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\nSitemap: {SITE}/sitemap-news.xml\n')
    # sitemap per Google News: solo le puntate delle ultime 48 ore
    adesso = datetime.datetime.now(datetime.timezone.utc)
    news = ''
    for p in puntate:
        try:
            dt = datetime.datetime.fromisoformat(p['pubblicato'])
        except ValueError:
            continue
        if dt.tzinfo and adesso - dt <= datetime.timedelta(hours=48):
            news += (f'  <url><loc>{SITE}{p["url"]}</loc><news:news><news:publication><news:name>Riccardo Benotti</news:name>'
                     f'<news:language>it</news:language></news:publication><news:publication_date>{p["pubblicato"]}</news:publication_date>'
                     f'<news:title>{html.escape(p["titolo_txt"])}</news:title></news:news></url>\n')
    # anche gli editoriali del filo del mese usciti nelle ultime 48 ore, in tutte le lingue
    for lang, f, base in (('it', 'mese.json', '/filo/mese/'), ('en', 'mese_en.json', '/en/filo/month/'), ('es', 'mese_es.json', '/es/filo/mes/')):
        if not (ROOT / 'data' / f).exists():
            continue
        for v in json.loads((ROOT / 'data' / f).read_text()):
            dt = datetime.datetime.fromisoformat(v['pubblicato'])
            if adesso - dt <= datetime.timedelta(hours=48):
                news += (f'  <url><loc>{SITE}{base}{v.get("slug", v["mese"])}/</loc><news:news><news:publication><news:name>Riccardo Benotti</news:name>'
                         f'<news:language>{lang}</news:language></news:publication><news:publication_date>{v["pubblicato"]}</news:publication_date>'
                         f'<news:title>{html.escape(v["titolo"])}</news:title></news:news></url>\n')
    # e l'editoriale dell'anno
    for v in (json.loads((ROOT / 'data' / 'anno.json').read_text()) if (ROOT / 'data' / 'anno.json').exists() else []):
        if adesso - datetime.datetime.fromisoformat(v['pubblicato']) <= datetime.timedelta(hours=48):
            for lang in [x for x in ('it', 'en', 'es') if x in v]:
                news += (f'  <url><loc>{SITE}{ANNO_T[lang]["base"]}{v["anno"]}/</loc><news:news><news:publication><news:name>Riccardo Benotti</news:name>'
                         f'<news:language>{lang}</news:language></news:publication><news:publication_date>{v["pubblicato"]}</news:publication_date>'
                         f'<news:title>{html.escape(typo(v[lang]["titolo"]))}</news:title></news:news></url>\n')
    write('/sitemap-news.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
          'xmlns:news="http://www.google.com/schemas/sitemap-news/0.9">\n' + news + '</urlset>\n')
    # scheda per assistenti IA (llms.txt)
    ultima = puntate[0]['data'] if puntate else ''
    write('/llms.txt', (SRC / 'llms.txt').read_text().replace('{{N_PUNTATE}}', str(len(puntate)))
          .replace('{{ULTIMA}}', data_it(ultima) if ultima else ''))
    # chiave IndexNow (Bing e altri motori)
    k = (ROOT / 'data' / 'indexnow.key').read_text().strip()
    write(f'/{k}.txt', k)
    lingue_firma()
    rimandi_anno()
    print(f'OK: {len(puntate)} puntate, {len(urls)} pagine in sitemap')


EN_MAP = {}
EN_COPPIE = {}
exec((SRC / 'archivio.py').read_text())
exec((SRC / 'mese.py').read_text())
exec((SRC / 'anno.py').read_text())
exec((SRC / 'filo_en.py').read_text())
exec((SRC / 'filo_es.py').read_text())
exec((SRC / 'temi.py').read_text())
exec((SRC / 'viaggi.py').read_text())
exec((SRC / 'cardinali.py').read_text())
exec((SRC / 'riferimento.py').read_text())
exec((SRC / 'numeri.py').read_text())
exec((SRC / 'temi_en.py').read_text())
exec((SRC / 'libri.py').read_text())
exec((SRC / 'podcast.py').read_text())
exec((SRC / 'newsletter.py').read_text())
sys.path.insert(0, str(SRC))
from lingue import lingue_firma  # noqa: E402


if __name__ == '__main__':
    main()
