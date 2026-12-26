# Versione inglese delle pagine per tema e dei viaggi: /en/filo/topics/, /en/filo/topics/<slug_en>/, /en/filo/journeys/.
# Eseguito da build.py dopo filo_en.py e temi.py. Gli abbinamenti tema-puntata vengono dal testo italiano (calcola_temi):
# la pagina inglese elenca le puntate inglesi delle stesse puntate. Nomi e slug inglesi in data/temi.json (nome_en, slug_en);
# titoli dei viaggi in data/viaggi.json (titolo_en, periodo_en, intro_en).
TIPI_EN = [('persona', 'People', 'Person'), ('luogo', 'Places', 'Place'),
           ('evento', 'Liturgy and occasions', 'Thing'), ('tema', 'Topics', 'Thing')]
ETICHETTA_EN = {'persona': 'Person', 'luogo': 'Place', 'evento': 'Liturgy and occasions', 'tema': 'Topic'}
GRUPPI_VIAGGI_EN = {'annunciato': 'Upcoming', 'estero': 'Apostolic journeys', 'italia': 'Visits in Italy'}


def coppie_en(EN):
    """Pagine italiane con la corrispondente inglese (mesi, temi, viaggi, indice), calcolate prima di generarle per gli hreflang."""
    if not EN:
        return {}
    c = {'/filo/': '/en/filo/', '/filo/temi/': '/en/filo/topics/', '/filo/viaggi/': '/en/filo/journeys/'}
    for slug in EN:
        c[f'/filo/{slug[:4]}/{slug[5:7]}/'] = f'/en/filo/{slug[:4]}/{slug[5:7]}/'
    for t in json.loads((ROOT / 'data' / 'temi.json').read_text()):
        if t.get('slug_en'):
            c[f'/filo/temi/{t["slug"]}/'] = f'/en/filo/topics/{t["slug_en"]}/'
    # pagine di riferimento (riferimento.py)
    c['/filo/oggi/'] = '/en/filo/today/'
    c['/filo/leone-xiv-in-numeri/'] = '/en/filo/pope-leo-xiv-in-numbers/'
    c['/filo/collegio-cardinalizio/'] = '/en/filo/college-of-cardinals/'
    for v in json.loads((ROOT / 'data' / 'viaggi.json').read_text())['viaggi']:
        if v.get('pagina') and v.get('pagina_en'):
            c[f'/filo/viaggi/{v["pagina"]}/'] = f'/en/filo/journeys/{v["pagina_en"]}/'
    return c


def url_tema_en(t):
    return f'/en/filo/topics/{t["slug_en"]}/'


def temi_chip_en(p):
    """Riquadro «Topics» in fondo alla puntata inglese (massimo 6)."""
    if not p.get('temi'):
        return ''
    li = ''.join(f'<li><a href="{url_tema_en(t)}">{html.escape(t["nome_en"])}</a></li>' for t in p['temi'][:6])
    return f'<div class="temi-puntata"><span class="label">Topics</span><ul>{li}</ul></div>'


def _chip_en(temi, conta, escludi=None):
    return ''.join(f'<li><a href="{url_tema_en(t)}">{html.escape(t["nome_en"])}</a> <span class="n">{conta[t["slug"]]}</span></li>'
                   for t in temi if t['slug'] != escludi and conta.get(t['slug']))


def _passaggio_en(p_it, snip, p_en):
    """Il paragrafo inglese che corrisponde a quello italiano in cui compare il tema (stessa posizione), altrimenti il primo."""
    piani_it = [html.unescape(re.sub(r'<[^>]+>', '', x)) for x in p_it['paras']]
    piani_en = [html.unescape(re.sub(r'<[^>]+>', '', x)) for x in p_en['paras']]
    if len(piani_it) == len(piani_en) and snip in piani_it:
        return piani_en[piani_it.index(snip)]
    return p_en['sommario']


