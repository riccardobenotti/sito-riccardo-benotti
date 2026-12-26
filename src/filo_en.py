# «Leone, il filo del giorno» in inglese: indice /en/filo/, una pagina per puntata, feed RSS.
# Eseguito da build.py (usa le sue funzioni). I testi inglesi stanno in data/filo_en.json:
# una voce per puntata tradotta (slug, titolo, testo, sintesi, fonti, nota). Nel testo: **grassetto** e ~~corsivo~~.
# L'originale italiano resta il testo di riferimento: ogni pagina inglese rimanda alla pagina italiana (hreflang).

INTRO_EN = ('Every day, since December 2025, a reading of the news and engagements of Pope Leo XIV, held together by a single thread: '
            'audiences, journeys, documents, appointments, the words of the Pope and of the Holy See. The column is written by '
            'Riccardo Benotti in Italian, where it first appears, and is published here in an English adaptation.')
NOTA_BASE = ('English adaptation of the <a href="{it}" hreflang="it" lang="it">Italian original</a>, which remains the reference text.')

LEONE_LD_EN = {"@type": "Person", "name": "Pope Leo XIV", "alternateName": ["Leo XIV", "Robert Francis Prevost"],
               "sameAs": ["https://www.wikidata.org/wiki/Q6109517", "https://en.wikipedia.org/wiki/Pope_Leo_XIV"]}
SERIE_EN_URL = '/en/filo/'
SERIE_EN = 'Leo, the Thread of the Day'
ORIGINALE = 'Originally published in Italian as <a href="/filo/" hreflang="it" lang="it"><i>Leone, il filo del giorno</i></a>.'


def carica_en():
    f = ROOT / 'data' / 'filo_en.json'
    return {e['slug']: e for e in json.loads(f.read_text())} if f.exists() else {}


def _md(s):
    s = html.escape(typo(s), quote=False)
    s = re.sub(r'\*\*\*(.+?)\*\*\*', r'<b><i>\1</i></b>', s)  # grassetto e corsivo insieme: tag annidati, non incrociati
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'(?<!\*)\*(?!\s)([^*\n]+?)(?<!\s)\*(?!\*)', r'<i>\1</i>', s)
    return re.sub(r'~~(.+?)~~', r'<i>\1</i>', s)


def puntata_en(p, e):
    """Puntata inglese: dati della puntata italiana p (data, urn, foto, credito, paese) con i testi di e."""
    titolo_txt = typo(e['titolo'])
    paras = [x.strip() for x in e['testo'].split('\n') if x.strip()]
    paras_html = [f'<p>{_md(x)}</p>' for x in paras]
    plain = [html.unescape(re.sub(r'<[^>]+>', '', h)) for h in paras_html]
    desc = typo(e['sintesi']) if e.get('sintesi') else plain[0]
    if e.get('descrizione_seo'):
        desc = e['descrizione_seo']
    for altro in plain[1:]:
        if len(desc) >= 140:
            break
        desc += ' ' + altro
    return {**p, 'titolo_html': html.escape(titolo_txt, quote=False), 'titolo_txt': titolo_txt, 'paras': paras_html,
            'sommario': plain[0], 'descrizione': taglia(desc, 158), 'fonti': e['fonti'], 'sintesi': e.get('sintesi'), 'aggiornato': e.get('aggiornato'), 'modificato': e.get('modificato'), 'profili': e.get('profili'), 'parole_chiave': e.get('parole_chiave'),
            'nota': e.get('nota', ''), 'seo': e.get('seo'), 'url_it': p['url'], 'url': f'/en/filo/{p["slug"]}/',
            'parole': len(re.sub(r'<[^>]+>', ' ', ' '.join(paras_html)).split())}


