# «Leone, il filo del giorno» in spagnolo: indice /es/filo/, pagine mensili, una pagina per puntata, feed RSS.
# Ricalca filo_en.py (ne usa _md e _editore). I testi spagnoli stanno in data/filo_es.json:
# una voce per puntata (slug, titolo, testo, sintesi, fonti, nota). Nel testo: **grassetto** e ~~corsivo~~.
# L'originale italiano resta il testo di riferimento: ogni pagina spagnola rimanda alla pagina italiana (hreflang).
# Gli indirizzi spagnoli esistenti (ES_ALT, italiano -> spagnolo) si calcolano prima di scrivere qualsiasi pagina:
# head() li usa per aggiungere hreflang="es" alle pagine italiane e inglesi corrispondenti.

MESES = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre']
INTRO_ES = ('Cada día, desde diciembre de 2025, una lectura de las noticias y de la agenda del papa León XIV, unidas por un solo hilo: '
            'audiencias, viajes, documentos, nombramientos, las palabras del Papa y de la Santa Sede. La columna la escribe '
            'Riccardo Benotti en italiano, donde se publica primero, y aparece aquí en una adaptación al español.')
NOTA_BASE_ES = 'Adaptación al español del <a href="{it}" hreflang="it" lang="it">original italiano</a>, que sigue siendo el texto de referencia.'
LEONE_LD_ES = {"@type": "Person", "name": "Papa León XIV", "alternateName": ["León XIV", "Robert Francis Prevost"],
               "sameAs": ["https://www.wikidata.org/wiki/Q6109517", "https://es.wikipedia.org/wiki/Le%C3%B3n_XIV"]}
SERIE_ES = 'León, el hilo del día'
ORIGINALE_ES = 'Publicado originalmente en italiano como <a href="/filo/" hreflang="it" lang="it"><i>Leone, il filo del giorno</i></a>.'
# nomi dei paesi in spagnolo (stesse sigle di PAESI)
PAISES = {'uy': 'Uruguay', 'ar': 'Argentina', 'pe': 'Perú', 'fr': 'Francia', 'es': 'España', 'mc': 'Mónaco',
          'dz': 'Argelia', 'cm': 'Camerún', 'ao': 'Angola', 'gq': 'Guinea Ecuatorial', 'it': 'Italia'}


def data_es(iso):
    y, m, d = map(int, iso.split('-'))
    return f'{d} de {MESES[m-1]} de {y}'


def mes_es(k):
    return f'{MESES[int(k[5:7]) - 1]} de {k[:4]}'


def carica_es():
    f = ROOT / 'data' / 'filo_es.json'
    return {e['slug']: e for e in json.loads(f.read_text())} if f.exists() else {}


def calcola_es_alt(puntate_it, ES):
    """Pagine italiane che hanno una versione spagnola: indirizzo italiano -> indirizzo spagnolo."""
    m = {'/': '/es/'}
    if not any(p['slug'] in ES for p in puntate_it):
        return m
    m['/filo/'] = '/es/filo/'
    m['/filo/leone-xiv-in-numeri/'] = '/es/filo/leon-xiv-en-cifras/'
    for p in puntate_it:
        if p['slug'] in ES:
            m[p['url']] = f'/es/filo/{p["slug"]}/'
            k = p['data'][:7]
            m[f'/filo/{k[:4]}/{k[5:7]}/'] = f'/es/filo/{k[:4]}/{k[5:7]}/'
    return m