def temi_en(punt, TEMI):
    if not punt:
        return []
    urls = []
    per_slug = {p['slug']: p for p in punt}
    voci_t = {}
    for t in TEMI:
        voci_t[t['slug']] = [(per_slug[p['slug']], _passaggio_en(p, s, per_slug[p['slug']])) for p, s in t['hit'] if p['slug'] in per_slug]
    conta = {k: len(v) for k, v in voci_t.items()}
    TEMI_EN = [t for t in TEMI if conta[t['slug']] and t.get('slug_en')]

    for t in TEMI_EN:
        hit = voci_t[t['slug']]
        n = len(hit)
        tipo_ld = {x[0]: x[2] for x in TIPI_EN}[t['tipo']]
        voci = ''
        for p, snip in hit:
            th = ''
            if p.get('foto'):
                th = f'<a class="th" href="{p["url"]}" tabindex="-1" aria-hidden="true"><img src="/img/filo/{p["foto"]}" alt="" loading="lazy" width="160" height="107"{fuoco(p)}></a>'
            voci += f'''
      <li class="voce-mese">
        {th}<div><time class="mono" datetime="{p["data"]}">{data_en(p["data"])}{bandiera(p, "en")}</time>
        <h2><a href="{p["url"]}">{p["titolo_html"]}</a></h2>
        <p>{html.escape(taglia(snip, 260))}</p></div>
      </li>'''
        nome = html.escape(t['nome_en'])
        prima, ultima = hit[-1][0], hit[0][0]
        frase = (f'{nome} appears in {n} instalments' if t['tipo'] == 'persona' else f'“{nome}” recurs in {n} instalments')
        frase += (f', from the first on <a href="{prima["url"]}">{data_en(prima["data"])}</a> '
                  f'to the most recent on <a href="{ultima["url"]}">{data_en(ultima["data"])}</a>.')
        insieme = {}
        for p, _ in hit:
            for altro in p.get('temi', []):
                if altro['slug'] != t['slug'] and altro.get('slug_en'):
                    insieme[altro['slug']] = insieme.get(altro['slug'], 0) + 1
        vicini = [x for x in sorted(TEMI_EN, key=lambda x: -insieme.get(x['slug'], 0)) if insieme.get(x['slug'], 0) >= 2][:4]
        if vicini:
            nomi = [f'<a href="{url_tema_en(x)}">{html.escape(x["nome_en"])}</a>' for x in vicini]
            elenco = nomi[0] if len(nomi) == 1 else ', '.join(nomi[:-1]) + ' and ' + nomi[-1]
            frase += f' The subjects that most often recur in the same instalments: {elenco}.'
        path = url_tema_en(t)
        path_it = f'/filo/temi/{t["slug"]}/'
        bric, bld = _briciole([('Home', '/en/'), (SERIE_EN, '/en/filo/'), ('Topics', '/en/filo/topics/'), (t['nome_en'], None)], 'Breadcrumb')
        wd = f' <a href="https://www.wikidata.org/wiki/{t["qid"]}" rel="noopener">Wikidata entry</a>.' if t.get('qid') else ''
        quale = f'in which {nome} appears' if t['tipo'] == 'persona' else f'gathered under “{nome}”'
        body = f'''<div class="wrap">
  <main id="contenuto" class="pagina larga">
    {bric}
    <span class="label gold">{ETICHETTA_EN[t["tipo"]]} · {n} instalments</span>
    <h1>{nome}</h1>
    {SEGNO}
    <p class="intro">The instalments of “{SERIE_EN}”, Riccardo Benotti’s daily column on Pope Leo XIV, {quale}, most recent first. For each one, the passage where it appears.{wd}</p>
    <p class="intro">{frase}</p>
    <ol class="lista-mese filo-linea">{voci}
    </ol>
    <nav class="temi-altri" aria-label="Other topics"><span class="label">Other topics</span><ul>{_chip_en(TEMI_EN, conta, t["slug"])}</ul></nav>
    <p class="ultima-p"><a href="/en/filo/topics/">All topics</a> · <a href="/en/filo/">All instalments</a> · <a href="{path_it}" hreflang="it" lang="it">In Italian</a></p>
  </main>
</div>
'''
        cr = CRONOLOGIE.get(t['slug']) if CRONOLOGIE.get(t['slug'], {}).get('title_en') else None
        if cr:  # tema con cronologia (la salute del Papa): titolo, foto e cronologia prima dell'elenco
            body = re.sub(r'<p class="intro">The instalments of .*?</p>\n    <p class="intro">.*?</p>', lambda m: f'<p class="intro">{typo(cr["intro_en"])}</p>', body, count=1, flags=re.S)
            body = body.replace(f'<h1>{nome}</h1>', f'<h1>{html.escape(cr["h1_en"][0])} <em>{html.escape(cr["h1_en"][1])}</em></h1>', 1)
            blocco = cronologia_html(cr, {p['data']: p for p, _ in hit}, 'en')
            body = body.replace('\n    <ol class="lista-mese filo-linea">', blocco + '\n    <h2 class="viaggi-gruppo">All instalments on the subject</h2>\n    <ol class="lista-mese filo-linea">', 1)
        graph = [{"@type": "CollectionPage", "@id": SITE + path, "url": SITE + path, "name": f'{t["nome_en"]} and Pope Leo XIV: instalments of {SERIE_EN}',
                  "inLanguage": "en", "isPartOf": {"@id": SITE + "/en/filo/topics/"},
                  "about": {"@type": tipo_ld, "name": t['nome_en'], **({"sameAs": f'https://www.wikidata.org/wiki/{t["qid"]}'} if t.get('qid') else {})},
                  "author": {"@id": SITE + "/#riccardo-benotti"},
                  "hasPart": [{"@type": "NewsArticle", "headline": p['titolo_txt'][:110], "url": SITE + p['url'], "datePublished": p['pubblicato']}
                              for p, _ in hit[:60]]}, bld]
        cosa = f'featuring {t["nome_en"]}' if t['tipo'] == 'persona' else f'on “{t["nome_en"]}”'
        if cr:
            graph[0]['name'] = cr['title_en']
            _pagina_en(cr['title_en'], taglia(cr['desc_en'], 158), path, body, graph,
                       alt=[('it', path_it), ('en', path), ('x-default', path_it)], switch=path_it, img=cr['foto']['file'] + '-1200.webp')
            urls.append((path, hit[0][0]['data'], cr['foto']['file'] + '-1200.webp'))
            continue
        _pagina_en(f'{t["nome_en"]} and Pope Leo XIV: all instalments | Leo, the Thread of the Day',
                   taglia(f'The {n} instalments of “{SERIE_EN}” by Riccardo Benotti {cosa}, most recent first: '
                          + '; '.join(p['titolo_txt'] for p, _ in hit[:3]), 158), path, body, graph,
                   alt=[('it', path_it), ('en', path), ('x-default', path_it)], switch=path_it)
        urls.append((path, hit[0][0]['data']))

    # --- indice dei temi
    gruppi = ''
    for tipo, nome_g, _ in TIPI_EN:
        li = _chip_en([t for t in TEMI_EN if t['tipo'] == tipo], conta)
        if li:
            gruppi += f'\n    <section class="temi-gruppo"><h2>{nome_g}</h2><ul>{li}</ul></section>'
    bric, bld = _briciole([('Home', '/en/'), (SERIE_EN, '/en/filo/'), ('Topics', None)], 'Breadcrumb')
    body = f'''<div class="wrap">
  <main id="contenuto" class="pagina larga">
    {bric}
    <span class="label gold">{SERIE_EN} · {len(TEMI_EN)} topics</span>
    <h1>Topics, <em>people and places</em></h1>
    {SEGNO}
    <p class="intro">The instalments of “{SERIE_EN}” gathered by subject: the Popes and saints Leo XIV quotes, countries and journeys, liturgical seasons, the great themes of the pontificate. Next to each entry, the number of instalments.</p>{gruppi}
    <p class="ultima-p"><a href="/en/filo/journeys/">The Pope’s journeys</a> · <a href="/en/filo/">All instalments, month by month</a> · <a href="/filo/temi/" hreflang="it" lang="it">In Italian</a></p>
  </main>
</div>
'''
    graph = [{"@type": "CollectionPage", "@id": SITE + "/en/filo/topics/", "url": SITE + "/en/filo/topics/", "name": f"{SERIE_EN}: topics, people and places",
              "inLanguage": "en", "isPartOf": {"@id": SITE + "/en/filo/"}, "author": {"@id": SITE + "/#riccardo-benotti"},
              "hasPart": [{"@type": "CollectionPage", "name": t['nome_en'], "url": SITE + url_tema_en(t)} for t in TEMI_EN]}, bld]
    _pagina_en('Topics, people and places of the pontificate of Leo XIV | Leo, the Thread of the Day',
               f'The instalments of “{SERIE_EN}” gathered by topic: popes, saints, countries and journeys, the liturgical year, peace, artificial intelligence.', '/en/filo/topics/', body, graph,
               alt=[('it', '/filo/temi/'), ('en', '/en/filo/topics/'), ('x-default', '/filo/temi/')], switch='/filo/temi/')
    urls.append(('/en/filo/topics/', punt[0]['data']))
    return urls