def titolo_seo_en(p):
    pre = f'Pope Leo XIV, {data_en(p["data"])}: '
    if p.get('seo'):
        return pre + p['seo']
    cap = max(84 - len(pre), 30)
    t = p['titolo_txt']
    frasi = re.split(r'(?<=[.!?”"])\s+(?=[A-Z“"])', t)
    prima = frasi[0].rstrip('.')
    for f in frasi[1:]:
        if len(prima) >= 30:
            break
        if len(prima) + 2 + len(f) <= cap + 12:
            prima = prima + ': ' + f.rstrip('.') if not prima.endswith((':', '?', '!')) else prima + ' ' + f.rstrip('.')
    if len(prima) >= 20:
        t = prima
    if len(t) > cap:
        taglio = max((i for i in (t.rfind(sep, 0, cap + 1) for sep in (': ', '. ', ', ', ' – ', ' and ', ' but ', ' for ', ' with ')) if i >= 16), default=None)
        t = t[:taglio] if taglio else t[:cap + 1].rsplit(' ', 1)[0]
        parole = t.split(' ')
        while len(parole) > 3 and re.fullmatch(r'(?i)(and|is|are|not|as|of|to|from|in|with|on|for|between|the|a|an|at|that|but|or|by)', parole[-1].strip(',;:')):
            parole.pop()
        t = ' '.join(parole).rstrip(',;:.–—-')
        if t.count('“') > t.count('”'):
            t = t.rstrip(' ,;:.–—-') + '…”'
    return pre + t


def _serie_ld_en():
    return {"@type": "CreativeWorkSeries", "@id": SITE + "/en/filo/#serie", "name": SERIE_EN, "alternateName": "Leone, il filo del giorno", "url": SITE + "/en/filo/",
            "inLanguage": "en", "author": {"@id": SITE + "/#riccardo-benotti"}, "about": LEONE_LD_EN,
            "translationOfWork": {"@id": SITE + "/filo/#serie"}}


def _nome_paese_en(p):
    c = p.get('paese')
    return f'<span class="paese-nome">{html.escape(PAESI[c][1])}</span>' if c else ''


def _fonti_en(p):
    if not p.get('fonti'):
        return ''
    li = ''.join(f'<li><a href="{html.escape(u)}">{html.escape(t)}</a></li>' for t, u in p['fonti'])
    return f'<div class="fonti"><span class="label">Sources</span><ul>{li}</ul></div>'


def _pagina_en(title, desc, path, body, graph, alt, switch, og_type='website', img=None, extra=''):
    page = head('en', title, desc, path, alt=alt, og_type=og_type,
                jsonld={"@context": "https://schema.org", "@graph": graph}, extra=extra)
    page = page.replace(f'title="Leone, il filo del giorno" href="{SITE}/filo/feed.xml"', f'title="Leo, the Thread of the Day" href="{SITE}/en/filo/feed.xml"')
    if img:
        page = page.replace(f'{SITE}/img/og-2.jpg', f'{SITE}/img/{img}').replace(
            '<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n', '')
    write(path, page + nav('en', False, switch) + body + footer('en') + '</body>\n</html>\n')