def puntata_es(p, e):
    """Puntata spagnola: dati della puntata italiana p (data, urn, foto, credito, paese) con i testi di e."""
    titolo_txt = typo(e['titolo'])
    paras = [x.strip() for x in e['testo'].split('\n') if x.strip()]
    paras_html = [f'<p>{_md(x)}</p>' for x in paras]
    plain = [html.unescape(re.sub(r'<[^>]+>', '', h)) for h in paras_html]
    desc = typo(e['sintesi']) if e.get('sintesi') else plain[0]
    if e.get('descrizione_seo'):
        desc = e['descrizione_seo']
    return {**p, 'titolo_html': html.escape(titolo_txt, quote=False), 'titolo_txt': titolo_txt, 'paras': paras_html,
            'sommario': plain[0], 'descrizione': taglia(desc, 158), 'fonti': e['fonti'], 'sintesi': e.get('sintesi'), 'aggiornato': e.get('aggiornato'), 'modificato': e.get('modificato'), 'profili': e.get('profili'), 'parole_chiave': e.get('parole_chiave'),
            'nota': e.get('nota', ''), 'seo': e.get('seo'), 'url_it': p['url'], 'url': f'/es/filo/{p["slug"]}/',
            'parole': len(re.sub(r'<[^>]+>', ' ', ' '.join(paras_html)).split())}


def titolo_seo_es(p):
    pre = f'Papa León XIV, {data_es(p["data"])}: '
    if p.get('seo'):
        return pre + p['seo']
    cap = max(88 - len(pre), 30)
    t = p['titolo_txt']
    frasi = re.split(r'(?<=[.!?»”"])\s+(?=[A-ZÁÉÍÓÚÑ«“"])', t)
    prima = frasi[0].rstrip('.')
    if len(prima) >= 20:
        t = prima
    if len(t) > cap:
        taglio = max((i for i in (t.rfind(sep, 0, cap + 1) for sep in (': ', '. ', ', ', ' – ', ' y ', ' pero ', ' para ', ' con ')) if i >= 35), default=None)
        t = t[:taglio] if taglio else t[:cap + 1].rsplit(' ', 1)[0]
        parole = t.split(' ')
        while len(parole) > 3 and re.fullmatch(r'(?i)(y|e|o|u|de|del|a|al|en|con|por|para|el|la|los|las|un|una|que|pero|no|es|son|sobre)', parole[-1].strip(',;:')):
            parole.pop()
        t = ' '.join(parole).rstrip(',;:.–—-')
        if t.count('«') > t.count('»'):
            t = t.rstrip(' ,;:.–—-') + '…»'
    return pre + t


def _serie_ld_es():
    return {"@type": "CreativeWorkSeries", "@id": SITE + "/es/filo/#serie", "name": SERIE_ES, "alternateName": "Leone, il filo del giorno", "url": SITE + "/es/filo/",
            "inLanguage": "es", "author": {"@id": SITE + "/#riccardo-benotti"}, "about": LEONE_LD_ES,
            "translationOfWork": {"@id": SITE + "/filo/#serie"}}


def _nome_paese_es(p):
    c = p.get('paese')
    return f'<span class="paese-nome">{html.escape(PAISES[c])}</span>' if c else ''


def _fonti_es(p):
    if not p.get('fonti'):
        return ''
    li = ''.join(f'<li><a href="{html.escape(u)}">{html.escape(t)}</a></li>' for t, u in p['fonti'])
    return f'<div class="fonti"><span class="label">Fuentes</span><ul>{li}</ul></div>'


def _alt_es(path_it, path_es, path_en=None):
    a = [('it', path_it)]
    if path_en:
        a.append(('en', path_en))
    return a + [('es', path_es), ('x-default', path_it)]


def _pagina_es(title, desc, path, body, graph, alt, switch, og_type='website', img=None, extra=''):
    page = head('es', title, desc, path, alt=alt, og_type=og_type,
                jsonld={"@context": "https://schema.org", "@graph": graph}, extra=extra)
    page = page.replace(f'title="Leone, il filo del giorno" href="{SITE}/filo/feed.xml"', f'title="León, el hilo del día" href="{SITE}/es/filo/feed.xml"')
    if img:
        page = page.replace(f'{SITE}/img/og-2.jpg', f'{SITE}/img/{img}').replace(
            '<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n', '')
    write(path, page + nav('es', False, switch) + body + footer('es') + '</body>\n</html>\n')


