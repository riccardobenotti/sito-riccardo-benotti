# Pagina «Leone XIV in numeri» (dicembre 2026), in tre lingue, dai dati di data/numeri.json:
#   /filo/leone-xiv-in-numeri/   /en/filo/pope-leo-xiv-in-numbers/   /es/filo/leon-xiv-en-cifras/
# I giorni di pontificato e i cardinali sono calcolati alla data «aggiornato» (collegio.json e cardinali.json),
# gli altri totali si aggiornano a mano ogni domenica dopo il controllo sul Bollettino e su vatican.va.
# Eseguito da build.py dopo riferimento.py. Foto: loggia di Pasqua 2026 (img/filo/) e Sala Stampa (img/rif/sala-stampa).
NUM_CREATA = '2026-12-26'
NUM_URL = {'it': '/filo/leone-xiv-in-numeri/', 'en': '/en/filo/pope-leo-xiv-in-numbers/', 'es': '/es/filo/leon-xiv-en-cifras/'}
NUM_FOTO = 'filo/mese-2026-04-pasqua'

NUM_T = {
    'it': dict(home='Home', serie=SERIE, serie_u='/filo/', aria='Percorso', nome='Leone XIV in numeri', h1='Leone XIV <em>in numeri</em>',
               agg='aggiornato al', intro='Ogni domenica tre numeri della settimana del Papa, scelti per quello che raccontano. Più sotto i conti del pontificato, con la data e il criterio.',
               tre='Tre numeri della settimana', dal='Dal {a} al {b}', prec='La settimana precedente, dal {a} al {b}', punt='La puntata',
               pont='Il pontificato fin qui', al='Al {d}',
               alt='Leone XIV saluta dalla loggia centrale la folla che riempie piazza San Pietro',
               did='Vaticano, 5 aprile 2026: Leone XIV dalla loggia di San Pietro prima della benedizione Urbi et Orbi di Pasqua.', foto='Foto',
               riepilogo='Eletto l’8 maggio 2025, papa Leone XIV ha compiuto finora {viaggi} viaggi apostolici in {paesi} Paesi. Ha tenuto {udienze} udienze generali e guidato {angelus} volte l’Angelus o il Regina Caeli. '
                         'Ha pubblicato un’enciclica e un’esortazione apostolica, ha proclamato {santi} santi e ha visitato {parrocchie} parrocchie di Roma. '
                         'Non ha ancora creato cardinali: i primi sette sono annunciati per il <a href="/filo/concistori/">concistoro del 22 febbraio 2027</a>.',
               g=['In cammino', 'La parola', 'Cardinali e santi'],
               v=dict(giorni='giorni di pontificato, dall’elezione dell’8 maggio 2025', viaggi='<a href="/filo/viaggi/">viaggi apostolici</a>', paesi='Paesi visitati in quei viaggi',
                      parrocchie='parrocchie di Roma in visita pastorale', udienze='udienze generali', angelus='Angelus e Regina Caeli',
                      encicliche='enciclica, <a href="/filo/temi/magnifica-humanitas/">Magnifica humanitas</a>',
                      esortazioni='esortazione apostolica, <a href="https://www.vatican.va/content/leo-xiv/it/apost_exhortations/documents/20251004-dilexi-te.html">Dilexi te</a>',
                      cardinali='<a href="/filo/collegio-cardinalizio/">cardinali</a>', elettori='<a href="/filo/collegio-cardinalizio/">cardinali elettori</a>', santi='santi proclamati'),
               come='Come contiamo', alt2='Lo schermo della Sala Stampa della Santa Sede con le chiavi, la tiara e il nome dell’ufficio', did2='Lo schermo della Sala Stampa della Santa Sede.',
               regole='Ogni totale è ricavato dal Bollettino della Sala Stampa e dai testi pubblicati su vatican.va. Queste sono le regole.',
               crit=[('Viaggi apostolici', 'solo quelli chiamati così nel titolo ufficiale. Sono Turchia e Libano (prima che cominciasse il Filo del giorno), Principato di Monaco, Algeria con Camerun, Angola e Guinea Equatoriale, Spagna, Francia, Uruguay con Argentina e Perù. La visita pastorale nella Repubblica di San Marino e a Rimini resta fuori.'),
                     ('Udienze generali', 'una per data. Le 9 udienze giubilari non sono comprese.'),
                     ('Angelus e Regina Caeli', 'uno per data, anche durante i viaggi.'),
                     ('Parrocchie di Roma', 'solo le visite pastorali. Sono Santa Maria Regina Pacis a Ostia Lido, Sacro Cuore di Gesù a Castro Pretorio, Ascensione al Quarticciolo, Santa Maria della Presentazione, Sacro Cuore di Gesù a Ponte Mammolo, Sant’Andrea delle Fratte, San Carlo da Sezze, Sant’Eligio, Santa Lucia e San Roberto Bellarmino.'),
                     ('Santi', 'Pier Giorgio Frassati e Carlo Acutis il 7 settembre 2025. Ignazio Choukrallah Maloyan, Peter To Rot, Vincenza Maria Poloni, Maria del Monte Carmelo Rendiles Martínez, Maria Troncatti, José Gregorio Hernández Cisneros e Bartolo Longo il 19 ottobre 2025.'),
                     ('Cardinali', 'statistiche della Sala Stampa al {agg_col}, aggiornate con i decessi e gli ottantesimi compleanni successivi.'),
                     ('Parole', 'contate sul testo ufficiale italiano del messaggio, senza gli auguri nelle varie lingue.')],
               fonti='Fonti', titolo='Papa Leone XIV in numeri: viaggi, udienze, santi e cardinali',
               desc='Quanti viaggi ha fatto papa Leone XIV? {viaggi}, in {paesi} Paesi. E poi {udienze} udienze generali, {santi} santi e {cardinali} cardinali. Dati ufficiali al {d}.',
               fine='<a href="/filo/viaggi/">I viaggi di Leone XIV</a> · <a href="/filo/collegio-cardinalizio/">Il Collegio cardinalizio oggi</a> · <a href="/filo/concistori/">I concistori</a> · <a href="/filo/cardinali-morti-2026/">Cardinali morti nel 2026</a> · <a href="/filo/oggi/">Papa Leone XIV oggi</a> · <a href="/filo/">Tutte le puntate</a>',
               casa='Tutti i numeri del pontificato'),
    'en': dict(home='Home', serie=SERIE_EN, serie_u='/en/filo/', aria='Breadcrumb', nome='Pope Leo XIV in numbers', h1='Pope Leo XIV <em>in numbers</em>',
               agg='updated', intro='Every Sunday, three numbers from the Pope’s week, chosen for the story they tell. Below, the figures of the pontificate, each with its date and its criterion.',
               tre='Three numbers of the week', dal='From {a} to {b}', prec='The previous week, from {a} to {b}', punt='The instalment',
               pont='The pontificate so far', al='As of {d}',
               alt='Leo XIV waves from the central loggia to the crowd filling Saint Peter’s Square',
               did='Vatican, 5 April 2026: Leo XIV on the loggia of Saint Peter’s before the Easter Urbi et Orbi blessing.', foto='Photo',
               riepilogo='Elected on 8 May 2025, Pope Leo XIV has so far made {viaggi} apostolic journeys to {paesi} countries. He has held {udienze} General Audiences and led the Angelus or the Regina Caeli {angelus} times. '
                         'He has published one encyclical and one apostolic exhortation, proclaimed {santi} saints and visited {parrocchie} parishes in Rome. '
                         'He has not yet created any cardinals: the first seven are announced for the consistory of 22 February 2027.',
               g=['On the road', 'The word', 'Cardinals and saints'],
               v=dict(giorni='days of pontificate, since the election of 8 May 2025', viaggi='<a href="/en/filo/journeys/">apostolic journeys</a>', paesi='countries visited on those journeys',
                      parrocchie='parishes in Rome on pastoral visits', udienze='General Audiences', angelus='Angelus and Regina Caeli',
                      encicliche='encyclical, <a href="/en/filo/topics/magnifica-humanitas/">Magnifica humanitas</a>',
                      esortazioni='apostolic exhortation, <a href="https://www.vatican.va/content/leo-xiv/en/apost_exhortations/documents/20251004-dilexi-te.html">Dilexi te</a>',
                      cardinali='<a href="/en/filo/college-of-cardinals/">cardinals</a>', elettori='<a href="/en/filo/college-of-cardinals/">cardinal electors</a>', santi='saints proclaimed'),
               come='How we count', alt2='The screen of the Holy See Press Office with the keys, the tiara and the name of the office in Italian', did2='The screen of the Holy See Press Office.',
               regole='Every total is drawn from the Bulletin of the Holy See Press Office and from the texts published on vatican.va. These are the rules.',
               crit=[('Apostolic journeys', 'only those given this name in the official title. They are Türkiye and Lebanon (before the Thread of the Day began), the Principality of Monaco, Algeria with Cameroon, Angola and Equatorial Guinea, Spain, France, and Uruguay with Argentina and Peru. The pastoral visit to the Republic of San Marino and Rimini is not included.'),
                     ('General Audiences', 'one per date. The 9 Jubilee Audiences are not included.'),
                     ('Angelus and Regina Caeli', 'one per date, including those during journeys.'),
                     ('Parishes in Rome', 'pastoral visits only. They are Santa Maria Regina Pacis in Ostia Lido, Sacro Cuore di Gesù in Castro Pretorio, Ascensione in Quarticciolo, Santa Maria della Presentazione, Sacro Cuore di Gesù in Ponte Mammolo, Sant’Andrea delle Fratte, San Carlo da Sezze, Sant’Eligio, Santa Lucia and San Roberto Bellarmino.'),
                     ('Saints', 'Pier Giorgio Frassati and Carlo Acutis on 7 September 2025. Ignazio Choukrallah Maloyan, Peter To Rot, Vincenza Maria Poloni, Maria del Monte Carmelo Rendiles Martínez, Maria Troncatti, José Gregorio Hernández Cisneros and Bartolo Longo on 19 October 2025.'),
                     ('Cardinals', 'Press Office statistics as of {agg_col}, updated with later deaths and 80th birthdays.'),
                     ('Words', 'counted in the official Italian text of the message, without the greetings in various languages.')],
               fonti='Sources', titolo='Pope Leo XIV in numbers: journeys, audiences, saints, cardinals',
               desc='How many journeys has Pope Leo XIV made? {viaggi}, to {paesi} countries. Plus {udienze} General Audiences, {santi} saints and {cardinali} cardinals. Official data as of {d}.',
               fine='<a href="/en/filo/journeys/">The Pope’s journeys</a> · <a href="/en/filo/college-of-cardinals/">The College of Cardinals today</a> · <a href="/en/filo/today/">Pope Leo XIV today</a> · <a href="/en/filo/">All instalments</a> · <a href="/filo/leone-xiv-in-numeri/" hreflang="it" lang="it">In Italian</a>',
               casa='All the figures of the pontificate'),
    'es': dict(home='Inicio', serie=SERIE_ES, serie_u='/es/filo/', aria='Ruta de navegación', nome='León XIV en cifras', h1='León XIV <em>en cifras</em>',
               agg='actualizado al', intro='Cada domingo, tres números de la semana del Papa, elegidos por lo que cuentan. Más abajo, las cifras del pontificado, con su fecha y su criterio.',
               tre='Tres números de la semana', dal='Del {a} al {b}', prec='La semana anterior, del {a} al {b}', punt='La entrega',
               pont='El pontificado hasta hoy', al='Al {d}',
               alt='León XIV saluda desde el balcón central a la multitud que llena la plaza de San Pedro',
               did='Vaticano, 5 de abril de 2026: León XIV en el balcón de San Pedro antes de la bendición Urbi et Orbi de Pascua.', foto='Foto',
               riepilogo='Elegido el 8 de mayo de 2025, el papa León XIV ha realizado hasta ahora {viaggi} viajes apostólicos a {paesi} países. Ha celebrado {udienze} audiencias generales y ha dirigido {angelus} veces el Ángelus o el Regina Caeli. '
                         'Ha publicado una encíclica y una exhortación apostólica, ha proclamado {santi} santos y ha visitado {parrocchie} parroquias de Roma. '
                         'Todavía no ha creado cardenales: los siete primeros están anunciados para el consistorio del 22 de febrero de 2027.',
               g=['En camino', 'La palabra', 'Cardenales y santos'],
               v=dict(giorni='días de pontificado, desde la elección del 8 de mayo de 2025', viaggi='viajes apostólicos', paesi='países visitados en esos viajes',
                      parrocchie='parroquias de Roma en visita pastoral', udienze='audiencias generales', angelus='Ángelus y Regina Caeli',
                      encicliche='encíclica, <a href="https://www.vatican.va/content/leo-xiv/es/encyclicals/documents/20260515-magnifica-humanitas.html">Magnifica humanitas</a>',
                      esortazioni='exhortación apostólica, <a href="https://www.vatican.va/content/leo-xiv/es/apost_exhortations/documents/20251004-dilexi-te.html">Dilexi te</a>',
                      cardinali='cardenales', elettori='cardenales electores', santi='santos proclamados'),
               come='Cómo contamos', alt2='La pantalla de la Oficina de Prensa de la Santa Sede con las llaves, la tiara y el nombre de la oficina en italiano', did2='La pantalla de la Oficina de Prensa de la Santa Sede.',
               regole='Cada total procede del Boletín de la Oficina de Prensa y de los textos publicados en vatican.va. Estas son las reglas.',
               crit=[('Viajes apostólicos', 'solo los que llevan ese nombre en el título oficial. Son Turquía y Líbano (antes de que empezara El hilo del día), el Principado de Mónaco, Argelia con Camerún, Angola y Guinea Ecuatorial, España, Francia y Uruguay con Argentina y Perú. La visita pastoral a la República de San Marino y a Rímini queda fuera.'),
                     ('Audiencias generales', 'una por fecha. No se incluyen las 9 audiencias jubilares.'),
                     ('Ángelus y Regina Caeli', 'uno por fecha, también durante los viajes.'),
                     ('Parroquias de Roma', 'solo las visitas pastorales. Son Santa Maria Regina Pacis en Ostia Lido, Sacro Cuore di Gesù en Castro Pretorio, Ascensione en el Quarticciolo, Santa Maria della Presentazione, Sacro Cuore di Gesù en Ponte Mammolo, Sant’Andrea delle Fratte, San Carlo da Sezze, Sant’Eligio, Santa Lucia y San Roberto Bellarmino.'),
                     ('Santos', 'Pier Giorgio Frassati y Carlo Acutis el 7 de septiembre de 2025. Ignazio Choukrallah Maloyan, Peter To Rot, Vincenza Maria Poloni, Maria del Monte Carmelo Rendiles Martínez, Maria Troncatti, José Gregorio Hernández Cisneros y Bartolo Longo el 19 de octubre de 2025.'),
                     ('Cardenales', 'estadísticas de la Oficina de Prensa al {agg_col}, actualizadas con los fallecimientos y los octogésimos cumpleaños posteriores.'),
                     ('Palabras', 'contadas en el texto oficial italiano del mensaje, sin las felicitaciones en varios idiomas.')],
               fonti='Fuentes', titolo='León XIV en cifras: viajes, audiencias, santos y cardenales',
               desc='¿Cuántos viajes ha hecho el papa León XIV? {viaggi}, a {paesi} países. Y {udienze} audiencias generales, {santi} santos y {cardinali} cardenales. Datos oficiales al {d}.',
               fine='<a href="/es/filo/">Todas las entregas</a> · <a href="/filo/leone-xiv-in-numeri/" hreflang="it" lang="it">En italiano</a> · <a href="/en/filo/pope-leo-xiv-in-numbers/" hreflang="en" lang="en">En inglés</a>',
               casa='Todas las cifras del pontificado'),
}