def filo_en(puntate_it, EN):
    """Genera le pagine inglesi. Restituisce l'elenco per la sitemap e le puntate inglesi (dalla più recente)."""
    from PIL import Image
    urls = []
    punt = [puntata_en(p, EN[p['slug']]) for p in puntate_it if p['slug'] in EN]
    if not punt:
        return urls, punt

    # --- indice /en/filo/
    mesi = {}
    for p in punt:
        mesi.setdefault(p['data'][:7], []).append(p)
    blocchi = ''
    for k in sorted(mesi, reverse=True):
        righe = ''.join(f'\n        <li><time class="mono" datetime="{p["data"]}">{data_en(p["data"])}{bandiera(p, "en")}</time><a href="{p["url"]}">{p["titolo_html"]}</a></li>' for p in mesi[k])
        blocchi += f'''
    <section class="mese" id="m{k}">
      <h2><a href="/en/filo/{k[:4]}/{k[5:7]}/">{MONTHS[int(k[5:7]) - 1]} {k[:4]}</a></h2>
      <ol class="archivio filo-linea">{righe}
      </ol>
    </section>'''
    bric, bld = _briciole([('Home', '/en/'), (SERIE_EN, None)], 'Breadcrumb')
    n_it = len(puntate_it)
    indice_mesi = ''.join(f'<li><a href="/en/filo/{k[:4]}/{k[5:7]}/">{MONTHS[int(k[5:7]) - 1]} {k[:4]}</a> <span class="n">{len(mesi[k])}</span></li>' for k in sorted(mesi, reverse=True))
    body = f'''<div class="wrap">
  <main id="contenuto" class="pagina larga">
    {bric}
    <span class="label gold">Daily column · {len(punt)} instalments in English</span>
    <h1>Leo, <em>the Thread of the Day</em></h1>
    {SEGNO}
    <p class="intro">{html.escape(INTRO_EN)} <a href="{LINKEDIN}">Follow it on LinkedIn</a> or with the <a href="/en/filo/feed.xml">RSS feed</a>.</p>
    <p class="nota-trad">{ORIGINALE}</p>
    <nav class="mesi" aria-label="Archive by month"><span class="label">Archive by month</span><ul>{indice_mesi}</ul></nav>
    {_riga_mese_t('en')}<p class="ultima-p"><span class="label">By subject</span> <a href="/en/filo/topics/">People, places and topics of the instalments</a> · <a href="/en/filo/journeys/">The Pope’s journeys</a> · <a href="/en/filo/pope-leo-xiv-in-numbers/">Pope Leo XIV in numbers</a></p>
    <p class="ultima-p"><span class="label">In Italian</span> <a href="/filo/" hreflang="it" lang="it">The complete archive: {n_it} instalments</a></p>
    <p class="ultima-p"><span class="label">Latest instalment</span> <a href="{punt[0]["url"]}">{punt[0]["titolo_html"]}</a> <time datetime="{punt[0]["data"]}">({data_en(punt[0]["data"])})</time></p>
    {blocchi}
  </main>
</div>
'''
    desc_idx = (f'English edition of “{SERIE_EN}”, the daily column by Riccardo Benotti on Pope Leo XIV: '
                f'{len(punt)} instalments, from {data_en(punt[-1]["data"])} to {data_en(punt[0]["data"])}.')
    graph = [{"@type": "CollectionPage", "@id": SITE + "/en/filo/", "url": SITE + "/en/filo/", "name": SERIE_EN + " – English edition",
              "description": INTRO_EN, "inLanguage": "en", "isPartOf": {"@id": SITE + "/#sito"}, "mainEntity": {"@id": SITE + "/en/filo/#serie"},
              "author": {"@id": SITE + "/#riccardo-benotti"}}, _serie_ld_en(), bld]
    _pagina_en(f'{SERIE_EN}: Pope Leo XIV, day by day, in English | Riccardo Benotti', desc_idx, '/en/filo/', body, graph,
               alt=[('it', '/filo/'), ('en', '/en/filo/'), ('x-default', '/filo/')], switch='/filo/')
    urls.append(('/en/filo/', punt[0]['data']))

    # --- pagine mensili /en/filo/AAAA/MM/
    chiavi = sorted(mesi, reverse=True)
    for i, k in enumerate(chiavi):
        lista = mesi[k]
        nome = f'{MONTHS[int(k[5:7]) - 1]} {k[:4]}'
        voci = ''
        for p in lista:
            th = ''
            if p.get('foto'):
                th = f'<a class="th" href="{p["url"]}" tabindex="-1" aria-hidden="true"><img src="/img/filo/{p["foto"]}" alt="" loading="lazy" width="160" height="107"{fuoco(p)}></a>'
            voci += f'''
      <li class="voce-mese">
        {th}<div><time class="mono" datetime="{p["data"]}">{data_en(p["data"])}{bandiera(p, "en")}</time>
        <h2><a href="{p["url"]}">{p["titolo_html"]}</a></h2>
        <p>{html.escape(typo(p["sintesi"]) if p.get("sintesi") else taglia(p["sommario"], 260))}</p></div>
      </li>'''
        prec = chiavi[i + 1] if i + 1 < len(chiavi) else None
        succ = chiavi[i - 1] if i > 0 else None
        mu = lambda x: f'/en/filo/{x[:4]}/{x[5:7]}/'
        mn = lambda x: f'{MONTHS[int(x[5:7]) - 1]} {x[:4]}'
        vic = '<nav class="vicine" aria-label="Adjacent months">'
        vic += f'<a href="{mu(prec)}"><span class="label">← Previous month</span>{mn(prec)}</a>' if prec else '<span></span>'
        vic += f'<a href="{mu(succ)}" style="text-align:right"><span class="label">Next month →</span>{mn(succ)}</a>' if succ else '<span></span>'
        vic += '</nav>'
        path, path_it = mu(k), f'/filo/{k[:4]}/{k[5:7]}/'
        bric, bld = _briciole([('Home', '/en/'), (SERIE_EN, '/en/filo/'), (nome, None)], 'Breadcrumb')
        body = f'''<div class="wrap">
  <main id="contenuto" class="pagina larga">
    {bric}
    <span class="label gold">{SERIE_EN} · {len(lista)} instalments</span>
    <h1>The Thread of the Day, <em>{nome}</em></h1>
    {SEGNO}
    <p class="intro">The {nome} instalments of Riccardo Benotti’s daily column on Pope Leo XIV, in English. <a href="{path_it}" hreflang="it" lang="it">The Italian originals</a>.{_riga_mese_t('en', k)}</p>
    <ol class="lista-mese filo-linea">{voci}
    </ol>
    {vic}
  </main>
</div>
'''
        graph = [{"@type": "CollectionPage", "@id": SITE + path, "url": SITE + path, "name": f'{SERIE_EN} – {nome}',
                  "inLanguage": "en", "isPartOf": {"@id": SITE + "/en/filo/"},
                  "hasPart": [{"@type": "NewsArticle", "headline": p['titolo_txt'][:110], "url": SITE + p['url'], "datePublished": p['pubblicato']} for p in lista]},
                 bld]
        _pagina_en(f'Pope Leo XIV, {nome}: instalments of “{SERIE_EN}” | Riccardo Benotti',
                   taglia(f'The {len(lista)} instalments of {nome} of “{SERIE_EN}”, Riccardo Benotti’s daily column on the pontificate of Leo XIV: '
                          + '; '.join(p['titolo_txt'] for p in lista[:3]), 158), path, body, graph,
                   alt=[('it', path_it), ('en', path), ('x-default', path_it)], switch=path_it)
        urls.append((path, max([lista[0]['data']] + [q['aggiornato'] for q in lista if q.get('aggiornato')])))

    # --- una pagina per puntata
    for i, p in enumerate(punt):
        prec = punt[i + 1] if i + 1 < len(punt) else None
        succ = punt[i - 1] if i > 0 else None
        vic = '<nav class="vicine" aria-label="Adjacent instalments">'
        vic += f'<a href="{prec["url"]}" rel="prev"><span class="label">← Previous instalment</span>{prec["titolo_html"]}</a>' if prec else '<span></span>'
        vic += f'<a href="{succ["url"]}" rel="next" style="text-align:right"><span class="label">Next instalment →</span>{succ["titolo_html"]}</a>' if succ else '<span></span>'
        vic += '</nav>'
        fig, grande, gw, gh, w, h, alt_img = '', None, None, None, None, None, ''
        if p.get('foto'):
            w, h = Image.open(PUB / 'img' / 'filo' / p['foto']).size
            alt_img = html.escape(('Photo of the instalment of ' + data_en(p['data']) + ': ' + p['titolo_txt'])[:180])
            cap = f'<figcaption>Photo {html.escape(p["credito"])}</figcaption>' if p.get('credito') else ''
            g = p['foto'].rsplit('.', 1)[0] + '-1200.webp'
            if (PUB / 'img' / 'filo' / g).exists():
                grande = g
                gw, gh = Image.open(PUB / 'img' / 'filo' / g).size
            srcset = f' srcset="/img/filo/{p["foto"]} {w}w, /img/filo/{grande} {gw}w" sizes="(max-width: 760px) 100vw, 720px"' if grande else ''
            fig = f'<figure class="foto-grande"><img src="/img/filo/{p["foto"]}"{srcset} width="{w}" height="{h}" alt="{alt_img}" fetchpriority="high">{cap}</figure>'
        bric, bld = _briciole([('Home', '/en/'), (SERIE_EN, '/en/filo/'), (taglia(p['titolo_txt'], 60), None)], 'Breadcrumb')
        nota = NOTA_BASE.format(it=p['url_it']) + (' ' + p['nota'] if p.get('nota') else '')
        # summary written for the site, shown under the headline (inline style, so the shared stylesheet stays the same)
        modificato = p.get('modificato') or ((p['aggiornato'] + 'T12:00:00+01:00') if p.get('aggiornato') else p['pubblicato'])
        dek = (f'<p class="in-breve" style="font-family:var(--display);font-size:1.2rem;line-height:1.45;color:var(--ink-soft);margin:-0.5rem 0 1.3rem;max-width:40em">'
               f'{html.escape(typo(p["sintesi"]), quote=False)}</p>\n        ') if p.get('sintesi') else ''
        body = f'''<div class="wrap">
  <main id="contenuto" class="pagina">
    {bric}
    <article{attr_paese(p)}>
      <header>
        <span class="label gold"><a href="/en/filo/">{SERIE_EN}</a> · <time datetime="{p["pubblicato"]}">{data_en(p["data"])}</time>{_nome_paese_en(p)}</span>
        <h1>{p["titolo_html"]}</h1>
        {dek}<p class="firma-art">by <a href="/en/" rel="author">Riccardo Benotti</a></p>
      </header>
      {fig}
      <div class="testo">{"".join(p["paras"])}</div>
      <div class="filo-chiusa">{CHIUSA}</div>{profili_html(p.get("profili"))}
      <p class="nota-trad">{nota}</p>
      {_fonti_en(p)}
      {temi_chip_en(p)}
      <div class="meta puntata-meta"><a href="{p["url_it"]}" hreflang="it" lang="it">Read the Italian original</a><a href="{p["linkedin"]}">The Italian post on LinkedIn</a><a href="/en/filo/">All instalments in English</a></div>
    </article>
    {vic}
  </main>
</div>
'''
        art = {"@type": "NewsArticle", "@id": SITE + p['url'] + '#articolo', "headline": p['titolo_txt'][:110],
               "description": p['descrizione'], "datePublished": p['pubblicato'], "dateModified": modificato,
               **({"abstract": typo(p['sintesi'])} if p.get('sintesi') else {}),
               "inLanguage": "en", "url": SITE + p['url'], "mainEntityOfPage": SITE + p['url'],
               "wordCount": p['parole'], "articleSection": SERIE_EN,
               "translationOfWork": {"@id": SITE + p['url_it'] + '#articolo'},
               "author": {"@type": "Person", "@id": SITE + "/#riccardo-benotti", "name": "Riccardo Benotti", "url": SITE + "/en/"},
               "publisher": {"@id": SITE + "/#riccardo-benotti"},
               "isPartOf": {"@id": SITE + "/en/filo/#serie"}, "about": LEONE_LD_EN,
               "keywords": "Pope Leo XIV, Leo XIV, Holy See, Vatican, " + SERIE_EN + ", " + data_en(p['data']) + (", " + p['parole_chiave'] if p.get('parole_chiave') else '')}
        if p.get('paese'):
            art["contentLocation"] = {"@type": "Country", "name": PAESI[p['paese']][1], "sameAs": "https://www.wikidata.org/wiki/" + PAESI[p['paese']][2]}
        if p.get('profili'):
            art["mentions"] = profili_ld(p['profili'])
        if p.get('fonti'):
            art["isBasedOn"] = [{"@type": "WebPage", "name": t, "url": u, "publisher": {"@type": "Organization", "name": _editore(u)}} for t, u in p['fonti']]
        if p.get('foto'):
            art["thumbnailUrl"] = SITE + '/img/filo/' + p['foto']
            art["image"] = {"@type": "ImageObject", "url": SITE + '/img/filo/' + (grande or p['foto']), "width": gw or w, "height": gh or h,
                            **({"creditText": p['credito'], "copyrightNotice": "© " + p['credito'],
                                "creator": {"@type": "Organization", "name": p['credito']},
                                "license": SITE + "/crediti/", "acquireLicensePage": SITE + "/crediti/"} if p.get('credito') else {})}
        else:  # puntata senza foto: l'immagine del sito, perché ai motori serva comunque un'immagine dell'articolo
            art["image"] = SITE + '/img/og-2.jpg'
        extra = (f'<meta property="article:published_time" content="{p["pubblicato"]}">\n'
                 f'<meta property="article:modified_time" content="{modificato}">\n'
                 f'<meta property="article:author" content="{SITE}/en/">\n<meta property="article:section" content="{SERIE_EN}">\n')
        if p.get('foto'):
            extra += (f'<meta property="og:image:width" content="{gw or w}">\n<meta property="og:image:height" content="{gh or h}">\n'
                      f'<meta property="og:image:alt" content="{alt_img}">\n<meta name="twitter:image:alt" content="{alt_img}">\n')
        if prec:
            extra += f'<link rel="prev" href="{SITE}{prec["url"]}">\n'
        if succ:
            extra += f'<link rel="next" href="{SITE}{succ["url"]}">\n'
        _pagina_en(titolo_seo_en(p), p['descrizione'], p['url'], body, [art, _serie_ld_en(), bld],
                   alt=[('it', p['url_it']), ('en', p['url']), ('x-default', p['url_it'])], switch=p['url_it'],
                   og_type='article', img=('filo/' + (grande or p['foto'])) if p.get('foto') else None, extra=extra)
        urls.append((p['url'], p.get('aggiornato') or p['data'], ('filo/' + (grande or p['foto'])) if p.get('foto') else None))

    # --- feed RSS (ultime 40 puntate in inglese)
    items = ''
    for p in punt[:40]:
        dt = datetime.datetime.fromisoformat(p['pubblicato'])
        enc = f'<enclosure url="{SITE}/img/filo/{p["foto"]}" type="image/webp" length="{(PUB / "img" / "filo" / p["foto"]).stat().st_size}"/>' if p.get('foto') else ''
        items += (f'<item><title>{html.escape(p["titolo_txt"])}</title><link>{SITE}{p["url"]}</link><guid isPermaLink="true">{SITE}{p["url"]}</guid>'
                  f'<pubDate>{format_datetime(dt)}</pubDate><dc:creator>Riccardo Benotti</dc:creator>'
                  f'<description>{html.escape("".join(p["paras"]))}</description>{enc}</item>\n')
    rss = f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom" xmlns:dc="http://purl.org/dc/elements/1.1/">
