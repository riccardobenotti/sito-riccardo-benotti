import datetime
# Pagine /filo/cardinali-morti-2026/ e /filo/concistori/: dati verificati su Bollettino della Sala Stampa (data/cardinali.json).
# Eseguito da build.py dopo viaggi.py. Si aggiornano a mano: a ogni morte di un cardinale o a ogni concistoro
# aggiungere la voce in data/cardinali.json con le fonti del Bollettino e cambiare "aggiornato".
def _al(iso):
    """«al 3 maggio», ma «all’8 maggio» e «all’11 maggio»."""
    d = data_it(iso)
    return ('all’' if d.split()[0] in ('8', '11') else 'al ') + d


GIORNI = ['lunedì', 'martedì', 'mercoledì', 'giovedì', 'venerdì', 'sabato', 'domenica']


def _fonti_html(fonti):
    return ''.join(f'<li><a href="{html.escape(u)}">{html.escape(t)}</a></li>' for t, u in fonti)


def _puntate_html(date, per_data):
    lista = [per_data[d] for d in date if d in per_data]
    if not lista:
        return ''
    voci = ''.join(f'''
        <li><time class="mono" datetime="{p["data"]}">{data_it(p["data"])}</time> <a href="{p["url"]}">{p["titolo_html"]}</a></li>''' for p in lista)
    return f'''
      <ol class="viaggio-puntate">{voci}
      </ol>'''