def _num_dati():
    """Dati della pagina, con i giorni di pontificato e i cardinali calcolati alla data «aggiornato»."""
    cfg = json.loads((ROOT / 'data' / 'numeri.json').read_text())
    col = json.loads((ROOT / 'data' / 'collegio.json').read_text())
    car = json.loads((ROOT / 'data' / 'cardinali.json').read_text())
    giorno = datetime.date.fromisoformat(cfg['aggiornato'])
    morti = {m.get('nome_collegio', m['nome']).lower() for m in car['morti_2026'] if col['aggiornato'] < m['data'] <= cfg['aggiornato']}
    vivi = [x for x in col['cardinali'] if _nome_card(x).split(',')[0].lower() not in morti]
    n = {**cfg['totali'], 'giorni': (giorno - datetime.date(2025, 5, 8)).days + 1, 'cardinali': len(vivi),
         'elettori': sum(1 for x in vivi if x['elettore'] and _ottanta(x) > giorno)}
    return cfg, n, col['aggiornato']


def _num_periodo(a, b, lang, schema):
    D = {'it': data_it, 'en': data_en, 'es': data_es}[lang]
    da, db = D(a), D(b)
    if a[:7] == b[:7]:  # stesso mese: «dal 21 al 26 dicembre 2026»
        da = str(int(a[8:]))
    elif a[:4] == b[:4]:
        da = da[:-8] if lang == 'es' else da[:-5]
    return schema.format(a=da, b=db)