<channel>
<title>{SERIE_EN} (English)</title>
<link>{SITE}/en/filo/</link>
<atom:link href="{SITE}/en/filo/feed.xml" rel="self" type="application/rss+xml"/>
<atom:link href="https://pubsubhubbub.appspot.com/" rel="hub"/>
<description>{html.escape(INTRO_EN)}</description>
<language>en</language>
<copyright>Riccardo Benotti</copyright>
{items}</channel>
</rss>
'''
    write('/en/filo/feed.xml', rss)
    return urls, punt


def _meta_en(p):
    foto = f'<span>Photo {html.escape(p["credito"])}</span>' if p.get('credito') else ''
    return (f'<div class="meta">{foto}<a href="{p["url_it"]}" hreflang="it" lang="it">Read the Italian original</a>'
            f'<a href="{p["linkedin"]}">The Italian post on LinkedIn</a></div>')


def home_items_en(punt):
    """Apertura e due richiami per la home /en/, come nella home italiana."""
    q = {**punt[0], 'alt': 'Photo of the instalment of ' + data_en(punt[0]['data']) + ': ' + punt[0]['titolo_txt'][:150]}
    return (apertura_html(q, data_en, 'Read the instalment', _nome_paese_en, figura(q, lazy=False, grande=True))
            + precedenti_html(punt[1:3], lambda d: data_en(d).rsplit(' ', 1)[0], 'Previous instalments',
                              f'All {len(punt)} instalments in English', '/en/filo/') + numeri_home('en'))
