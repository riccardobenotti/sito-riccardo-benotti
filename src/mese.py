# «Leone, il filo del mese»: un editoriale al mese che rilegge le puntate e ne tira fuori le notizie vere.
# Dati in data/mese.json (il più recente in cima). Eseguito da build.py (usa le sue funzioni e quelle di archivio.py).
from calendar import monthrange
SERIE_MESE = 'Leone, il filo del mese'
INTRO_MESE = ('Una volta al mese, un editoriale di Riccardo Benotti che rilegge le puntate del filo del giorno '
              'e porta in superficie quello che il mese di papa Leone XIV ha davvero detto, oltre la cronaca.')


def _par_mese(par, link, usati):
    t = html.escape(typo(par), quote=False)
    for frase, data in link:
        if data in usati:
            continue
        f = html.escape(typo(frase), quote=False)
        if f in t:
            t = t.replace(f, f'<a href="/filo/{data}/">{f}</a>', 1)
            usati.add(data)
    return re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)


def filo_mese(puntate):
    voci = json.loads((ROOT / 'data' / 'mese.json').read_text())
    if not voci:
        return []
    urls = []
    per_data = {p['slug']: p for p in puntate}
    serie = {"@type": "CreativeWorkSeries", "@id": SITE + "/filo/mese/#serie", "name": SERIE_MESE, "url": SITE + "/filo/mese/",
             "inLanguage": "it", "author": {"@id": SITE + "/#riccardo-benotti"}, "about": LEONE_LD}
    for i, v in enumerate(voci):
        nome = _mese(v['mese'] + '-01')
        path = f'/filo/mese/{v["slug"]}/'
        v['url'] = path
        usati = set()
        paras = [_par_mese(x, [l for l in v.get('link', []) if l[1] in per_data], usati) for x in v['paragrafi']]
        testo_piano = ' '.join(x.replace('**', '') for x in v['paragrafi'])
        fig = ''
        grande = None
        if v.get('foto'):
            from PIL import Image
            w, h = Image.open(PUB / 'img' / 'filo' / v['foto']).size
            grande = v['foto'].rsplit('.', 1)[0] + '-1200.webp'
            if (PUB / 'img' / 'filo' / grande).exists():
                gw, gh = Image.open(PUB / 'img' / 'filo' / grande).size
            else:
                grande, gw, gh = None, w, h
            srcset = f' srcset="/img/filo/{v["foto"]} {w}w, /img/filo/{grande} {gw}w" sizes="(max-width: 760px) 100vw, 720px"' if grande else ''
            alt = html.escape(v.get('didascalia') or v['titolo'])
            cap = html.escape(v.get('didascalia', '')) + (f'. Foto {html.escape(v["credito"])}' if v.get('credito') else '')
            fig = f'<figure class="foto-grande"><img src="/img/filo/{v["foto"]}"{srcset} width="{w}" height="{h}" alt="{alt}" fetchpriority="high"><figcaption>{cap}</figcaption></figure>'
        prec = voci[i + 1] if i + 1 < len(voci) else None
        succ = voci[i - 1] if i > 0 else None
        vic = ''
        if prec or succ:
            vic = '<nav class="vicine" aria-label="Mesi vicini">'
            vic += f'<a href="/filo/mese/{prec["slug"]}/" rel="prev"><span class="label">← Mese precedente</span>{html.escape(prec["titolo"])}</a>' if prec else '<span></span>'
            vic += f'<a href="/filo/mese/{succ["slug"]}/" rel="next" style="text-align:right"><span class="label">Mese successivo →</span>{html.escape(succ["titolo"])}</a>' if succ else '<span></span>'
            vic += '</nav>'
        n_punt = sum(1 for p in puntate if p['data'].startswith(v['mese']))
        bric, bld = _briciole([('Home', '/'), (SERIE, '/filo/'), ('Il filo del mese', '/filo/mese/'), (nome.capitalize(), None)])
        dek = (f'<p class="in-breve" style="font-family:var(--display);font-size:1.2rem;line-height:1.45;color:var(--ink-soft);margin:-0.5rem 0 1.3rem;max-width:40em">'
               f'{html.escape(typo(v["sommario"]), quote=False)}</p>\n        ')
        body = f'''<div class="wrap">
  <main id="contenuto" class="pagina">
    {bric}
    <article>
      <header>
        <span class="label gold"><a href="/filo/mese/">{SERIE_MESE}</a> · <time datetime="{v["mese"]}">{nome}</time></span>
        <h1>{html.escape(v["titolo"])}</h1>
        {dek}<p class="firma-art">di <a href="/" rel="author">Riccardo Benotti</a> · <time datetime="{v["pubblicato"]}">{data_it(v["pubblicato"][:10])}</time></p>
      </header>
      {fig}
      <div class="testo">{''.join(f'<p>{x}</p>' for x in paras)}</div>
      <div class="filo-chiusa">{CHIUSA}</div>
      <div class="meta puntata-meta"><a href="{_mese_url(v["mese"] + "-01")}">Le {n_punt} puntate di {nome}</a><a href="/filo/">Tutte le puntate del filo del giorno</a></div>
    </article>
    {vic}
  </main>
</div>
'''
        img_url = SITE + '/img/filo/' + (grande or v['foto']) if v.get('foto') else SITE + '/img/og-2.jpg'
        art = {"@type": "AnalysisNewsArticle", "@id": SITE + path + '#articolo', "headline": v['titolo'],
               "alternativeHeadline": f'Papa Leone XIV, {nome}', "description": typo(v['sommario']), "abstract": typo(v['sommario']),
               "datePublished": v['pubblicato'], "dateModified": v.get('modificato', v['pubblicato']),
               "inLanguage": "it", "url": SITE + path, "mainEntityOfPage": SITE + path,
               "wordCount": len(testo_piano.split()), "articleSection": SERIE_MESE,
               "author": {"@type": "Person", "@id": SITE + "/#riccardo-benotti", "name": "Riccardo Benotti", "url": SITE + "/"},
               "publisher": {"@id": SITE + "/#riccardo-benotti"}, "isPartOf": {"@id": SITE + "/filo/mese/#serie"}, "about": LEONE_LD,
               "temporalCoverage": f'{v["mese"]}-01/{v["mese"]}-{monthrange(int(v["mese"][:4]), int(v["mese"][5:]))[1]:02d}',
               "keywords": f'Leone XIV, papa Leone XIV, {nome}, {SERIE_MESE}, Santa Sede',
               "image": img_url,
               "isBasedOn": [{"@id": SITE + p['url'] + '#articolo'} for p in puntate if p['data'].startswith(v['mese'])]}
        extra = (f'<meta property="article:published_time" content="{v["pubblicato"]}">\n'
                 f'<meta property="article:author" content="{SITE}/">\n<meta property="article:section" content="{SERIE_MESE}">\n')
        _pagina(v.get('seo') or f'Papa Leone XIV, {nome}: {v["titolo"]} | Il filo del mese', taglia(typo(v['sommario']), 158), path, body,
                [art, serie, bld], og_type='article', img=('filo/' + (grande or v['foto'])) if v.get('foto') else None, extra=extra,
                alt=[('it', path), ('x-default', path)])
        urls.append((path, (v.get('modificato') or v['pubblicato'])[:10], ('filo/' + (grande or v['foto'])) if v.get('foto') else None))

    # --- indice /filo/mese/
    righe = ''
    for v in voci:
        th = f'<a class="th" href="{v["url"]}" tabindex="-1" aria-hidden="true"><img src="/img/filo/{v["foto"]}" alt="" loading="lazy" width="160" height="107"></a>' if v.get('foto') else ''
        righe += f'''
      <li class="voce-mese">
        {th}<div><time class="mono" datetime="{v["mese"]}">{_mese(v["mese"] + "-01")}</time>
        <h2><a href="{v["url"]}">{html.escape(v["titolo"])}</a></h2>
        <p>{html.escape(typo(v["sommario"]), quote=False)}</p></div>
      </li>'''
    bric, bld = _briciole([('Home', '/'), (SERIE, '/filo/'), ('Il filo del mese', None)])
    body = f'''<div class="wrap">
  <main id="contenuto" class="pagina larga">
    {bric}
    <span class="label gold">Editoriale mensile</span>
    <h1>Leone, <em>il filo del mese</em></h1>
    {SEGNO}
    <p class="intro">{html.escape(INTRO_MESE)} Le puntate quotidiane sono nell’<a href="/filo/">archivio del filo del giorno</a>.</p>
    <ol class="lista-mese filo-linea">{righe}
    </ol>
  </main>
</div>
'''
    graph = [{"@type": "CollectionPage", "@id": SITE + "/filo/mese/", "url": SITE + "/filo/mese/", "name": SERIE_MESE,
              "description": INTRO_MESE, "inLanguage": "it", "isPartOf": {"@id": SITE + "/#sito"}, "mainEntity": {"@id": SITE + "/filo/mese/#serie"},
              "author": {"@id": SITE + "/#riccardo-benotti"}}, serie, bld]
    _pagina(f'{SERIE_MESE}: il mese di papa Leone XIV | Riccardo Benotti', taglia(INTRO_MESE, 158), '/filo/mese/', body, graph,
            alt=[('it', '/filo/mese/'), ('x-default', '/filo/mese/')])
    urls.append(('/filo/mese/', voci[0]['pubblicato'][:10]))
    return urls