def numeri_home(lang='it'):
    """Riquadro in home, sotto le puntate precedenti: i tre numeri della settimana, grandi, e il rimando alla pagina."""
    cfg, n, _ = _num_dati()
    T, sett = NUM_T[lang], cfg['settimane'][0]
    periodo = _num_periodo(sett['inizio'], sett['fine'], lang, T['dal'])
    voci = [(x['n'].format(**n), x.get('casa', {}).get(lang) or x[lang][0]) for x in sett['numeri']]
    for _, t in voci:  # una riga sola anche su telefono
        assert len(t) <= 46, f'numeri.json: descrizione troppo lunga per la home ({len(t)} caratteri), aggiungere «casa»: {t}'
    li = ''.join(f'\n        <li><a href="{NUM_URL[lang]}"><b>{k}</b> <span>{html.escape(t, quote=False)}</span></a></li>' for k, t in voci)
    return (f'\n    <aside class="nu-home" aria-labelledby="nu-home-t">\n      <div class="prec-testa"><h3 id="nu-home-t">{T["nome"]} <span class="nu-home-q">{periodo}</span></h3>'
            f'<a class="leggi" href="{NUM_URL[lang]}">{T["casa"]} <span aria-hidden="true">→</span></a></div>\n      <ul>{li}\n      </ul>\n    </aside>\n  ')


