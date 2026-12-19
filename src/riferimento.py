import datetime
# Pagine di riferimento (dicembre 2026), pensate per le ricerche che arrivano da Google:
#   /filo/viaggi/<pagina>/        un viaggio apostolico: programma ufficiale giorno per giorno, testi, puntate (dati: viaggi.json, programmi_viaggi.json)
#   /filo/oggi/                   «Papa Leone XIV oggi»: l'ultima puntata, l'agenda annunciata, ultimo Angelus e ultima udienza (si aggiorna da sola)
#   /filo/collegio-cardinalizio/  numeri del Collegio dalle statistiche della Sala Stampa (collegio.json), elettori ricalcolati alla data della build
# Eseguito da build.py dopo cardinali.py. Le foto stanno in public/img/rif/ (640 e 1200 px) o sono quelle delle puntate (img/filo/).
RIF_CREATE = '2026-12-19'  # data di nascita delle pagine: lastmod minimo nella sitemap
GIORNI_SETT = ['lunedì', 'martedì', 'mercoledì', 'giovedì', 'venerdì', 'sabato', 'domenica']


def _esc(s):
    return html.escape(typo(s), quote=False)


def _periodo(a, b):
    """«6-17 novembre 2026», «28 marzo 2026», «30 settembre-2 ottobre 2026»."""
    da, db = datetime.date.fromisoformat(a), datetime.date.fromisoformat(b)
    if da == db:
        return data_it(a)
    if (da.year, da.month) == (db.year, db.month):
        return f'{da.day}-{data_it(b)}'
    if da.year == db.year:
        return f'{da.day} {MESI[da.month - 1]}-{data_it(b)}'
    return f'{data_it(a)}-{data_it(b)}'


def _elenco(xs):
    xs = list(xs)
    return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + ' e ' + xs[-1]


def _figura_rif(f, lazy=False, sizes='(max-width: 760px) 100vw, 60rem'):
    """Foto grande con didascalia e credito. f['file'] è il percorso senza estensione sotto /img/ (es. 'rif/viaggio-spagna', 'filo/2026-11-13')."""
    from PIL import Image
    base = f['file']
    w, h = Image.open(PUB / 'img' / (base + '.webp')).size
    grande = PUB / 'img' / (base + '-1200.webp')
    srcset = f' srcset="/img/{base}.webp {w}w, /img/{base}-1200.webp {Image.open(grande).size[0]}w" sizes="{sizes}"' if grande.exists() else ''
    carica = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    cap = f'<figcaption>{_esc(f["didascalia"])} <span class="credito">Foto {html.escape(f["credito"])}</span></figcaption>' if f.get('didascalia') else ''
    return f'<figure class="foto-grande foto-rif"><img src="/img/{base}.webp"{srcset} width="{w}" height="{h}" alt="{html.escape(f["alt"])}"{carica}>{cap}</figure>'


def _og(f):
    base = f['file']
    return base + ('-1200.webp' if (PUB / 'img' / (base + '-1200.webp')).exists() else '.webp')


def _nel_filo(p, etichetta='Il filo del giorno'):
    """Rimando a una puntata: miniatura, titolo, sintesi."""
    sint = p.get('sintesi') or re.sub(r'<[^>]+>', '', p['paras'][0])
    th = (f'<a class="th" href="{p["url"]}" tabindex="-1" aria-hidden="true"><img src="/img/filo/{p["foto"]}" alt="" loading="lazy" decoding="async" width="160" height="107"{fuoco(p)}></a>'
          if p.get('foto') else '')
    return (f'\n      <aside class="nel-filo">{th}<div><span class="label">{etichetta} · <time datetime="{p["data"]}">{data_it(p["data"])}</time></span>'
            f'<a class="nf-tit" href="{p["url"]}">{p["titolo_html"]}</a><p>{html.escape(taglia(typo(sint), 240), quote=False)}</p></div></aside>')


def _voce_programma(v):
    righe = []
    if v['prima']:
        righe.append(_esc(v['prima']))
    if v['titolo']:
        t = _esc(v['titolo'])
        t = f'<a href="{html.escape(v["url"])}">{t}</a>' if v['url'] else t
        righe.append(f'<strong>{t}</strong>' + (f' {_esc(v["dopo"])}' if v['dopo'] else ''))
    elif v['dopo']:
        righe.append(_esc(v['dopo']))
    for t, u in v['altri']:
        righe.append(f'<a class="altro" href="{html.escape(u)}">{_esc(t)}</a>')
    ora = f'<time class="ora">{v["ora"]}</time>' if v['ora'] else '<span class="ora" aria-hidden="true"></span>'
    return f'\n          <li>{ora}<p>{"<br>".join(righe)}</p></li>'