def viaggi_en(punt):
    cfg = json.loads((ROOT / 'data' / 'viaggi.json').read_text())
    if not cfg.get('pubblica') or not punt:
        return []
    percorso = '/en/filo/journeys/'
    per_data = {p['data']: p for p in punt}
    sezioni, elenco_ld, n_tot = '', [], 0
    for tipo, _, _ in [(g[0], g[1], None) for g in GRUPPI_VIAGGI]:
        blocchi = ''
        for v in [v for v in cfg['viaggi'] if v['tipo'] == tipo]:
            lista = [per_data[d] for d in v['puntate'] if d in per_data]
            if not lista:
                continue
            n_tot += 1
            titolo = v.get('titolo_en', v['titolo'])
            voci = ''.join(f'''
        <li><time class="mono" datetime="{p["data"]}">{data_en(p["data"])}{bandiera(p, "en")}</time> <a href="{p["url"]}">{p["titolo_html"]}</a></li>''' for p in lista)
            pag = f'/en/filo/journeys/{v["pagina_en"]}/' if v.get('pagina_en') else ''
            tit = f'<a href="{pag}">{html.escape(titolo)}</a>' if pag else html.escape(titolo)
            vai = f'\n      <p class="v-pagina"><a href="{pag}">{"Dates, earlier visits and programme" if tipo == "annunciato" else "The programme day by day, with the Pope’s texts"}</a></p>' if pag else ''
            blocchi += f'''
    <section class="viaggio" id="{v["slug"]}">
      <h3>{tit}</h3>
      <span class="label">{html.escape(v.get("periodo_en", v["periodo"]))} · {len(lista)} {"instalment" if len(lista) == 1 else "instalments"}</span>{vai}
      <ol class="viaggio-puntate">{voci}
      </ol>
    </section>'''
            elenco_ld.append({"@type": "ListItem", "position": len(elenco_ld) + 1, "name": titolo, "url": SITE + percorso + '#' + v['slug']})
        if blocchi:
            sezioni += f'\n    <h2 class="viaggi-gruppo">{GRUPPI_VIAGGI_EN[tipo]}</h2>{blocchi}'
    prossimo_html = ''.join(f'''
    <p class="prossimo" style="margin:1.4rem 0 .4rem;padding:.8rem 1rem;border-left:3px solid var(--oro);background:color-mix(in srgb,var(--oro) 7%,transparent)"><b>Next journey:</b> <a href="{('/en/filo/journeys/' + v['pagina_en'] + '/') if v.get('pagina_en') else '#' + v['slug']}">{html.escape(v["tappe_en"])}</a>.</p>'''
                            for v in cfg['viaggi'] if v['tipo'] == 'annunciato' and v.get('tappe_en'))
    bric, bld = _briciole([('Home', '/en/'), (SERIE_EN, '/en/filo/'), ('Journeys', None)], 'Breadcrumb')
    body = f'''<div class="wrap">
  <main id="contenuto" class="pagina larga">
    {bric}
    <span class="label gold">{SERIE_EN} · {n_tot} journeys and visits</span>
    <h1>The journeys of <em>Pope Leo XIV</em></h1>
    {SEGNO}
    <p class="intro">{html.escape(cfg.get("intro_en", ""))}</p>{prossimo_html}{sezioni}
    <p class="ultima-p"><a href="/en/filo/pope-leo-xiv-in-numbers/">Pope Leo XIV in numbers</a> · <a href="/en/filo/topics/">Topics, people and places</a> · <a href="/en/filo/">All instalments</a> · <a href="/filo/viaggi/" hreflang="it" lang="it">In Italian</a></p>
  </main>
</div>
'''
    graph = [{"@type": "CollectionPage", "@id": SITE + percorso, "url": SITE + percorso, "name": "The journeys of Pope Leo XIV",
              "inLanguage": "en", "isPartOf": {"@id": SITE + "/en/filo/"}, "about": LEONE_LD_EN, "author": {"@id": SITE + "/#riccardo-benotti"},
              "mainEntity": {"@type": "ItemList", "itemListElement": elenco_ld}}, bld]
    prossimo = next((v for v in cfg['viaggi'] if v['tipo'] == 'annunciato' and v.get('tappe_en')), None)
    fatti = [v.get('titolo_en', v['titolo']) for v in cfg['viaggi'] if v['tipo'] == 'estero']
    desc = (('Pope Leo XIV’s next journey: ' + prossimo['tappe_en'] + '. ') if prossimo else '') + \
        'All his apostolic journeys (' + ', '.join(fatti[:3]) + ') and visits in Italy, stage by stage.'
    _pagina_en('Pope Leo XIV’s journeys: next trip, programme and stages', taglia(desc, 158), percorso, body, graph,
               alt=[('it', '/filo/viaggi/'), ('en', percorso), ('x-default', '/filo/viaggi/')], switch='/filo/viaggi/')
    return [(percorso, punt[0]['data'])]