def _num_ld_foto(base, credito, w, h, didascalia):
    return {"@type": "ImageObject", "url": f'{SITE}/img/{base}-1200.webp', "contentUrl": f'{SITE}/img/{base}-1200.webp', "width": w, "height": h, "caption": didascalia,
            "creditText": credito, "copyrightNotice": "© " + credito, "creator": {"@type": "Organization", "name": credito},
            "license": SITE + "/crediti/", "acquireLicensePage": SITE + "/crediti/"}


def numeri(lang='it', slug_ok=()):
    """Pagina in una lingua. slug_ok: puntate che esistono in quella lingua."""
    from PIL import Image
    T = NUM_T[lang]
    cfg, n, agg_col = _num_dati()
    D = {'it': data_it, 'en': data_en, 'es': data_es}[lang]
    pre = {'it': '/filo/', 'en': '/en/filo/', 'es': '/es/filo/'}[lang]
    path, agg = NUM_URL[lang], cfg['aggiornato']
    val = {**n, 'd': D(agg), 'agg_col': D(agg_col)}
    e = lambda s: html.escape(s.format(**val), quote=False)

    def link(x, testo):
        if x['puntata'] in slug_ok:
            return f'<a href="{pre}{x["puntata"]}/">{html.escape(testo, quote=False)}</a>'
        return f'<a href="/filo/{x["puntata"]}/" hreflang="it" lang="it">{html.escape(testo, quote=False)}</a>'

    sett = cfg['settimane'][0]
    tre = ''.join(f'\n        <li><p class="nu-n" aria-hidden="true">{x["n"].format(**val)}</p><div><h3><span class="nu-vis">{x["n"].format(**val)} </span>{e(x[lang][0])}</h3>'
                  f'<p>{e(x[lang][1])}</p><p class="nu-l">{link(x, x[lang][2])}</p></div></li>' for x in sett['numeri'])
    prec = ''
    if len(cfg['settimane']) > 1:
        s1 = cfg['settimane'][1]
        voci = ''.join(f'<li><b>{x["n"].format(**val)}</b> {e(x[lang][0])} {link(x, T["punt"])}</li>' for x in s1['numeri'])
        prec = f'\n      <details class="nu-d"><summary>{_num_periodo(s1["inizio"], s1["fine"], lang, T["prec"])}</summary><ul class="nu-prec">{voci}</ul></details>'
    gruppi = ''
    for tit, chiavi in zip(T['g'], (('giorni', 'viaggi', 'paesi', 'parrocchie'), ('udienze', 'angelus', 'encicliche', 'esortazioni'), ('cardinali', 'elettori', 'santi'))):
        celle = ''.join(f'<div><dt>{T["v"][k]}</dt><dd>{n[k]}</dd></div>' for k in chiavi)
        gruppi += f'\n      <h3 class="nu-h">{tit}</h3>\n      <dl class="nu-g{" nu-3" if len(chiavi) == 3 else ""}">{celle}</dl>'
    w, h = Image.open(PUB / 'img' / (NUM_FOTO + '-1200.webp')).size
    w2, h2 = Image.open(PUB / 'img' / 'rif/sala-stampa-1200.webp').size
    crit = ''.join(f'\n          <li><strong>{html.escape(a)}:</strong> {e(b)}</li>' for a, b in T['crit'])
    fonti = ''.join(f'<li><a href="{html.escape(f[lang][1])}">{html.escape(f[lang][0], quote=False)}</a></li>' for f in cfg['fonti'])
    bric, bld = _briciole([(T['home'], {'it': '/', 'en': '/en/', 'es': '/es/'}[lang]), (T['serie'], T['serie_u']), (T['nome'], None)], T['aria'])
    body = f'''<div class="wrap">
  <main id="contenuto" class="pagina larga pagina-rif pagina-numeri">
    {bric}
    <span class="label gold">{T['serie']} · {T['agg']} <time datetime="{agg}">{D(agg)}</time></span>
    <h1>{T['h1']}</h1>
    {SEGNO}
    <p class="intro">{T['intro']}</p>
    <section class="nu-sett">
      <h2>{T['tre']}</h2>
      <p class="nu-quando">{_num_periodo(sett['inizio'], sett['fine'], lang, T['dal'])}</p>
      <ol class="nu-tre">{tre}
      </ol>{prec}
    </section>
    <section class="nu-pont">
      <h2>{T['pont']}</h2>
      <p class="nu-quando">{T['al'].format(d=D(agg))}</p>
      <figure class="foto-grande foto-rif nu-foto"><img src="/img/{NUM_FOTO}.webp" srcset="/img/{NUM_FOTO}.webp 640w, /img/{NUM_FOTO}-1200.webp 1200w" sizes="(max-width: 760px) 100vw, 60rem" width="{w}" height="{h}" alt="{html.escape(T['alt'])}" loading="lazy"><figcaption>{T['did']} <span class="credito">{T['foto']} Vatican Media</span></figcaption></figure>
      <p class="nu-riep">{T['riepilogo'].format(**val)}</p>{gruppi}
    </section>
    <section class="nu-fonte">
      <h2>{T['come']}</h2>
      <div class="nu-due">
        <figure><img src="/img/rif/sala-stampa.webp" srcset="/img/rif/sala-stampa.webp 640w, /img/rif/sala-stampa-1200.webp 1200w" sizes="(max-width: 700px) 100vw, 25rem" width="{w2}" height="{h2}" alt="{html.escape(T['alt2'])}" loading="lazy"><figcaption>{T['did2']} <span class="credito">{T['foto']} Siciliani-Gennari/SIR</span></figcaption></figure>
        <div><p>{T['regole']}</p>
        <ul>{crit}
        </ul></div>
      </div>
    </section>
    <div class="fonti"><span class="label">{T['fonti']}</span><ul>{fonti}</ul></div>
    <p class="ultima-p">{T['fine']}</p>
  </main>
</div>
'''
    title, desc = T['titolo'], T['desc'].format(**val)
    nudo = lambda s: html.unescape(re.sub(r'<[^>]+>', '', s))
    voci_ld = [f'{n[k]} {nudo(T["v"][k])}' for k in ('giorni', 'viaggi', 'paesi', 'parrocchie', 'udienze', 'angelus', 'encicliche', 'esortazioni', 'cardinali', 'elettori', 'santi')]
    foto = _num_ld_foto(NUM_FOTO, 'Vatican Media', w, h, T['did'])
    graph = [{"@type": "WebPage", "@id": SITE + path, "url": SITE + path, "name": title, "headline": T['nome'], "description": desc, "inLanguage": lang,
              "datePublished": NUM_CREATA, "dateModified": agg, "isPartOf": {"@id": SITE + pre}, "author": {"@id": SITE + "/#riccardo-benotti"},
              "publisher": {"@id": SITE + "/#riccardo-benotti"},
              "about": {'it': LEONE_LD, 'en': LEONE_LD_EN, 'es': LEONE_LD_ES}[lang],
              "primaryImageOfPage": foto, "image": [foto, _num_ld_foto('rif/sala-stampa', 'Siciliani-Gennari/SIR', w2, h2, T['did2'])],
              "citation": [f[lang][1] for f in cfg['fonti']],
              "mainEntity": {"@type": "ItemList", "name": T['nome'], "numberOfItems": len(voci_ld),
                             "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": v} for i, v in enumerate(voci_ld)]}}, bld]
    img = NUM_FOTO + '-1200.webp'
    alt = [(l, u) for l, u in NUM_URL.items()] + [('x-default', NUM_URL['it'])]
    if lang == 'it':
        _pagina(title, desc, path, body, graph, img=img, alt=alt, switch=NUM_URL['en'])
    elif lang == 'en':
        _pagina_en(title, desc, path, body, graph, img=img, alt=alt, switch=NUM_URL['it'])
    else:
        _pagina_es(title, desc, path, body, graph, img=img, alt=alt, switch=NUM_URL['it'])
    return [(path, agg, img)]