def _tappe(giorni):
    visti = []
    for g in giorni:
        for c in g['percorso'].split(' – '):
            if c and c not in ('Roma', 'Città del Vaticano') and c not in visti:
                visti.append(c)
    return visti


def _testi(giorni):
    return sum(1 for g in giorni for v in g['voci'] for u in [v['url']] + [a[1] for a in v['altri']] if u and 'vatican.va' in u)


def _prep(paesi):
    return ('nel ' if paesi[0].startswith('Principato') else 'in ') + _elenco(paesi)


def viaggi_pagine(puntate):
    cfg = json.loads((ROOT / 'data' / 'viaggi.json').read_text())
    prog = json.loads((ROOT / 'data' / 'programmi_viaggi.json').read_text())
    per_data = {p['data']: p for p in puntate}
    oggi = datetime.date.today().isoformat()
    con_pagina = sorted([v for v in cfg['viaggi'] if v.get('pagina')], key=lambda v: v['inizio'])
    urls = []
    for i, v in enumerate(con_pagina):
        path = f'/filo/viaggi/{v["pagina"]}/'
        paesi = v['paesi']
        dove = _prep(paesi)
        periodo = _periodo(v['inizio'], v['fine'])
        giorni = prog.get(v.get('programma'), [])
        futuro = v['inizio'] > oggi
        n_giorni = (datetime.date.fromisoformat(v['fine']) - datetime.date.fromisoformat(v['inizio'])).days + 1
        intro = ''.join(f'\n    <p class="intro">{_esc(t)}</p>' for t in v['intro'])

        # in breve
        tappe = _tappe(giorni)
        fatti = [('Quando', periodo), ('Durata', f'{n_giorni} giorni' if n_giorni > 1 else 'un giorno'),
                 ('Paesi' if len(paesi) > 1 else 'Paese', _elenco(paesi))]
        if giorni:
            fatti += [('Testi del Papa', f'{_testi(giorni)} su vatican.va')]
        else:
            fatti += [('Programma', 'non ancora pubblicato')]
        breve = ''.join(f'<div><dt class="label">{a}</dt><dd>{html.escape(b)}</dd></div>' for a, b in fatti)
        breve = f'\n    <dl class="facts in-breve">{breve}</dl>'
        if len(tappe) > 1:
            breve += f'\n    <p class="tappe"><span class="label">Le {len(tappe)} tappe</span> {html.escape(_elenco(tappe))}.</p>'

        # programma giorno per giorno, con la puntata del giorno
        usate = set()
        sezioni = ''
        if giorni:
            sezioni += ('\n    <h2 class="viaggi-gruppo">Il programma, giorno per giorno</h2>'
                        '\n    <p class="nota-prog">Orari locali, come nel programma ufficiale della Sala Stampa della Santa Sede. '
                        'I titoli sottolineati portano al testo pronunciato dal Papa su vatican.va.</p>')
        for g in giorni:
            d = datetime.date.fromisoformat(g['data'])
            voci = ''.join(_voce_programma(x) for x in g['voci'])
            filo = ''
            if g['data'] in per_data:
                filo = _nel_filo(per_data[g['data']])
                usate.add(g['data'])
            sezioni += f'''
    <section class="giorno" id="giorno-{g["data"]}">
      <h3><span class="g-data">{GIORNI_SETT[d.weekday()].capitalize()} {d.day} {MESI[d.month - 1]}</span> <span class="g-percorso">{html.escape(g["percorso"])}</span></h3>
      <ol class="programma">{voci}
      </ol>{filo}
    </section>'''

        # puntate non legate a un giorno del programma: annuncio, preparazione, bilancio
        altre = [(d, '') for d in v.get('puntate', []) if d not in usate] + [(d, n) for d, n in v.get('correlate', []) if d not in usate]
        visti, altre2 = set(), []
        for d, n in sorted(altre):
            if d in per_data and d not in visti:
                visti.add(d)
                altre2.append((d, n))
        if altre2:
            prima = [x for x in altre2 if x[0] < v['inizio']]
            dopo = [x for x in altre2 if x[0] > v['fine']]
            for titolo_s, lista in (('Verso il viaggio', prima), ('Dopo il viaggio', dopo)):
                if not lista:
                    continue
                li = ''.join(f'''
        <li><time class="mono" datetime="{d}">{data_it(d)}</time> <span><a href="{per_data[d]["url"]}">{per_data[d]["titolo_html"]}</a>{(" <span class=\'nota\'>" + _esc(n) + "</span>") if n else ""}</span></li>''' for d, n in lista)
                sezioni += f'\n    <h2 class="viaggi-gruppo">{titolo_s}</h2>\n    <p class="nota-prog">Nelle puntate di «{SERIE}».</p>\n    <ol class="viaggio-puntate">{li}\n    </ol>'

        for s in v.get('sezioni', []):
            sezioni += f'\n    <h2 class="viaggi-gruppo">{html.escape(s["titolo"])}</h2>' + ''.join(f'\n    <p>{typo_html(t)}</p>' for t in s['paragrafi'])

        fonti = ''.join(f'<li><a href="{html.escape(u)}">{_esc(t)}</a></li>' for t, u in v.get('fonti', []))
        fonti = f'\n    <div class="fonti"><span class="label">Fonti</span><ul>{fonti}</ul></div>' if fonti else ''

        prec = con_pagina[i - 1] if i > 0 else None
        succ = con_pagina[i + 1] if i + 1 < len(con_pagina) else None
        vic = ''
        if prec or succ:
            vic = ('\n    <nav class="vicine" aria-label="Altri viaggi">'
                   + (f'<a href="/filo/viaggi/{prec["pagina"]}/"><span class="label">Viaggio precedente</span>{html.escape(_elenco(prec["paesi"]))}</a>' if prec else '<span></span>')
                   + (f'<a href="/filo/viaggi/{succ["pagina"]}/" style="text-align:right"><span class="label">{"Prossimo viaggio" if succ["inizio"] > oggi else "Viaggio successivo"}</span>{html.escape(_elenco(succ["paesi"]))}</a>' if succ else '')
                   + '</nav>')

        nome_br = _elenco(paesi)
        bric, bld = _briciole([('Home', '/'), (SERIE, '/filo/'), ('Viaggi', '/filo/viaggi/'), (nome_br, None)])
        tipo = 'Viaggio annunciato' if futuro else 'Viaggio apostolico'
        body = f'''<div class="wrap">
  <main id="contenuto" class="pagina larga pagina-rif">
    {bric}
    <span class="label gold">{tipo} · {periodo}</span>
    <h1>Il viaggio di papa Leone XIV {html.escape(dove.split(' ', 1)[0])} <em>{html.escape(dove.split(' ', 1)[1])}</em></h1>
    {SEGNO}{intro}
    {_figura_rif(v["foto"])}{breve}{sezioni}{fonti}{vic}
    <p class="ultima-p"><a href="/filo/viaggi/">Tutti i viaggi di Leone XIV</a> · <a href="/filo/oggi/">Papa Leone XIV oggi</a> · <a href="/filo/">Tutte le puntate</a></p>
  </main>
</div>
'''
        nome_ev = f'Viaggio apostolico di papa Leone XIV {dove}'
        if futuro:
            title = f'Viaggio di papa Leone XIV {dove} ({periodo}): date e programma'
            desc = f'Leone XIV {dove} dal {_periodo(v["inizio"], v["fine"]).replace("-", " al ", 1)}: l’annuncio della Sala Stampa, che cosa si sa del programma, i precedenti viaggi dei Papi e le puntate di «{SERIE}».'
        else:
            title = f'Viaggio di papa Leone XIV {dove}: programma, tappe e testi'
            desc = (f'Il viaggio apostolico di Leone XIV {dove} ({periodo}) giorno per giorno: programma ufficiale, '
                    + (f'tappe ({", ".join(tappe[:4])}…), ' if len(tappe) > 4 else '') + f'testi del Papa e puntate di «{SERIE}».')
        img = _og(v['foto'])
        ev = {"@type": "Event", "@id": SITE + path + '#viaggio', "name": nome_ev, "startDate": v['inizio'], "endDate": v['fine'],
              "eventStatus": "https://schema.org/EventScheduled", "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
              "location": [{"@type": "Country", "name": p} for p in paesi], "description": taglia(' '.join(v['intro']), 300),
              "image": f'{SITE}/img/{img}', "performer": LEONE_LD,
              "organizer": {"@type": "Organization", "name": "Santa Sede", "url": "https://www.vatican.va/"}}
        if v.get('fonti'):
            ev["url"] = v['fonti'][0][1] if 'vatican.va' in v['fonti'][0][1] and 'travels' in v['fonti'][0][1] else SITE + path
        graph = [{"@type": "WebPage", "@id": SITE + path, "url": SITE + path, "name": title, "inLanguage": "it",
                  "isPartOf": {"@id": SITE + "/filo/"}, "about": {"@id": SITE + path + '#viaggio'}, "mainEntity": {"@id": SITE + path + '#viaggio'},
                  "author": {"@id": SITE + "/#riccardo-benotti"}, "primaryImageOfPage": f'{SITE}/img/{img}',
                  "dateModified": max([RIF_CREATE] + [d for d in v.get('puntate', []) + [c[0] for c in v.get('correlate', [])] if d in per_data])}, ev, bld]
        _pagina(title, taglia(desc, 158), path, body, graph, img=img, alt=[('it', path), ('x-default', path)])
        urls.append((path, graph[0]['dateModified'], img))
    return urls