def cardinali(puntate):
    from PIL import Image
    cfg = json.loads((ROOT / 'data' / 'cardinali.json').read_text())
    per_data = {p['data']: p for p in puntate}
    agg = cfg['aggiornato']
    urls = []

    # --- cardinali morti nel 2026
    morti = sorted(cfg['morti_2026'], key=lambda c: c['data'], reverse=True)
    n = len(morti)
    elettori = [c for c in morti if c.get('elettore')]
    stesso = [c['nome'] for c in morti if c['data'] == morti[0]['data']]
    ultimi = (f'L’ultimo è {stesso[0]}' if len(stesso) == 1 else f'Gli ultimi: {" e ".join(stesso)}') + f', il {data_it(morti[0]["data"])[:-5]}.'
    sezioni = ''
    for c in morti:
        g = GIORNI[datetime.date.fromisoformat(c['data']).weekday()]
        nota = f' {html.escape(c["nota"])}' if c.get('nota') else ''
        el = ' Aveva meno di 80 anni ed era quindi tra i cardinali elettori.' if c.get('elettore') else ''
        # ritratto (facoltativo): file in public/img/cardinali/, 400x500, con il credito
        foto = (f'''
      <figure class="card-foto"><img src="/img/cardinali/{c["foto"]}" width="400" height="500" loading="lazy" decoding="async" alt="Il cardinale {html.escape(c["nome"])}"><figcaption>Foto {html.escape(c["credito"])}</figcaption></figure>''' if c.get('foto') else '')
        scheda = f'<li><a href="{c["scheda"]}">Sala Stampa della Santa Sede, scheda biografica del cardinale</a></li>' if c.get('scheda') else ''
        sezioni += f'''
    <section class="viaggio cardinale" id="{c["nome"].lower().replace(" ", "-")}">{foto}
      <h3>Cardinale {html.escape(c["nome"])}</h3>
      <span class="label">{g} {data_it(c["data"])} · <span class="nb">{c["eta"]} anni</span></span>
      <p>Il cardinale {html.escape(c["nome"])}, {html.escape(c["ruolo"])}, è morto {g} {data_it(c["data"])} all’età di {c["eta"]} anni.{el}{nota}</p>{_puntate_html(c["puntate"], per_data)}
      <ul class="fonti-cardinale">{_fonti_html(c["fonti"])}{scheda}</ul>
    </section>'''
    elenco = ', '.join(f'{c["nome"]} ({data_it(c["data"])[:-5]})' for c in sorted(morti, key=lambda c: c['data']))
    bric, bld = _briciole([('Home', '/'), (SERIE, '/filo/'), ('Cardinali morti nel 2026', None)])
    body = f'''<div class="wrap">
  <main id="contenuto" class="pagina larga">
    {bric}
    <span class="label gold">{SERIE} · aggiornato {_al(agg)}</span>
    <h1>Cardinali morti <em>nel 2026</em></h1>
    {SEGNO}
    <p class="intro">Nel 2026 sono morti {n} cardinali: {html.escape(elenco)}. {"Uno solo, il cardinale " + html.escape(elettori[0]["nome"]) + ", era elettore." if len(elettori) == 1 else ""} Per ciascuno, la data e l’età, il ruolo, il telegramma di cordoglio di papa Leone XIV pubblicato dalla Sala Stampa della Santa Sede e le puntate di «{SERIE}» che ne hanno parlato.</p>{sezioni}
    <h2 class="viaggi-gruppo">Fonti</h2>
    <p>Date, ruoli ed esequie sono tratti dal Bollettino della Sala Stampa della Santa Sede, citato sotto ogni nome. L’età alla morte è quella indicata da <a href="{html.escape(cfg["fonti_eta"][0][1])}">GCatholic</a>. Per i cardinali Julián Herranz Casado e Felipe Arizmendi Esquivel è calcolata sulla data di nascita riportata nelle <a href="https://press.vatican.va/content/salastampa/it/documentation/cardinali---statistiche/elenco_per_eta.html">statistiche della Sala Stampa</a>.</p>
    <p class="ultima-p"><a href="/filo/collegio-cardinalizio/">Il Collegio cardinalizio oggi</a> · <a href="/filo/concistori/">I concistori di Leone XIV</a> · <a href="/filo/leone-xiv-in-numeri/">Leone XIV in numeri</a> · <a href="/filo/temi/">Temi, persone e luoghi</a> · <a href="/filo/">Tutte le puntate</a></p>
  </main>
</div>
'''
    lista_ld = [{"@type": "ListItem", "position": i + 1, "item": {"@type": "Person", "name": "Cardinale " + c['nome'], "deathDate": c['data'],
                 "description": c['ruolo']}} for i, c in enumerate(morti)]
    graph = [{"@type": "CollectionPage", "@id": SITE + '/filo/cardinali-morti-2026/', "url": SITE + '/filo/cardinali-morti-2026/',
              "name": "Cardinali morti nel 2026", "inLanguage": "it", "dateModified": agg, "isPartOf": {"@id": SITE + "/filo/"},
              "author": {"@id": SITE + "/#riccardo-benotti"}, "mainEntity": {"@type": "ItemList", "numberOfItems": n, "itemListElement": lista_ld}}, bld]
    _pagina(f'Cardinali morti nel 2026: elenco con date ed età ({n})',
            taglia(f'L’elenco {"degli" if n in (8, 11) else "dei"} {n} cardinali morti nel 2026, con data, età e ruolo. {ultimi}{" Fonte: Sala Stampa della Santa Sede." if len(stesso) == 1 else ""}', 158),
            '/filo/cardinali-morti-2026/', body, graph, switch='/en/')
    urls.append(('/filo/cardinali-morti-2026/', agg))

    # --- concistori di Leone XIV
    conc = sorted(cfg['concistori'], key=lambda c: c['inizio'], reverse=True)
    creati = [c for c in conc if c['tipo'] == 'creazione']
    annunciati = [c for c in conc if c.get('annunciato')]
    sezioni = ''
    for c in conc:
        quando = data_it(c['inizio']) if c['inizio'] == c['fine'] else f'{data_it(c["inizio"])} – {data_it(c["fine"])}'
        testo = ''.join(f'\n      <p>{html.escape(t)}</p>' for t in c['testo'])
        # foto (facoltativa): nome senza estensione di un'immagine in public/img/filo/ (e -1200 se c'è)
        foto = ''
        if c.get('foto'):
            w, h = Image.open(PUB / 'img' / 'filo' / f'{c["foto"]}.webp').size
            gr = f' srcset="/img/filo/{c["foto"]}.webp {w}w, /img/filo/{c["foto"]}-1200.webp 1200w" sizes="(max-width: 760px) 100vw, 20rem"' if (PUB / 'img' / 'filo' / f'{c["foto"]}-1200.webp').exists() else ''
            foto = (f'''
      <figure class="conc-foto"><img src="/img/filo/{c["foto"]}.webp"{gr} width="{w}" height="{h}" loading="lazy" decoding="async" alt="{html.escape(c["alt"])}"><figcaption>Foto {html.escape(c["credito"])}</figcaption></figure>''')
        sezioni += f'''
    <section class="viaggio concistoro" id="{c["slug"]}">{foto}
      <h3>{html.escape(c["titolo"])}</h3>
      <span class="label">{quando} · concistoro {html.escape(c["tipo"])}</span>{testo}{_puntate_html(c["puntate"], per_data)}
      <ul class="fonti-cardinale">{_fonti_html(c["fonti"])}</ul>
    </section>'''
    if annunciati and not creati:
        a = annunciati[0]
        stato = (f'Il {data_it(a["annuncio"])} papa Leone XIV ha annunciato il primo concistoro del pontificato per la creazione di nuovi cardinali: '
                 f'il {data_it(a["inizio"])} creerà {a["numero"]} nuovi membri del Collegio cardinalizio.')
    elif creati:
        stato = 'Leone XIV ha creato nuovi cardinali nei concistori indicati qui sotto.'
    else:
        stato = (f'{_al(agg)[0].upper()}{_al(agg)[1:]} papa Leone XIV non ha ancora tenuto un concistoro per la creazione di nuovi cardinali: '
                 'nei bollettini della Sala Stampa della Santa Sede, dall’inizio del pontificato, risultano un concistoro ordinario per le canonizzazioni e due concistori straordinari.')
    bric, bld = _briciole([('Home', '/'), (SERIE, '/filo/'), ('Concistori', None)])
    body = f'''<div class="wrap">
  <main id="contenuto" class="pagina larga">
    {bric}
    <span class="label gold">{SERIE} · aggiornato {_al(agg)}</span>
    <h1>I concistori di <em>papa Leone XIV</em></h1>
    {SEGNO}
    <p class="intro">{html.escape(stato)} Per ogni concistoro, date, temi, fonti ufficiali e puntate di «{SERIE}».</p>
    <p class="prossimo" style="margin:1.4rem 0 .4rem;padding:.8rem 1rem;border-left:3px solid var(--oro);background:color-mix(in srgb,var(--oro) 7%,transparent)"><b>Nuovi cardinali:</b> {"sì, vedi sotto" if creati else (f"{annunciati[0]['numero']} annunciati, saranno creati il {data_it(annunciati[0]['inizio'])}. I nomi sono qui sotto" if annunciati else "nessuno finora. Questa pagina sarà aggiornata quando la Sala Stampa annuncerà un concistoro per la creazione di cardinali")}.</p>{sezioni}
    <h2 class="viaggi-gruppo">Che cos’è un concistoro</h2>
    <p>Il concistoro è la riunione dei cardinali convocata dal Papa. Quello ordinario serve per atti solenni, come la creazione di nuovi cardinali o il voto sulle canonizzazioni. Quello straordinario riunisce tutti i cardinali per affrontare questioni di particolare importanza per la Chiesa.</p>
    <p class="ultima-p"><a href="/filo/collegio-cardinalizio/">Il Collegio cardinalizio oggi</a> · <a href="/filo/cardinali-morti-2026/">Cardinali morti nel 2026</a> · <a href="/filo/leone-xiv-in-numeri/">Leone XIV in numeri</a> · <a href="/filo/temi/concistoro/">Le puntate sul concistoro</a> · <a href="/filo/">Tutte le puntate</a></p>
  </main>
</div>
'''
    ev = [{"@type": "ListItem", "position": i + 1, "item": {"@type": "Event", "name": c['titolo'], "startDate": c['inizio'],
           "endDate": c['fine'], "eventStatus": "https://schema.org/EventScheduled", "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
           "location": {"@type": "Place", "name": "Città del Vaticano", "address": "00120 Città del Vaticano"},
           "organizer": {"@type": "Person", "name": "Leone XIV", "sameAs": "https://www.wikidata.org/wiki/Q6109517"}}} for i, c in enumerate(conc)]
    graph = [{"@type": "CollectionPage", "@id": SITE + '/filo/concistori/', "url": SITE + '/filo/concistori/', "name": "I concistori di papa Leone XIV",
              "inLanguage": "it", "dateModified": agg, "isPartOf": {"@id": SITE + "/filo/"}, "about": LEONE_LD, "author": {"@id": SITE + "/#riccardo-benotti"},
              "mainEntity": {"@type": "ItemList", "numberOfItems": len(conc), "itemListElement": ev}}, bld]
    if annunciati and not creati:
        a = annunciati[0]
        tit_c = f'Concistori di Leone XIV: i {a["numero"]} nuovi cardinali del {data_it(a["inizio"])}'
        desc_c = (f'Il {data_it(a["inizio"])} Leone XIV creerà {a["numero"]} nuovi cardinali: {", ".join(a["nomi"][:-1])} e {a["nomi"][-1]}. '
                  'Date e fonti di ogni concistoro.')
    else:
        tit_c, desc_c = 'Concistori di papa Leone XIV: date, temi e nuovi cardinali', None
    _pagina(tit_c,
            taglia(desc_c, 158) if desc_c else taglia('I concistori di papa Leone XIV con date, temi e fonti ufficiali: ' + ', '.join(c['titolo'].lower().replace('concistoro ', '') for c in conc)
                   + ('. Finora nessuna creazione di nuovi cardinali.' if not creati and not annunciati else '.'), 158),
            '/filo/concistori/', body, graph, switch='/en/')
    urls.append(('/filo/concistori/', agg))
    return urls