def filo_es(puntate_it, ES, EN):
    """Genera le pagine spagnole. Restituisce l'elenco per la sitemap e le puntate spagnole (dalla più recente)."""
    from PIL import Image
    urls = []
    punt = [puntata_es(p, ES[p['slug']]) for p in puntate_it if p['slug'] in ES]
    if not punt:
        return urls, punt
    en_mesi = {p['data'][:7] for p in puntate_it if p['slug'] in EN}

    # --- indice /es/filo/
    mesi = {}
    for p in punt:
        mesi.setdefault(p['data'][:7], []).append(p)
    blocchi = ''
    for k in sorted(mesi, reverse=True):
        righe = ''.join(f'\n        <li><time class="mono" datetime="{p["data"]}">{data_es(p["data"])}</time><a href="{p["url"]}">{p["titolo_html"]}</a></li>' for p in mesi[k])
        blocchi += f'''
    <section class="mese" id="m{k}">
      <h2><a href="/es/filo/{k[:4]}/{k[5:7]}/">{mes_es(k).capitalize()}</a></h2>
      <ol class="archivio filo-linea">{righe}
      </ol>
    </section>'''
    bric, bld = _briciole([('Inicio', '/es/'), (SERIE_ES, None)], 'Ruta de navegación')
    n_it, n_en = len(puntate_it), sum(1 for p in puntate_it if p['slug'] in EN)
    body = f'''<div class="wrap">
  <main id="contenuto" class="pagina larga">
    {bric}
    <span class="label gold">Columna diaria · {len(punt)} {"entrega" if len(punt) == 1 else "entregas"} en español</span>
    <h1>León, <em>el hilo del día</em></h1>
    {SEGNO}
    <p class="intro">{html.escape(INTRO_ES)} <a href="{LINKEDIN}">Síguela en LinkedIn</a> o con el <a href="/es/filo/feed.xml">canal RSS</a>.</p>
    <p class="nota-trad">{ORIGINALE_ES}</p>
    {_riga_mese_t('es')}<p class="ultima-p"><span class="label">El pontificado</span> <a href="/es/filo/leon-xiv-en-cifras/">León XIV en cifras: viajes, audiencias, santos y cardenales</a></p>
    <p class="ultima-p"><span class="label">En italiano</span> <a href="/filo/" hreflang="it" lang="it">El archivo completo: {n_it} entregas</a></p>
    <p class="ultima-p"><span class="label">En inglés</span> <a href="/en/filo/" hreflang="en" lang="en">Leo, the Thread of the Day: {n_en} entregas</a></p>
    <p class="ultima-p"><span class="label">Última entrega</span> <a href="{punt[0]["url"]}">{punt[0]["titolo_html"]}</a> <time datetime="{punt[0]["data"]}">({data_es(punt[0]["data"])})</time></p>
    {blocchi}
  </main>
</div>
'''
    desc_idx = (f'Edición en español de «{SERIE_ES}», la columna diaria de Riccardo Benotti sobre el papa León XIV: '
                f'las noticias del pontificado día a día, a partir de los textos oficiales de la Santa Sede.')
    graph = [{"@type": "CollectionPage", "@id": SITE + "/es/filo/", "url": SITE + "/es/filo/", "name": SERIE_ES + " – edición en español",
              "description": INTRO_ES, "inLanguage": "es", "isPartOf": {"@id": SITE + "/#sito"}, "mainEntity": {"@id": SITE + "/es/filo/#serie"},
              "author": {"@id": SITE + "/#riccardo-benotti"}}, _serie_ld_es(), bld]
    _pagina_es(f'{SERIE_ES}: el papa León XIV, día a día, en español | Riccardo Benotti', desc_idx, '/es/filo/', body, graph,
               alt=_alt_es('/filo/', '/es/filo/', '/en/filo/' if EN else None), switch='/filo/')
    urls.append(('/es/filo/', punt[0]['data']))

    # --- pagine mensili /es/filo/AAAA/MM/
    chiavi = sorted(mesi, reverse=True)
    for i, k in enumerate(chiavi):
        lista = mesi[k]
        nome = mes_es(k)
        voci = ''
        for p in lista:
            th = ''
            if p.get('foto'):
                th = f'<a class="th" href="{p["url"]}" tabindex="-1" aria-hidden="true"><img src="/img/filo/{p["foto"]}" alt="" loading="lazy" width="160" height="107"{fuoco(p)}></a>'
            voci += f'''
      <li class="voce-mese">
        {th}<div><time class="mono" datetime="{p["data"]}">{data_es(p["data"])}</time>
        <h2><a href="{p["url"]}">{p["titolo_html"]}</a></h2>
        <p>{html.escape(typo(p["sintesi"]) if p.get("sintesi") else taglia(p["sommario"], 260))}</p></div>
      </li>'''
        prec = chiavi[i + 1] if i + 1 < len(chiavi) else None
        succ = chiavi[i - 1] if i > 0 else None
        mu = lambda x: f'/es/filo/{x[:4]}/{x[5:7]}/'
        vic = '<nav class="vicine" aria-label="Meses cercanos">'
        vic += f'<a href="{mu(prec)}"><span class="label">← Mes anterior</span>{mes_es(prec)}</a>' if prec else '<span></span>'
        vic += f'<a href="{mu(succ)}" style="text-align:right"><span class="label">Mes siguiente →</span>{mes_es(succ)}</a>' if succ else '<span></span>'
        vic += '</nav>'
        path, path_it = mu(k), f'/filo/{k[:4]}/{k[5:7]}/'
        path_en = f'/en/filo/{k[:4]}/{k[5:7]}/' if k in en_mesi else None
        bric, bld = _briciole([('Inicio', '/es/'), (SERIE_ES, '/es/filo/'), (nome.capitalize(), None)], 'Ruta de navegación')
        body = f'''<div class="wrap">
  <main id="contenuto" class="pagina larga">
    {bric}
    <span class="label gold">{SERIE_ES} · {len(lista)} {"entrega" if len(lista) == 1 else "entregas"}</span>
    <h1>El hilo del día, <em>{nome}</em></h1>
    {SEGNO}
    <p class="intro">Las entregas de {nome} de la columna diaria de Riccardo Benotti sobre el papa León XIV, en español. <a href="{path_it}" hreflang="it" lang="it">Los originales en italiano</a>.</p>
    <ol class="lista-mese filo-linea">{voci}
    </ol>
    {vic}
  </main>
</div>
'''
        graph = [{"@type": "CollectionPage", "@id": SITE + path, "url": SITE + path, "name": f'{SERIE_ES} – {nome}',
                  "inLanguage": "es", "isPartOf": {"@id": SITE + "/es/filo/"},
                  "hasPart": [{"@type": "NewsArticle", "headline": p['titolo_txt'][:110], "url": SITE + p['url'], "datePublished": p['pubblicato']} for p in lista]},
                 bld]
        _pagina_es(f'Papa León XIV, {nome}: entregas de «{SERIE_ES}» | Riccardo Benotti',
                   taglia(f'Las entregas de {nome} de «{SERIE_ES}», la columna diaria de Riccardo Benotti sobre el pontificado de León XIV: '
                          + '. '.join(p['titolo_txt'] for p in lista[:3]), 158), path, body, graph,
                   alt=_alt_es(path_it, path, path_en), switch=path_it)
        urls.append((path, max([lista[0]['data']] + [q['aggiornato'] for q in lista if q.get('aggiornato')])))

    # --- una pagina per puntata
    for i, p in enumerate(punt):
        prec = punt[i + 1] if i + 1 < len(punt) else None
        succ = punt[i - 1] if i > 0 else None
        vic = '<nav class="vicine" aria-label="Entregas cercanas">'
        vic += f'<a href="{prec["url"]}" rel="prev"><span class="label">← Entrega anterior</span>{prec["titolo_html"]}</a>' if prec else '<span></span>'
        vic += f'<a href="{succ["url"]}" rel="next" style="text-align:right"><span class="label">Entrega siguiente →</span>{succ["titolo_html"]}</a>' if succ else '<span></span>'
        vic += '</nav>'
        fig, grande, gw, gh, w, h, alt_img = '', None, None, None, None, None, ''
        if p.get('foto'):
            w, h = Image.open(PUB / 'img' / 'filo' / p['foto']).size
            alt_img = html.escape(('Foto de la entrega del ' + data_es(p['data']) + ': ' + p['titolo_txt'])[:180])
            cap = f'<figcaption>Foto {html.escape(p["credito"])}</figcaption>' if p.get('credito') else ''
            g = p['foto'].rsplit('.', 1)[0] + '-1200.webp'
            if (PUB / 'img' / 'filo' / g).exists():
                grande = g
                gw, gh = Image.open(PUB / 'img' / 'filo' / g).size
            srcset = f' srcset="/img/filo/{p["foto"]} {w}w, /img/filo/{grande} {gw}w" sizes="(max-width: 760px) 100vw, 720px"' if grande else ''
            fig = f'<figure class="foto-grande"><img src="/img/filo/{p["foto"]}"{srcset} width="{w}" height="{h}" alt="{alt_img}" fetchpriority="high">{cap}</figure>'
        bric, bld = _briciole([('Inicio', '/es/'), (SERIE_ES, '/es/filo/'), (taglia(p['titolo_txt'], 60), None)], 'Ruta de navegación')
        nota = NOTA_BASE_ES.format(it=p['url_it']) + (' ' + p['nota'] if p.get('nota') else '')
        modificato = p.get('modificato') or ((p['aggiornato'] + 'T12:00:00+01:00') if p.get('aggiornato') else p['pubblicato'])
        dek = (f'<p class="in-breve" style="font-family:var(--display);font-size:1.2rem;line-height:1.45;color:var(--ink-soft);margin:-0.5rem 0 1.3rem;max-width:40em">'
               f'{html.escape(typo(p["sintesi"]), quote=False)}</p>\n        ') if p.get('sintesi') else ''
        en_url = f'/en/filo/{p["slug"]}/' if p['slug'] in EN else None
        en_link = f'<a href="{en_url}" hreflang="en" lang="en">Read it in English</a>' if en_url else ''
        body = f'''<div class="wrap">
  <main id="contenuto" class="pagina">
    {bric}
    <article{attr_paese(p)}>
      <header>
        <span class="label gold"><a href="/es/filo/">{SERIE_ES}</a> · <time datetime="{p["pubblicato"]}">{data_es(p["data"])}</time>{_nome_paese_es(p)}</span>
        <h1>{p["titolo_html"]}</h1>
        {dek}<p class="firma-art">de <a href="/es/" rel="author">Riccardo Benotti</a></p>
      </header>
      {fig}
      <div class="testo">{"".join(p["paras"])}</div>
      <div class="filo-chiusa">{CHIUSA}</div>{profili_html(p.get("profili"))}
      <p class="nota-trad">{nota}</p>
      {_fonti_es(p)}
      <div class="meta puntata-meta"><a href="{p["url_it"]}" hreflang="it" lang="it">Leer el original italiano</a>{en_link}<a href="{p["linkedin"]}">La publicación en LinkedIn (en italiano)</a><a href="/es/filo/">Todas las entregas en español</a></div>
    </article>
    {vic}
  </main>
</div>
'''
        art = {"@type": "NewsArticle", "@id": SITE + p['url'] + '#articolo', "headline": p['titolo_txt'][:110],
               "description": p['descrizione'], "datePublished": p['pubblicato'], "dateModified": modificato,
               **({"abstract": typo(p['sintesi'])} if p.get('sintesi') else {}),
               "inLanguage": "es", "url": SITE + p['url'], "mainEntityOfPage": SITE + p['url'],
               "wordCount": p['parole'], "articleSection": SERIE_ES,
               "translationOfWork": {"@id": SITE + p['url_it'] + '#articolo'},
               "author": {"@type": "Person", "@id": SITE + "/#riccardo-benotti", "name": "Riccardo Benotti", "url": SITE + "/es/"},
               "publisher": {"@id": SITE + "/#riccardo-benotti"},
               "isPartOf": {"@id": SITE + "/es/filo/#serie"}, "about": LEONE_LD_ES,
               "keywords": "Papa León XIV, León XIV, Santa Sede, Vaticano, " + SERIE_ES + ", " + data_es(p['data']) + (", " + p['parole_chiave'] if p.get('parole_chiave') else '')}
        if p.get('paese'):
            art["contentLocation"] = {"@type": "Country", "name": PAISES[p['paese']], "sameAs": "https://www.wikidata.org/wiki/" + PAESI[p['paese']][2]}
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
        else:
            art["image"] = SITE + '/img/og-2.jpg'
        extra = (f'<meta property="article:published_time" content="{p["pubblicato"]}">\n'
                 f'<meta property="article:modified_time" content="{modificato}">\n'
                 f'<meta property="article:author" content="{SITE}/es/">\n<meta property="article:section" content="{SERIE_ES}">\n')
        if p.get('foto'):
            extra += (f'<meta property="og:image:width" content="{gw or w}">\n<meta property="og:image:height" content="{gh or h}">\n'
                      f'<meta property="og:image:alt" content="{alt_img}">\n<meta name="twitter:image:alt" content="{alt_img}">\n')
        if prec:
            extra += f'<link rel="prev" href="{SITE}{prec["url"]}">\n'
        if succ:
            extra += f'<link rel="next" href="{SITE}{succ["url"]}">\n'
        _pagina_es(titolo_seo_es(p), p['descrizione'], p['url'], body, [art, _serie_ld_es(), bld],
                   alt=_alt_es(p['url_it'], p['url'], en_url), switch=p['url_it'],
                   og_type='article', img=('filo/' + (grande or p['foto'])) if p.get('foto') else None, extra=extra)
        urls.append((p['url'], p.get('aggiornato') or p['data'], ('filo/' + (grande or p['foto'])) if p.get('foto') else None))

    # --- feed RSS (ultime 40 puntate in spagnolo)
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
<title>{SERIE_ES} (español)</title>
<link>{SITE}/es/filo/</link>
<atom:link href="{SITE}/es/filo/feed.xml" rel="self" type="application/rss+xml"/>
<atom:link href="https://pubsubhubbub.appspot.com/" rel="hub"/>
<description>{html.escape(INTRO_ES)}</description>
<language>es</language>
<copyright>Riccardo Benotti</copyright>
{items}</channel>
</rss>
'''
    write('/es/filo/feed.xml', rss)
    return urls, punt


def home_items_es(punt):
    """Apertura e due richiami per la home /es/, come nella home italiana."""
    q = {**punt[0], 'alt': 'Foto de la entrega del ' + data_es(punt[0]['data']) + ': ' + punt[0]['titolo_txt'][:150]}
    prec = precedenti_html(punt[1:3], lambda d: data_es(d).rsplit(' de ', 1)[0], 'Entregas anteriores',
                           f'Todas las entregas en español', '/es/filo/') if len(punt) > 1 else ''
    return apertura_html(q, data_es, 'Leer la entrega', _nome_paese_es, figura(q, lazy=False, grande=True)) + prec + numeri_home('es')