def typo_html(s):
    """typo() sui soli testi, lasciando intatti i tag (per i paragrafi con link scritti a mano)."""
    return ''.join(x if x.startswith('<') else typo(x) for x in re.split(r'(<[^>]+>)', s))


# ---------------------------------------------------------------- Papa Leone XIV oggi
def _fonte_di(p, rx_t, rx_u):
    """Se la puntata cita un testo di quel tipo (Angelus, udienza generale), restituisce il link migliore (vatican.va prima)."""
    hit = [(t, u) for t, u in p.get('fonti', []) if re.search(rx_t, t, re.I) or re.search(rx_u, u)]
    hit.sort(key=lambda x: 'www.vatican.va' not in x[1])
    return hit[0] if hit else None


def pagina_oggi(puntate):
    p0 = puntate[0]
    oggi = datetime.date.today().isoformat()
    path = '/filo/oggi/'
    # agenda: viaggi e concistori annunciati, solo quelli futuri
    agenda = []
    for v in json.loads((ROOT / 'data' / 'viaggi.json').read_text())['viaggi']:
        if v.get('inizio', '') > oggi:
            link = f'/filo/viaggi/{v["pagina"]}/' if v.get('pagina') else '/filo/viaggi/'
            agenda.append((v['inizio'], _periodo(v['inizio'], v['fine']), f'Viaggio apostolico {_prep(v["paesi"])}', link))
    for c in json.loads((ROOT / 'data' / 'cardinali.json').read_text())['concistori']:
        if c['inizio'] > oggi:
            agenda.append((c['inizio'], _periodo(c['inizio'], c['fine']), c['titolo'], f'/filo/concistori/#{c["slug"]}'))
    agenda.sort()
    ag = ''.join(f'\n        <li><time class="mono" datetime="{d}">{html.escape(per)}</time> <a href="{u}">{_esc(t)}</a></li>' for d, per, t, u in agenda)
    ag = (f'\n    <h2 class="viaggi-gruppo">In agenda</h2>\n    <p class="nota-prog">Gli appuntamenti già annunciati dalla Sala Stampa della Santa Sede.</p>'
          f'\n    <ol class="viaggio-puntate">{ag}\n    </ol>') if ag else ''

    def ultimo(rx_t, rx_u):
        for p in puntate:
            f = _fonte_di(p, rx_t, rx_u)
            if f:
                return p, f
        return None, None

    blocchi = ''
    for titolo_b, rx_t, rx_u, nome_t in (('L’ultimo Angelus', r'angelus|regina caeli', r'/angelus/', 'Il testo dell’Angelus'),
                                         ('L’ultima udienza generale', r'udienza generale', r'/audiences/', 'Il testo della catechesi')):
        p, f = ultimo(rx_t, rx_u)
        if not p:
            continue
        d = datetime.date.fromisoformat(p['data'])
        blocchi += (f'\n      <div class="ultimo"><h2 class="label">{titolo_b}</h2>'
                    f'<p class="u-data"><time datetime="{p["data"]}">{GIORNI_SETT[d.weekday()].capitalize()} {data_it(p["data"])}</time></p>'
                    f'<a class="nf-tit" href="{p["url"]}">{p["titolo_html"]}</a>'
                    f'<p><a href="{html.escape(f[1])}">{nome_t}</a> · <a href="{p["url"]}">La puntata</a></p></div>')
    blocchi = f'\n    <div class="ultimi">{blocchi}\n    </div>' if blocchi else ''

    recenti = ''.join(f'''
        <li><time class="mono" datetime="{p["data"]}">{data_it(p["data"])}</time> <a href="{p["url"]}">{p["titolo_html"]}</a></li>''' for p in puntate[1:8])
    d0 = datetime.date.fromisoformat(p0['data'])
    quando = f'{GIORNI_SETT[d0.weekday()]} {data_it(p0["data"])}'
    bric, bld = _briciole([('Home', '/'), (SERIE, '/filo/'), ('Papa Leone XIV oggi', None)])
    body = f'''<div class="wrap">
  <main id="contenuto" class="pagina larga pagina-rif pagina-oggi">
    {bric}
    <span class="label gold">{SERIE} · aggiornato a {quando}</span>
    <h1>Papa Leone XIV <em>oggi</em></h1>
    {SEGNO}
    <p class="intro">Che cosa ha detto e fatto papa Leone XIV nell’ultima giornata, nella sintesi di «{SERIE}» costruita sui documenti ufficiali della Santa Sede. La pagina si aggiorna con ogni nuova puntata.</p>
    <section class="oggi-apertura" aria-label="L’ultima puntata">{apertura_html(p0, data_it, 'Leggi la puntata', nome_paese, figura(p0, lazy=False, grande=True))}
    </section>{blocchi}{ag}
    <h2 class="viaggi-gruppo">I giorni precedenti</h2>
    <ol class="viaggio-puntate">{recenti}
    </ol>
    <p class="ultima-p"><span class="label">Approfondimenti</span> <a href="/filo/viaggi/">I viaggi del Papa</a> · <a href="/filo/collegio-cardinalizio/">Il Collegio cardinalizio oggi</a> · <a href="/filo/concistori/">I concistori</a> · <a href="/filo/temi/salute-del-papa/">La salute del Papa</a> · <a href="/filo/temi/">Temi</a> · <a href="/filo/">Tutte le puntate</a></p>
  </main>
</div>
'''
    title = 'Papa Leone XIV oggi: che cosa ha detto e fatto'
    desc = taglia(f'Aggiornato a {quando}. {p0["titolo_txt"]}. La sintesi quotidiana di «{SERIE}», con le fonti ufficiali.', 158)
    graph = [{"@type": "WebPage", "@id": SITE + path, "url": SITE + path, "name": title, "inLanguage": "it", "dateModified": p0['pubblicato'],
              "isPartOf": {"@id": SITE + "/filo/"}, "about": LEONE_LD, "author": {"@id": SITE + "/#riccardo-benotti"},
              "mainEntity": {"@type": "NewsArticle", "headline": p0['titolo_txt'][:110], "url": SITE + p0['url'], "datePublished": p0['pubblicato'],
                             "author": {"@id": SITE + "/#riccardo-benotti"}}}, bld]
    img = None
    if p0.get('foto'):
        g = p0['foto'].rsplit('.', 1)[0] + '-1200.webp'
        img = 'filo/' + (g if (PUB / 'img' / 'filo' / g).exists() else p0['foto'])
    _pagina(title, desc, path, body, graph, img=img, alt=[('it', path), ('x-default', path)])
    return [(path, p0['data'], img)]


# ---------------------------------------------------------------- Collegio cardinalizio
PARTICELLE = {'DO CARMO DA SILVA': 'do Carmo da Silva'}


def _cognome(c):
    if c in PARTICELLE:
        return PARTICELLE[c]
    out = []
    for tok in c.split():
        m = re.match(r'^(Mc|Mac|Di)([A-ZÀ-Ý]+)$', tok)
        if m:
            out.append(m.group(1) + m.group(2).capitalize())
        elif tok.isupper() and len(tok) > 1:
            parti = tok.split('-')
            parti = [parti[0].capitalize()] + [x.lower() for x in parti[1:]]  # Heung-sik, Ze-kiun, Sau-yan
            out.append('-'.join(re.sub(r"([’'])(\w)", lambda m: m.group(1) + m.group(2).upper(), x) for x in parti))
        else:
            out.append(tok)
    return ' '.join(out)


def _nome_card(x):
    nome, _, sigla = x['nome'].partition(', ')
    nome = ' '.join(t.capitalize() if t.isupper() and len(t) > 2 else t for t in nome.split())  # «Arlindo GOMES» → «Arlindo Gomes»
    return (nome + ' ' + _cognome(x['cognome'])).strip() + (', ' + sigla if sigla else '')


def _ottanta(x):
    y, m, d = map(int, x['nascita'].split('-'))
    try:
        return datetime.date(y + 80, m, d)
    except ValueError:  # nati il 29 febbraio
        return datetime.date(y + 80, 3, 1)


def _eta(x, giorno):
    y, m, d = map(int, x['nascita'].split('-'))
    return giorno.year - y - ((giorno.month, giorno.day) < (m, d))


def collegio(puntate):
    cfg = json.loads((ROOT / 'data' / 'collegio.json').read_text())
    car = json.loads((ROOT / 'data' / 'cardinali.json').read_text())
    oggi = datetime.date.today()
    agg = cfg['aggiornato']
    # i cardinali morti dopo l'aggiornamento della Sala Stampa (data/cardinali.json, morti_2026) escono dal conto
    morti = {m['nome'].lower(): m['data'] for m in car['morti_2026'] if m['data'] > agg}
    vivi = [x for x in cfg['cardinali'] if _nome_card(x).split(',')[0].lower() not in morti]
    usciti = len(cfg['cardinali']) - len(vivi)
    # elettore: così indicato dalla Sala Stampa e senza aver compiuto 80 anni alla data della build
    el = [x for x in vivi if x['elettore'] and _ottanta(x) > oggi]
    ne = [x for x in vivi if not (x['elettore'] and _ottanta(x) > oggi)]
    giovani_ne = [x for x in ne if _ottanta(x) > oggi]
    cont = cfg['continenti']
    ORD = ['Europa', 'America del Nord', 'America Centrale', 'America del Sud', 'Africa', 'Asia', 'Oceania']

    def riga(nome, e, n):
        return f'<tr><th scope="row">{_esc(nome)}</th><td>{e}</td><td>{n}</td><td>{e + n}</td></tr>'

    t_cont = ''.join(riga(c, sum(1 for x in el if cont[x['paese']] == c), sum(1 for x in ne if cont[x['paese']] == c)) for c in ORD)
    papi = ['Giovanni Paolo II', 'Benedetto XVI', 'Francesco', 'Leone XIV']
    t_papi = ''.join(riga(pp, sum(1 for x in el if x['creato_da'] == pp), sum(1 for x in ne if x['creato_da'] == pp))
                     for pp in papi if any(x['creato_da'] == pp for x in vivi))
    from collections import Counter
    cp = Counter(x['paese'] for x in el)
    cn = Counter(x['paese'] for x in vivi)
    paesi_el = sorted(cp, key=lambda k: (-cp[k], k))
    t_paesi = ''.join(riga(k, cp[k], cn[k] - cp[k]) for k in paesi_el)
    solo_ne = sorted([k for k in cn if k not in cp], key=lambda k: (-cn[k], k))
    t_paesi += ''.join(riga(k, 0, cn[k]) for k in solo_ne)
    totale = lambda e, n: f'<tfoot><tr><th scope="row">Totale</th><td>{e}</td><td>{n}</td><td>{e + n}</td></tr></tfoot>'
    testa = '<thead><tr><th scope="col">{}</th><th scope="col">Elettori</th><th scope="col">Non elettori</th><th scope="col">Totale</th></tr></thead>'

    # i prossimi dodici mesi: compleanni degli 80 anni e concistori annunciati
    fine = oggi.replace(year=oggi.year + 1)
    eventi = [(_ottanta(x), 'ottanta', x) for x in el if _ottanta(x) <= fine]
    for c in car['concistori']:
        if c.get('annunciato') and c['inizio'] > oggi.isoformat() and c.get('nomi'):
            eventi.append((datetime.date.fromisoformat(c['inizio']), 'concistoro', c))
    eventi.sort(key=lambda e: (e[0], e[1] != 'ottanta'))
    n = len(el)
    righe_ev = ''
    supera = None
    for d, k, x in eventi:
        if k == 'ottanta':
            n -= 1
            cosa = f'Il cardinale <a href="{html.escape(x["bio"])}">{_esc(_nome_card(x))}</a> ({_esc(x["paese"])}) compie 80 anni ed esce dal gruppo degli elettori.'
        else:
            nn = len(x['nomi'])
            n += nn
            cosa = (f'<a href="/filo/concistori/#{x["slug"]}">Concistoro</a>: Leone XIV crea {x["numero"]} nuovi cardinali, tutti con meno di 80 anni '
                    f'({html.escape(", ".join(x["nomi"][:-1]))} e {html.escape(x["nomi"][-1])}).')
            if n > 120 and supera is None:
                supera = (d, n)
        righe_ev += f'\n        <li><time class="mono" datetime="{d.isoformat()}">{data_it(d.isoformat())}</time> <span>{cosa} <span class="nota">Elettori: {n}</span></span></li>'
    prossimi = ''
    if righe_ev:
        limite = (f' Con il concistoro del {data_it(supera[0].isoformat())} gli elettori salgono a {supera[1]}, oltre il limite di 120 fissato dalla costituzione apostolica '
                  '<a href="https://www.vatican.va/content/john-paul-ii/it/apost_constitutions/documents/hf_jp-ii_apc_22021996_universi-dominici-gregis.html">Universi Dominici Gregis</a> (n. 33).') if supera else ''
        prossimi = (f'\n    <h2 class="viaggi-gruppo">Che cosa cambia nei prossimi dodici mesi</h2>'
                    f'\n    <p>Il conto degli elettori si muove con i compleanni e con i concistori. Ecco le date già note, senza contare eventuali decessi o altre nomine.{limite}</p>'
                    f'\n    <ol class="viaggio-puntate cambi">{righe_ev}\n    </ol>')

    def tab_card(lista, eta_al):
        rr = ''
        for x in sorted(lista, key=lambda x: (_cognome(x['cognome']).lower(), x['nome'])):
            rr += (f'<tr><th scope="row"><a href="{html.escape(x["bio"])}">{_esc(_nome_card(x))}</a></th><td>{_esc(x["paese"])}</td>'
                   f'<td><time datetime="{x["nascita"]}">{data_it(x["nascita"])}</time> <span class="eta">({_eta(x, eta_al)} anni)</span></td>'
                   f'<td>{html.escape(x["creato_da"])}, {x["concistoro"][:4]}</td></tr>')
        return ('<div class="tab-scroll"><table class="tabella tab-card"><thead><tr><th scope="col">Cardinale</th><th scope="col">Paese</th>'
                f'<th scope="col">Nato il</th><th scope="col">Creato da</th></tr></thead><tbody>{rr}</tbody></table></div>')

    it_el, it_tot = sum(1 for x in el if x['paese'] == 'Italia'), sum(1 for x in vivi if x['paese'] == 'Italia')
    papa_max = max(papi, key=lambda pp: sum(1 for x in el if x['creato_da'] == pp))
    n_papa_max = sum(1 for x in el if x['creato_da'] == papa_max)
    leone_creati = sum(1 for x in vivi if x['creato_da'] == 'Leone XIV')
    oggi_s = data_it(oggi.isoformat())
    nota_morti = f' Rispetto a quei dati, {usciti} cardinali sono morti nel frattempo e non sono più contati.' if usciti else ''
    if giovani_ne:
        nota_morti += (' ' + _elenco([('il cardinale ' if len(giovani_ne) == 1 else '') + _nome_card(x) for x in giovani_ne])
                       + (' ha' if len(giovani_ne) == 1 else ' hanno') + ' meno di 80 anni ma nelle statistiche della Sala Stampa'
                       + (' figura' if len(giovani_ne) == 1 else ' figurano') + ' tra i non elettori.')
        nota_morti = nota_morti.replace(' il cardinale', ' Il cardinale', 1)
    intro = (f'Al {oggi_s} il Collegio cardinalizio conta {len(vivi)} cardinali. Gli elettori, cioè quelli che non hanno ancora compiuto 80 anni '
             f'e potrebbero entrare in un conclave, sono {len(el)}. I non elettori sono {len(ne)}.')
    intro2 = (f'Gli elettori creati da {papa_max} sono {n_papa_max}. '
              + ('Leone XIV non ha ancora creato cardinali: il suo primo concistoro per la creazione di nuovi cardinali è annunciato per il 22 febbraio 2027. ' if leone_creati == 0 else '')
              + f'L’Italia è il Paese con più cardinali, {it_tot}, di cui {it_el} elettori.')
    fig = _figura_rif({'file': 'rif/collegio-cardinalizio', 'alt': 'Leone XIV legge l’omelia all’altare, in primo piano gli zucchetti rossi dei cardinali',
                       'didascalia': 'Vaticano, 8 gennaio 2026: Leone XIV celebra la messa con i cardinali riuniti per il concistoro straordinario.',
                       'credito': 'Vatican Media/SIR'})
    path = '/filo/collegio-cardinalizio/'
    bric, bld = _briciole([('Home', '/'), (SERIE, '/filo/'), ('Collegio cardinalizio', None)])
    fonti = ''.join(f'<li><a href="{html.escape(u)}">{_esc(t)}</a></li>' for t, u in cfg['fonti'])
    body = f'''<div class="wrap">
  <main id="contenuto" class="pagina larga pagina-rif">
    {bric}
    <span class="label gold">{SERIE} · aggiornato al {oggi_s}</span>
    <h1>Il Collegio cardinalizio <em>oggi</em></h1>
    {SEGNO}
    <p class="intro">{_esc(intro)}</p>
    <p class="intro">{intro2}</p>
    <dl class="facts cifre"><div><dt class="label">Cardinali</dt><dd>{len(vivi)}</dd></div><div><dt class="label">Elettori</dt><dd>{len(el)}</dd></div><div><dt class="label">Non elettori</dt><dd>{len(ne)}</dd></div><div><dt class="label">Paesi</dt><dd>{len(cn)}</dd></div></dl>
    {fig}{prossimi}
    <h2 class="viaggi-gruppo">Per continente</h2>
    <div class="tab-scroll"><table class="tabella">{testa.format("Continente")}<tbody>{t_cont}</tbody>{totale(len(el), len(ne))}</table></div>
    <h2 class="viaggi-gruppo">Per Papa che li ha creati</h2>
    <div class="tab-scroll"><table class="tabella">{testa.format("Creati da")}<tbody>{t_papi}</tbody>{totale(len(el), len(ne))}</table></div>
    <h2 class="viaggi-gruppo">I {len(el)} cardinali elettori</h2>
    <p class="nota-prog">In ordine alfabetico. L’età è calcolata al {oggi_s}. Il nome porta alla biografia ufficiale della Sala Stampa della Santa Sede.</p>
    {tab_card(el, oggi)}
    <details class="altri-card"><summary>I {len(ne)} cardinali non elettori</summary>
    {tab_card(ne, oggi)}
    </details>
    <details class="altri-card"><summary>Elettori e non elettori Paese per Paese ({len(cn)} Paesi)</summary>
    <div class="tab-scroll"><table class="tabella">{testa.format("Paese")}<tbody>{t_paesi}</tbody>{totale(len(el), len(ne))}</table></div>
    </details>
    <h2 class="viaggi-gruppo">Chi elegge il Papa</h2>
    <p>Secondo la costituzione apostolica Universi Dominici Gregis di Giovanni Paolo II, il diritto di eleggere il Papa spetta ai cardinali che non hanno compiuto 80 anni prima del giorno in cui la Sede apostolica diventa vacante. La stessa norma fissa in 120 il numero massimo degli elettori.</p>
    <h2 class="viaggi-gruppo">I dati</h2>
    <p>I nomi, le date di nascita, i Paesi e i concistori di creazione sono quelli delle statistiche della Sala Stampa della Santa Sede, aggiornate al {data_it(agg)}.{nota_morti} Il passaggio da elettore a non elettore è calcolato a ogni aggiornamento del sito dalla data di nascita.</p>
    <div class="fonti"><span class="label">Fonti</span><ul>{fonti}</ul></div>
    <p class="ultima-p"><a href="/filo/concistori/">I concistori di Leone XIV</a> · <a href="/filo/cardinali-morti-2026/">Cardinali morti nel 2026</a> · <a href="/filo/temi/concistoro/">Le puntate sul concistoro</a> · <a href="/filo/oggi/">Papa Leone XIV oggi</a></p>
  </main>
</div>
'''
    title = f'Quanti sono i cardinali oggi: {len(el)} elettori e {len(ne)} non elettori'
    desc = taglia(f'Il Collegio cardinalizio al {oggi_s}: {len(vivi)} cardinali, {len(el)} elettori. Chi compie 80 anni, il concistoro del 22 febbraio 2027, l’elenco completo.', 158)
    graph = [{"@type": "WebPage", "@id": SITE + path, "url": SITE + path, "name": title, "inLanguage": "it", "dateModified": oggi.isoformat(),
              "isPartOf": {"@id": SITE + "/filo/"}, "author": {"@id": SITE + "/#riccardo-benotti"},
              "about": {"@type": "Organization", "name": "Collegio cardinalizio"},
              "mainEntity": {"@type": "Dataset", "name": "Cardinali elettori e non elettori", "description": intro,
                             "creator": {"@id": SITE + "/#riccardo-benotti"}, "isBasedOn": cfg['fonti'][0][1], "temporalCoverage": oggi.isoformat()}}, bld]
    _pagina(title, desc, path, body, graph, img='rif/collegio-cardinalizio-1200.webp', alt=[('it', path), ('x-default', path)])
    return [(path, oggi.isoformat(), 'rif/collegio-cardinalizio-1200.webp')]
