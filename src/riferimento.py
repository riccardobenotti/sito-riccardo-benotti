import datetime
# Pagine di riferimento (dicembre 2026), pensate per le ricerche che arrivano da Google, in italiano e in inglese:
#   /filo/viaggi/<pagina>/          /en/filo/journeys/<pagina_en>/     un viaggio apostolico: programma ufficiale giorno per giorno, testi, puntate
#                                                                     (dati: viaggi.json, programmi_viaggi.json e programmi_viaggi_en.json)
#   /filo/oggi/                     /en/filo/today/                    «Papa Leone XIV oggi»: ultima puntata, agenda annunciata, ultimo Angelus e ultima udienza
#   /filo/collegio-cardinalizio/    /en/filo/college-of-cardinals/     numeri del Collegio dalle statistiche della Sala Stampa (collegio.json), elettori alla data della build
# La cronologia della salute del Papa sta nelle pagine del tema (temi.py, temi_en.py, cronologie.json).
# Eseguito da build.py dopo cardinali.py (italiano) e dopo filo_en.py (inglese). Foto in public/img/rif/ (640 e 1200 px) o quelle delle puntate (img/filo/).
RIF_CREATE = '2026-12-19'  # data di nascita delle pagine: lastmod minimo nella sitemap
GIORNI_SETT = ['lunedì', 'martedì', 'mercoledì', 'giovedì', 'venerdì', 'sabato', 'domenica']
DAYS_EN = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']

T = {
    'it': dict(foto='Foto', filo='Il filo del giorno', quando='Quando', durata='Durata', giorni='giorni', un_giorno='un giorno', paesi='Paesi', paese='Paese',
               testi='Testi del Papa', su_vat='su vatican.va', programma='Programma', non_pubbl='non ancora pubblicato', tappe='Le {n} tappe',
               prog_tit='Il programma, giorno per giorno',
               prog_nota='Orari locali, come nel programma ufficiale della Sala Stampa della Santa Sede. I titoli sottolineati portano al testo pronunciato dal Papa su vatican.va.',
               verso='Verso il viaggio', dopo='Dopo il viaggio', nelle='Nelle puntate di «{s}».', fonti='Fonti', prec='Viaggio precedente', succ='Viaggio successivo',
               prossimo='Prossimo viaggio', tutti='Tutti i viaggi di Leone XIV', oggi_l='Papa Leone XIV oggi', tutte='Tutte le puntate', home='Home', viaggi='Viaggi',
               annunciato='Viaggio annunciato', apostolico='Viaggio apostolico', e=' e ', in_='in', nel='nel'),
    'en': dict(foto='Photo', filo='Thread of the day', quando='When', durata='Length', giorni='days', un_giorno='one day', paesi='Countries', paese='Country',
               testi='Texts of the Pope', su_vat='on vatican.va', programma='Programme', non_pubbl='not yet published', tappe='The {n} stops',
               prog_tit='The programme, day by day',
               prog_nota='Local times, as in the official programme of the Holy See Press Office. Underlined titles link to the text delivered by the Pope on vatican.va.',
               verso='Before the journey', dopo='After the journey', nelle='In “{s}”.', fonti='Sources', prec='Previous journey', succ='Next journey',
               prossimo='Upcoming journey', tutti='All of Pope Leo XIV’s journeys', oggi_l='Pope Leo XIV today', tutte='All instalments', home='Home', viaggi='Journeys',
               annunciato='Announced journey', apostolico='Apostolic journey', e=' and ', in_='to', nel='to the'),
}


ISO_PAESI = {'Croazia': 'HR', 'Croatia': 'HR', 'Slovenia': 'SI', 'Uruguay': 'UY', 'Argentina': 'AR', 'Perù': 'PE', 'Peru': 'PE', 'Francia': 'FR', 'France': 'FR', 'Spagna': 'ES', 'Spain': 'ES', 'Algeria': 'DZ', 'Camerun': 'CM', 'Cameroon': 'CM', 'Angola': 'AO', 'Guinea Equatoriale': 'GQ', 'Equatorial Guinea': 'GQ', 'Principato di Monaco': 'MC', 'Principality of Monaco': 'MC'}


def _esc(s):
    return html.escape(typo(s), quote=False)


def _data(iso, lang):
    return data_it(iso) if lang == 'it' else data_en(iso)


def _mese_n(m, lang):
    return (MESI if lang == 'it' else MONTHS)[m - 1]


def _periodo(a, b, lang='it'):
    """«6-17 novembre 2026», «28 marzo 2026», «30 settembre-2 ottobre 2026» (in inglese «6-17 November 2026»)."""
    da, db = datetime.date.fromisoformat(a), datetime.date.fromisoformat(b)
    if da == db:
        return _data(a, lang)
    if (da.year, da.month) == (db.year, db.month):
        return f'{da.day}-{_data(b, lang)}'
    if da.year == db.year:
        return f'{da.day} {_mese_n(da.month, lang)}-{_data(b, lang)}'
    return f'{_data(a, lang)}-{_data(b, lang)}'


def _elenco(xs, lang='it'):
    xs = list(xs)
    return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + T[lang]['e'] + xs[-1]


def _figura_rif(f, lazy=False, sizes='(max-width: 760px) 100vw, 60rem', lang='it'):
    """Foto grande con didascalia e credito. f['file'] è il percorso senza estensione sotto /img/ (es. 'rif/viaggio-spagna', 'filo/2026-11-13').
    In inglese usa alt_en e didascalia_en."""
    from PIL import Image
    base = f['file']
    w, h = Image.open(PUB / 'img' / (base + '.webp')).size
    grande = PUB / 'img' / (base + '-1200.webp')
    srcset = f' srcset="/img/{base}.webp {w}w, /img/{base}-1200.webp {Image.open(grande).size[0]}w" sizes="{sizes}"' if grande.exists() else ''
    carica = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    alt = f.get('alt_en', f['alt']) if lang == 'en' else f['alt']
    did = f.get('didascalia_en', f.get('didascalia')) if lang == 'en' else f.get('didascalia')
    cap = f'<figcaption>{_esc(did)} <span class="credito">{T[lang]["foto"]} {html.escape(f["credito"])}</span></figcaption>' if did else ''
    return f'<figure class="foto-grande foto-rif"><img src="/img/{base}.webp"{srcset} width="{w}" height="{h}" alt="{html.escape(alt)}"{carica}>{cap}</figure>'


def _og(f):
    base = f['file']
    return base + ('-1200.webp' if (PUB / 'img' / (base + '-1200.webp')).exists() else '.webp')


def _nel_filo(p, lang='it'):
    """Rimando a una puntata: miniatura, titolo, sintesi."""
    sint = p.get('sintesi') or re.sub(r'<[^>]+>', '', p['paras'][0])
    th = (f'<a class="th" href="{p["url"]}" tabindex="-1" aria-hidden="true"><img src="/img/filo/{p["foto"]}" alt="" loading="lazy" decoding="async" width="160" height="107"{fuoco(p)}></a>'
          if p.get('foto') else '')
    return (f'\n      <aside class="nel-filo">{th}<div><span class="label">{T[lang]["filo"]} · <time datetime="{p["data"]}">{_data(p["data"], lang)}</time></span>'
            f'<a class="nf-tit" href="{p["url"]}">{p["titolo_html"]}</a><p>{html.escape(taglia(typo(html.unescape(sint)), 240), quote=False)}</p></div></aside>')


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
            if c and c not in ('Roma', 'Rome', 'Città del Vaticano', 'Vatican City') and c not in visti:
                visti.append(c)
    return visti


def _testi(giorni):
    return sum(1 for g in giorni for v in g['voci'] for u in [v['url']] + [a[1] for a in v['altri']] if u and 'vatican.va' in u)


def _prep(paesi, lang='it'):
    if lang == 'en':
        return ('to the ' if paesi[0].startswith('Principality') else 'to ') + _elenco(paesi, 'en')
    return ('nel ' if paesi[0].startswith('Principato') else 'in ') + _elenco(paesi)


def _path_viaggio(v, lang):
    return f'/filo/viaggi/{v["pagina"]}/' if lang == 'it' else f'/en/filo/journeys/{v["pagina_en"]}/'


def viaggi_pagine(puntate, lang='it'):
    """Pagine dei singoli viaggi. In inglese `puntate` sono le puntate inglesi (punt_en)."""
    L = T[lang]
    cfg = json.loads((ROOT / 'data' / 'viaggi.json').read_text())
    prog = json.loads((ROOT / 'data' / ('programmi_viaggi.json' if lang == 'it' else 'programmi_viaggi_en.json')).read_text())
    per_data = {p['data']: p for p in puntate}
    oggi = datetime.date.today().isoformat()
    con_pagina = sorted([v for v in cfg['viaggi'] if v.get('pagina') and (lang == 'it' or v.get('pagina_en'))], key=lambda v: v['inizio'])
    sx = (lambda k, v: v.get(k + '_en', v.get(k))) if lang == 'en' else (lambda k, v: v.get(k))
    serie, data_f = (SERIE, data_it) if lang == 'it' else (SERIE_EN, data_en)
    urls = []
    for i, v in enumerate(con_pagina):
        path = _path_viaggio(v, lang)
        path_it, path_en = f'/filo/viaggi/{v["pagina"]}/', (f'/en/filo/journeys/{v["pagina_en"]}/' if v.get('pagina_en') else None)
        paesi = sx('paesi', v)
        dove = _prep(paesi, lang)
        periodo = _periodo(v['inizio'], v['fine'], lang)
        giorni = prog.get(v.get('programma'), [])
        futuro = v['inizio'] > oggi
        n_giorni = (datetime.date.fromisoformat(v['fine']) - datetime.date.fromisoformat(v['inizio'])).days + 1
        intro = ''.join(f'\n    <p class="intro">{_esc(t)}</p>' for t in sx('intro', v))
        fe = v.get('foto_en', {})
        foto = {**v['foto'], **({'alt_en': fe['alt'], 'didascalia_en': fe['didascalia']} if fe else {})}

        # in breve
        tappe = _tappe(giorni)
        fatti = [(L['quando'], periodo), (L['durata'], f'{n_giorni} {L["giorni"]}' if n_giorni > 1 else L['un_giorno']),
                 (L['paesi'] if len(paesi) > 1 else L['paese'], _elenco(paesi, lang))]
        fatti += [(L['testi'], f'{_testi(giorni)} {L["su_vat"]}')] if giorni else [(L['programma'], L['non_pubbl'])]
        breve = ''.join(f'<div><dt class="label">{a}</dt><dd>{html.escape(b)}</dd></div>' for a, b in fatti)
        breve = f'\n    <dl class="facts in-breve">{breve}</dl>'
        if len(tappe) > 1:
            breve += f'\n    <p class="tappe"><span class="label">{L["tappe"].format(n=len(tappe))}</span> {html.escape(_elenco(tappe, lang))}.</p>'

        # programma giorno per giorno, con la puntata del giorno
        usate = set()
        sezioni = ''
        if giorni:
            sezioni += f'\n    <h2 class="viaggi-gruppo">{L["prog_tit"]}</h2>\n    <p class="nota-prog">{L["prog_nota"]}</p>'
        for g in giorni:
            d = datetime.date.fromisoformat(g['data'])
            voci = ''.join(_voce_programma(x) for x in g['voci'])
            filo = ''
            if g['data'] in per_data:
                filo = _nel_filo(per_data[g['data']], lang)
                usate.add(g['data'])
            gtit = f'{GIORNI_SETT[d.weekday()].capitalize()} {d.day} {MESI[d.month - 1]}' if lang == 'it' else f'{DAYS_EN[d.weekday()]} {d.day} {MONTHS[d.month - 1]}'
            sezioni += f'''
    <section class="giorno" id="giorno-{g["data"]}">
      <h3><span class="g-data">{gtit}</span> <span class="g-percorso">{html.escape(g["percorso"])}</span></h3>
      <ol class="programma">{voci}
      </ol>{filo}
    </section>'''

        # puntate non legate a un giorno del programma: annuncio, preparazione, bilancio
        note = v.get('correlate_en', {}) if lang == 'en' else {}
        altre = [(d, '') for d in v.get('puntate', []) if d not in usate] + [(d, note.get(d, n) if lang == 'en' else n) for d, n in v.get('correlate', []) if d not in usate]
        visti, altre2 = set(), []
        for d, n in sorted(altre, key=lambda x: (x[0], x[1] == '')):
            if d in per_data and d not in visti:
                visti.add(d)
                altre2.append((d, n))
        prima = [x for x in altre2 if x[0] < v['inizio']]
        dopo = [x for x in altre2 if x[0] > v['fine']]
        for titolo_s, lista in ((L['verso'], prima), (L['dopo'], dopo)):
            if not lista:
                continue
            li = ''.join(f'''
        <li><time class="mono" datetime="{d}">{data_f(d)}</time> <span><a href="{per_data[d]["url"]}">{per_data[d]["titolo_html"]}</a>{(" <span class=\'nota\'>" + _esc(n) + "</span>") if n else ""}</span></li>''' for d, n in lista)
            sezioni += f'\n    <h2 class="viaggi-gruppo">{titolo_s}</h2>\n    <p class="nota-prog">{L["nelle"].format(s=serie)}</p>\n    <ol class="viaggio-puntate">{li}\n    </ol>'

        for s in sx('sezioni', v) or []:
            sezioni += f'\n    <h2 class="viaggi-gruppo">{html.escape(s["titolo"])}</h2>' + ''.join(f'\n    <p>{typo_html(t)}</p>' for t in s['paragrafi'])

        fonti = ''.join(f'<li><a href="{html.escape(u)}">{_esc(t)}</a></li>' for t, u in (sx('fonti', v) or []))
        fonti = f'\n    <div class="fonti"><span class="label">{L["fonti"]}</span><ul>{fonti}</ul></div>' if fonti else ''

        prec = con_pagina[i - 1] if i > 0 else None
        succ = con_pagina[i + 1] if i + 1 < len(con_pagina) else None
        vic = ''
        if prec or succ:
            vic = (f'\n    <nav class="vicine" aria-label="{L["viaggi"]}">'
                   + (f'<a href="{_path_viaggio(prec, lang)}"><span class="label">{L["prec"]}</span>{html.escape(_elenco(sx("paesi", prec), lang))}</a>' if prec else '<span></span>')
                   + (f'<a href="{_path_viaggio(succ, lang)}" style="text-align:right"><span class="label">{L["prossimo"] if succ["inizio"] > oggi else L["succ"]}</span>{html.escape(_elenco(sx("paesi", succ), lang))}</a>' if succ else '')
                   + '</nav>')

        nome_br = _elenco(paesi, lang)
        if lang == 'it':
            bric, bld = _briciole([('Home', '/'), (SERIE, '/filo/'), ('Viaggi', '/filo/viaggi/'), (nome_br, None)])
            altro = f' · <a href="{path_en}" hreflang="en" lang="en">In English</a>' if path_en else ''
            fine = f'<a href="/filo/viaggi/">{L["tutti"]}</a> · <a href="/filo/oggi/">{L["oggi_l"]}</a> · <a href="/filo/">{L["tutte"]}</a>{altro}'
        else:
            bric, bld = _briciole([('Home', '/en/'), (SERIE_EN, '/en/filo/'), ('Journeys', '/en/filo/journeys/'), (nome_br, None)], 'Breadcrumb')
            fine = f'<a href="/en/filo/journeys/">{L["tutti"]}</a> · <a href="/en/filo/today/">{L["oggi_l"]}</a> · <a href="/en/filo/">{L["tutte"]}</a> · <a href="{path_it}" hreflang="it" lang="it">In Italian</a>'
        tipo = L['annunciato'] if futuro else L['apostolico']
        p1, p2 = dove.split(' ', 1) if lang == 'it' or not dove.startswith('to the ') else ('to', dove[3:])
        h1 = (f'Il viaggio di papa Leone XIV {html.escape(p1)} <em>{html.escape(p2)}</em>' if lang == 'it'
              else f'Pope Leo XIV’s journey {html.escape(p1)} <em>{html.escape(p2)}</em>')
        body = f'''<div class="wrap">
  <main id="contenuto" class="pagina larga pagina-rif">
    {bric}
    <span class="label gold">{tipo} · {periodo}</span>
    <h1>{h1}</h1>
    {SEGNO}{intro}
    {_figura_rif(foto, lang=lang)}{breve}{sezioni}{fonti}{vic}
    <p class="ultima-p">{fine}</p>
  </main>
</div>
'''
        intro_txt = ' '.join(sx('intro', v))
        if lang == 'it':
            nome_ev = f'Viaggio apostolico di papa Leone XIV {dove}'
            if futuro:
                title = f'Viaggio di papa Leone XIV {dove} ({periodo}): date e programma'
                desc = f'Leone XIV {dove} dal {periodo.replace("-", " al ", 1)}: l’annuncio della Sala Stampa, che cosa si sa del programma, i precedenti viaggi dei Papi e le puntate di «{SERIE}».'
            else:
                title = f'Viaggio di papa Leone XIV {dove}: programma, tappe e testi'
                desc = (f'Il viaggio apostolico di Leone XIV {dove} ({periodo}) giorno per giorno: programma ufficiale, '
                        + (f'tappe ({", ".join(tappe[:4])}…), ' if len(tappe) > 4 else '') + f'testi del Papa e puntate di «{SERIE}».')
        else:
            nome_ev = f'Apostolic journey of Pope Leo XIV {dove}'
            if futuro:
                title = f'Pope Leo XIV’s trip {dove} ({periodo}): dates and programme'
                desc = f'Pope Leo XIV goes {dove} from {periodo.replace("-", " to ", 1)}: the Press Office announcement, what is known of the programme, earlier papal visits and the instalments of “{SERIE_EN}”.'
            else:
                title = f'Pope Leo XIV’s trip {dove}: programme, stops and texts'
                desc = (f'Pope Leo XIV’s apostolic journey {dove} ({periodo}) day by day: the official programme, '
                        + (f'stops ({", ".join(tappe[:4])}…), ' if len(tappe) > 4 else '') + f'the Pope’s texts and the instalments of “{SERIE_EN}”.')
        img = _og(v['foto'])
        ev = {"@type": "Event", "@id": SITE + path + '#viaggio', "name": nome_ev, "startDate": v['inizio'], "endDate": v['fine'],
              "eventStatus": "https://schema.org/EventScheduled", "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
              "location": [{"@type": "Place", "name": p, "address": {"@type": "PostalAddress", "addressCountry": ISO_PAESI[p]}} for p in paesi], "description": taglia(intro_txt, 300),
              "image": f'{SITE}/img/{img}', "performer": LEONE_LD if lang == 'it' else LEONE_LD_EN, "inLanguage": lang,
              "organizer": {"@type": "Organization", "name": "Santa Sede" if lang == 'it' else "Holy See", "url": "https://www.vatican.va/"},
              "url": SITE + path}
        modif = max([RIF_CREATE] + [d for d in v.get('puntate', []) + [c[0] for c in v.get('correlate', [])] if d in per_data])
        graph = [{"@type": "WebPage", "@id": SITE + path, "url": SITE + path, "name": title, "inLanguage": lang,
                  "isPartOf": {"@id": SITE + ("/filo/" if lang == 'it' else "/en/filo/")}, "about": {"@id": SITE + path + '#viaggio'},
                  "mainEntity": {"@id": SITE + path + '#viaggio'}, "author": {"@id": SITE + "/#riccardo-benotti"},
                  "primaryImageOfPage": f'{SITE}/img/{img}', "dateModified": modif}, ev, bld]
        if lang == 'it':
            _pagina(title, taglia(desc, 158), path, body, graph, img=img)
        else:
            _pagina_en(title, taglia(desc, 158), path, body, graph, img=img,
                       alt=[('it', path_it), ('en', path), ('x-default', path_it)], switch=path_it)
        urls.append((path, modif, img))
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


def pagina_oggi(puntate, lang='it'):
    """«Papa Leone XIV oggi». In inglese `puntate` sono le puntate inglesi."""
    p0 = puntate[0]
    oggi = datetime.date.today().isoformat()
    en = lang == 'en'
    path = '/en/filo/today/' if en else '/filo/oggi/'
    # agenda: viaggi e concistori annunciati, solo quelli futuri
    agenda = []
    for v in json.loads((ROOT / 'data' / 'viaggi.json').read_text())['viaggi']:
        if v.get('inizio', '') > oggi:
            if en:
                link = f'/en/filo/journeys/{v["pagina_en"]}/' if v.get('pagina_en') else '/en/filo/journeys/'
                agenda.append((v['inizio'], _periodo(v['inizio'], v['fine'], 'en'), f'Apostolic journey {_prep(v.get("paesi_en", v["paesi"]), "en")}', link))
            else:
                link = f'/filo/viaggi/{v["pagina"]}/' if v.get('pagina') else '/filo/viaggi/'
                agenda.append((v['inizio'], _periodo(v['inizio'], v['fine']), f'Viaggio apostolico {_prep(v["paesi"])}', link))
    for c in json.loads((ROOT / 'data' / 'cardinali.json').read_text())['concistori']:
        if c['inizio'] > oggi:
            if en:
                tit = ('Consistory for the creation of new cardinals' if 'creazione' in c['tipo'] else 'Consistory')
                agenda.append((c['inizio'], _periodo(c['inizio'], c['fine'], 'en'), tit, '/en/filo/college-of-cardinals/'))
            else:
                agenda.append((c['inizio'], _periodo(c['inizio'], c['fine']), c['titolo'], f'/filo/concistori/#{c["slug"]}'))
    agenda.sort()
    ag = ''.join(f'\n        <li><time class="mono" datetime="{d}">{html.escape(per)}</time> <a href="{u}">{_esc(t)}</a></li>' for d, per, t, u in agenda)
    if ag:
        ag = (f'\n    <h2 class="viaggi-gruppo">{"Coming up" if en else "In agenda"}</h2>\n    <p class="nota-prog">'
              f'{"Engagements already announced by the Holy See Press Office." if en else "Gli appuntamenti già annunciati dalla Sala Stampa della Santa Sede."}</p>'
              f'\n    <ol class="viaggio-puntate">{ag}\n    </ol>')

    def ultimo(rx_t, rx_u):
        for p in puntate:
            f = _fonte_di(p, rx_t, rx_u)
            if f:
                return p, f
        return None, None

    blocchi = ''
    casi = ((('The latest Angelus', r'angelus|regina caeli', r'/angelus/', 'The Angelus text'),
             ('The latest General Audience', r'general audience|udienza generale', r'/audiences/', 'The catechesis text')) if en else
            (('L’ultimo Angelus', r'angelus|regina caeli', r'/angelus/', 'Il testo dell’Angelus'),
             ('L’ultima udienza generale', r'udienza generale', r'/audiences/', 'Il testo della catechesi')))
    for titolo_b, rx_t, rx_u, nome_t in casi:
        p, f = ultimo(rx_t, rx_u)
        if not p:
            continue
        d = datetime.date.fromisoformat(p['data'])
        gg = DAYS_EN[d.weekday()] if en else GIORNI_SETT[d.weekday()].capitalize()
        blocchi += (f'\n      <div class="ultimo"><h2 class="label">{titolo_b}</h2>'
                    f'<p class="u-data"><time datetime="{p["data"]}">{gg} {_data(p["data"], lang)}</time></p>'
                    f'<a class="nf-tit" href="{p["url"]}">{p["titolo_html"]}</a>'
                    f'<p><a href="{html.escape(f[1])}">{nome_t}</a> · <a href="{p["url"]}">{"The instalment" if en else "La puntata"}</a></p></div>')
    blocchi = f'\n    <div class="ultimi">{blocchi}\n    </div>' if blocchi else ''

    recenti = ''.join(f'''
        <li><time class="mono" datetime="{p["data"]}">{_data(p["data"], lang)}</time> <a href="{p["url"]}">{p["titolo_html"]}</a></li>''' for p in puntate[1:8])
    d0 = datetime.date.fromisoformat(p0['data'])
    if en:
        quando = f'{DAYS_EN[d0.weekday()]} {data_en(p0["data"])}'
        q = {**p0, 'alt': 'Photo of the instalment of ' + data_en(p0['data']) + ': ' + p0['titolo_txt'][:150]}
        apertura = apertura_html(q, data_en, 'Read the instalment', _nome_paese_en, figura(q, lazy=False, grande=True))
        bric, bld = _briciole([('Home', '/en/'), (SERIE_EN, '/en/filo/'), ('Pope Leo XIV today', None)], 'Breadcrumb')
        body = f'''<div class="wrap">
  <main id="contenuto" class="pagina larga pagina-rif pagina-oggi">
    {bric}
    <span class="label gold">{SERIE_EN} · updated {quando}</span>
    <h1>Pope Leo XIV <em>today</em></h1>
    {SEGNO}
    <p class="intro">What Pope Leo XIV said and did on his most recent day, in the summary of “{SERIE_EN}”, built on the official documents of the Holy See. The page is updated with every new instalment.</p>
    <section class="oggi-apertura" aria-label="The latest instalment">{apertura}
    </section>{blocchi}{ag}
    <h2 class="viaggi-gruppo">The previous days</h2>
    <ol class="viaggio-puntate">{recenti}
    </ol>
    <p class="ultima-p"><span class="label">In depth</span> <a href="/en/filo/pope-leo-xiv-in-numbers/">Pope Leo XIV in numbers</a> · <a href="/en/filo/journeys/">The Pope’s journeys</a> · <a href="/en/filo/college-of-cardinals/">The College of Cardinals today</a> · <a href="/en/filo/topics/the-popes-health/">The Pope’s health</a> · <a href="/en/filo/topics/">Topics</a> · <a href="/en/filo/">All instalments</a> · <a href="/filo/oggi/" hreflang="it" lang="it">In Italian</a></p>
  </main>
</div>
'''
        title = 'Pope Leo XIV today: what he said and did'
        desc = taglia(f'Updated {quando}. {p0["titolo_txt"]}. The daily summary of “{SERIE_EN}”, with official sources.', 158)
    else:
        quando = f'{GIORNI_SETT[d0.weekday()]} {data_it(p0["data"])}'
        apertura = apertura_html(p0, data_it, 'Leggi la puntata', nome_paese, figura(p0, lazy=False, grande=True))
        bric, bld = _briciole([('Home', '/'), (SERIE, '/filo/'), ('Papa Leone XIV oggi', None)])
        body = f'''<div class="wrap">
  <main id="contenuto" class="pagina larga pagina-rif pagina-oggi">
    {bric}
    <span class="label gold">{SERIE} · aggiornato a {quando}</span>
    <h1>Papa Leone XIV <em>oggi</em></h1>
    {SEGNO}
    <p class="intro">Che cosa ha detto e fatto papa Leone XIV nell’ultima giornata, nella sintesi di «{SERIE}» costruita sui documenti ufficiali della Santa Sede. La pagina si aggiorna con ogni nuova puntata.</p>
    <section class="oggi-apertura" aria-label="L’ultima puntata">{apertura}
    </section>{blocchi}{ag}
    <h2 class="viaggi-gruppo">I giorni precedenti</h2>
    <ol class="viaggio-puntate">{recenti}
    </ol>
    <p class="ultima-p"><span class="label">Approfondimenti</span> <a href="/filo/leone-xiv-in-numeri/">Leone XIV in numeri</a> · <a href="/filo/viaggi/">I viaggi del Papa</a> · <a href="/filo/collegio-cardinalizio/">Il Collegio cardinalizio oggi</a> · <a href="/filo/concistori/">I concistori</a> · <a href="/filo/temi/salute-del-papa/">La salute del Papa</a> · <a href="/filo/temi/">Temi</a> · <a href="/filo/">Tutte le puntate</a> · <a href="/en/filo/today/" hreflang="en" lang="en">In English</a></p>
  </main>
</div>
'''
        title = 'Papa Leone XIV oggi: che cosa ha detto e fatto'
        desc = taglia(f'Aggiornato a {quando}. {p0["titolo_txt"]}. La sintesi quotidiana di «{SERIE}», con le fonti ufficiali.', 158)
    graph = [{"@type": "WebPage", "@id": SITE + path, "url": SITE + path, "name": title, "inLanguage": lang, "dateModified": p0['pubblicato'],
              "isPartOf": {"@id": SITE + ("/en/filo/" if en else "/filo/")}, "about": LEONE_LD_EN if en else LEONE_LD, "author": {"@id": SITE + "/#riccardo-benotti"},
              "mainEntity": {"@type": "NewsArticle", "headline": p0['titolo_txt'][:110], "url": SITE + p0['url'], "datePublished": p0['pubblicato'],
                             "author": {"@id": SITE + "/#riccardo-benotti"}}}, bld]
    img = None
    if p0.get('foto'):
        g = p0['foto'].rsplit('.', 1)[0] + '-1200.webp'
        img = 'filo/' + (g if (PUB / 'img' / 'filo' / g).exists() else p0['foto'])
    if en:
        _pagina_en(title, desc, path, body, graph, img=img, alt=[('it', '/filo/oggi/'), ('en', path), ('x-default', '/filo/oggi/')], switch='/filo/oggi/')
    else:
        _pagina(title, desc, path, body, graph, img=img)
    return [(path, p0['data'], img)]


# ---------------------------------------------------------------- Collegio cardinalizio
PARTICELLE = {'DO CARMO DA SILVA': 'do Carmo da Silva'}
PAPI_EN = {'Giovanni Paolo II': 'John Paul II', 'Benedetto XVI': 'Benedict XVI', 'Francesco': 'Francis', 'Leone XIV': 'Leo XIV'}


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


def collegio(puntate=None, lang='it'):
    en = lang == 'en'
    cfg = json.loads((ROOT / 'data' / 'collegio.json').read_text())
    car = json.loads((ROOT / 'data' / 'cardinali.json').read_text())
    oggi = datetime.date.today()
    agg = cfg['aggiornato']
    D = (lambda iso: data_en(iso)) if en else (lambda iso: data_it(iso))
    PA = (lambda k: cfg['paesi_en'][k]) if en else (lambda k: k)
    CO = (lambda k: cfg['continenti_en'][k]) if en else (lambda k: k)
    PP = (lambda k: PAPI_EN.get(k, k)) if en else (lambda k: k)
    BIO = (lambda u: u.replace('/salastampa/it/', '/salastampa/en/')) if en else (lambda u: u)
    # i cardinali morti dopo l'aggiornamento della Sala Stampa (data/cardinali.json, morti_2026) escono dal conto
    # «nome_collegio» serve quando il Bollettino usa un nome più breve di quello delle statistiche (Justin Rigali, Justin Francis Rigali)
    morti = {m.get('nome_collegio', m['nome']).lower(): m['data'] for m in car['morti_2026'] if m['data'] > agg}
    ignoti = set(morti) - {_nome_card(x).split(',')[0].lower() for x in cfg['cardinali']}
    if ignoti:
        raise SystemExit(f'Cardinali morti non trovati nel Collegio, controlla nome_collegio: {ignoti}')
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

    t_cont = ''.join(riga(CO(c), sum(1 for x in el if cont[x['paese']] == c), sum(1 for x in ne if cont[x['paese']] == c)) for c in ORD)
    papi = ['Giovanni Paolo II', 'Benedetto XVI', 'Francesco', 'Leone XIV']
    t_papi = ''.join(riga(PP(pp), sum(1 for x in el if x['creato_da'] == pp), sum(1 for x in ne if x['creato_da'] == pp))
                     for pp in papi if any(x['creato_da'] == pp for x in vivi))
    from collections import Counter
    cp = Counter(x['paese'] for x in el)
    cn = Counter(x['paese'] for x in vivi)
    paesi_el = sorted(cp, key=lambda k: (-cp[k], PA(k)))
    t_paesi = ''.join(riga(PA(k), cp[k], cn[k] - cp[k]) for k in paesi_el)
    solo_ne = sorted([k for k in cn if k not in cp], key=lambda k: (-cn[k], PA(k)))
    t_paesi += ''.join(riga(PA(k), 0, cn[k]) for k in solo_ne)
    tot = 'Total' if en else 'Totale'
    totale = lambda e, n: f'<tfoot><tr><th scope="row">{tot}</th><td>{e}</td><td>{n}</td><td>{e + n}</td></tr></tfoot>'
    testa = ('<thead><tr><th scope="col">{}</th><th scope="col">Electors</th><th scope="col">Non-electors</th><th scope="col">Total</th></tr></thead>' if en else
             '<thead><tr><th scope="col">{}</th><th scope="col">Elettori</th><th scope="col">Non elettori</th><th scope="col">Totale</th></tr></thead>')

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
    udg = ('https://www.vatican.va/content/john-paul-ii/en/apost_constitutions/documents/hf_jp-ii_apc_22021996_universi-dominici-gregis.html' if en else
           'https://www.vatican.va/content/john-paul-ii/it/apost_constitutions/documents/hf_jp-ii_apc_22021996_universi-dominici-gregis.html')
    for d, k, x in eventi:
        if k == 'ottanta':
            n -= 1
            nome = f'<a href="{html.escape(BIO(x["bio"]))}">{_esc(_nome_card(x))}</a> ({_esc(PA(x["paese"]))})'
            cosa = (f'Cardinal {nome} turns 80 and leaves the electors.' if en else
                    f'Il cardinale {nome} compie 80 anni ed esce dal gruppo degli elettori.')
        else:
            nn = len(x['nomi'])
            n += nn
            nomi = _elenco(x['nomi'], lang)
            num = {'sette': 'seven'}.get(x['numero'], x['numero']) if en else x['numero']
            cosa = (f'<a href="/filo/concistori/#{x["slug"]}" hreflang="it" lang="it">Consistory</a>: Pope Leo XIV creates {num} new cardinals, all under 80 ({html.escape(nomi)}).' if en else
                    f'<a href="/filo/concistori/#{x["slug"]}">Concistoro</a>: Leone XIV crea {num} nuovi cardinali, tutti con meno di 80 anni ({html.escape(nomi)}).')
            if n > 120 and supera is None:
                supera = (d, n)
        righe_ev += f'\n        <li><time class="mono" datetime="{d.isoformat()}">{D(d.isoformat())}</time> <span>{cosa} <span class="nota">{"Electors" if en else "Elettori"}: {n}</span></span></li>'
    prossimi = ''
    if righe_ev:
        if en:
            limite = (f' With the consistory of {data_en(supera[0].isoformat())} the electors rise to {supera[1]}, above the limit of 120 set by the Apostolic Constitution '
                      f'<a href="{udg}">Universi Dominici Gregis</a> (no. 33).') if supera else ''
            prossimi = (f'\n    <h2 class="viaggi-gruppo">What changes in the next twelve months</h2>'
                        f'\n    <p>The number of electors moves with birthdays and consistories. These are the dates already known, not counting any deaths or other appointments.{limite}</p>'
                        f'\n    <ol class="viaggio-puntate cambi">{righe_ev}\n    </ol>')
        else:
            limite = (f' Con il concistoro del {data_it(supera[0].isoformat())} gli elettori salgono a {supera[1]}, oltre il limite di 120 fissato dalla costituzione apostolica '
                      f'<a href="{udg}">Universi Dominici Gregis</a> (n. 33).') if supera else ''
            prossimi = (f'\n    <h2 class="viaggi-gruppo">Che cosa cambia nei prossimi dodici mesi</h2>'
                        f'\n    <p>Il conto degli elettori si muove con i compleanni e con i concistori. Ecco le date già note, senza contare eventuali decessi o altre nomine.{limite}</p>'
                        f'\n    <ol class="viaggio-puntate cambi">{righe_ev}\n    </ol>')

    def tab_card(lista, eta_al):
        rr = ''
        for x in sorted(lista, key=lambda x: (_cognome(x['cognome']).lower(), x['nome'])):
            eta = f'({_eta(x, eta_al)})' if en else f'({_eta(x, eta_al)} anni)'
            rr += (f'<tr><th scope="row"><a href="{html.escape(BIO(x["bio"]))}">{_esc(_nome_card(x))}</a></th><td>{_esc(PA(x["paese"]))}</td>'
                   f'<td><time datetime="{x["nascita"]}">{D(x["nascita"])}</time> <span class="eta">{eta}</span></td>'
                   f'<td>{html.escape(PP(x["creato_da"]))}, {x["concistoro"][:4]}</td></tr>')
        h = ('<th scope="col">Cardinal</th><th scope="col">Country</th><th scope="col">Born (age)</th><th scope="col">Created by</th>' if en else
             '<th scope="col">Cardinale</th><th scope="col">Paese</th><th scope="col">Nato il</th><th scope="col">Creato da</th>')
        return f'<div class="tab-scroll"><table class="tabella tab-card"><thead><tr>{h}</tr></thead><tbody>{rr}</tbody></table></div>'

    it_el, it_tot = sum(1 for x in el if x['paese'] == 'Italia'), sum(1 for x in vivi if x['paese'] == 'Italia')
    papa_max = max(papi, key=lambda pp: sum(1 for x in el if x['creato_da'] == pp))
    n_papa_max = sum(1 for x in el if x['creato_da'] == papa_max)
    leone_creati = sum(1 for x in vivi if x['creato_da'] == 'Leone XIV')
    oggi_s = D(oggi.isoformat())
    if en:
        nota_morti = (f' Since then {usciti} cardinals have died and are no longer counted.' if usciti > 1 else ' Since then one cardinal has died and is no longer counted.' if usciti else '')
        if giovani_ne:
            nota_morti += (' ' + _elenco([('Cardinal ' if len(giovani_ne) == 1 else '') + _nome_card(x) for x in giovani_ne], 'en')
                           + (' is' if len(giovani_ne) == 1 else ' are') + ' under 80 but listed among the non-electors in the Press Office statistics.')
        intro = (f'As of {oggi_s} the College of Cardinals has {len(vivi)} members. The electors, those who have not yet turned 80 and could enter a conclave, '
                 f'number {len(el)}. There are {len(ne)} non-electors.')
        intro2 = (f'{n_papa_max} of the electors were created by Pope {PP(papa_max)}. '
                  + ('Pope Leo XIV has not yet created any cardinals: his first consistory for the creation of new cardinals is announced for 22 February 2027. ' if leone_creati == 0 else '')
                  + f'Italy is the country with the most cardinals, {it_tot}, of whom {it_el} are electors.')
        fig = _figura_rif({'file': 'rif/collegio-cardinalizio', 'alt': 'Pope Leo XIV reads his homily at the altar, with the red skullcaps of the cardinals in the foreground',
                           'didascalia': 'Vatican, 8 January 2026: Pope Leo XIV celebrates Mass with the cardinals gathered for the extraordinary consistory.',
                           'credito': 'Vatican Media/SIR'}, lang='en')
        path, path_it = '/en/filo/college-of-cardinals/', '/filo/collegio-cardinalizio/'
        bric, bld = _briciole([('Home', '/en/'), (SERIE_EN, '/en/filo/'), ('College of Cardinals', None)], 'Breadcrumb')
        fonti = ''.join(f'<li><a href="{html.escape(u)}">{_esc(t)}</a></li>' for t, u in cfg['fonti_en'])
        body = f'''<div class="wrap">
  <main id="contenuto" class="pagina larga pagina-rif">
    {bric}
    <span class="label gold">{SERIE_EN} · updated {oggi_s}</span>
    <h1>The College of Cardinals <em>today</em></h1>
    {SEGNO}
    <p class="intro">{_esc(intro)}</p>
    <p class="intro">{_esc(intro2)}</p>
    <dl class="facts cifre"><div><dt class="label">Cardinals</dt><dd>{len(vivi)}</dd></div><div><dt class="label">Electors</dt><dd>{len(el)}</dd></div><div><dt class="label">Non-electors</dt><dd>{len(ne)}</dd></div><div><dt class="label">Countries</dt><dd>{len(cn)}</dd></div></dl>
    {fig}{prossimi}
    <h2 class="viaggi-gruppo">By continent</h2>
    <div class="tab-scroll"><table class="tabella">{testa.format("Continent")}<tbody>{t_cont}</tbody>{totale(len(el), len(ne))}</table></div>
    <h2 class="viaggi-gruppo">By the Pope who created them</h2>
    <div class="tab-scroll"><table class="tabella">{testa.format("Created by")}<tbody>{t_papi}</tbody>{totale(len(el), len(ne))}</table></div>
    <h2 class="viaggi-gruppo">The {len(el)} cardinal electors</h2>
    <p class="nota-prog">In alphabetical order. Ages as of {oggi_s}. Each name links to the official biography published by the Holy See Press Office.</p>
    {tab_card(el, oggi)}
    <details class="altri-card"><summary>The {len(ne)} non-elector cardinals</summary>
    {tab_card(ne, oggi)}
    </details>
    <details class="altri-card"><summary>Electors and non-electors by country ({len(cn)} countries)</summary>
    <div class="tab-scroll"><table class="tabella">{testa.format("Country")}<tbody>{t_paesi}</tbody>{totale(len(el), len(ne))}</table></div>
    </details>
    <h2 class="viaggi-gruppo">Who elects the Pope</h2>
    <p>Under John Paul II’s Apostolic Constitution Universi Dominici Gregis, the right to elect the Pope belongs to the cardinals who have not reached their 80th birthday before the day on which the Apostolic See becomes vacant. The same provision sets the maximum number of electors at 120.</p>
    <h2 class="viaggi-gruppo">The data</h2>
    <p>Names, dates of birth, countries and consistories of creation come from the Holy See Press Office statistics, updated on {data_en(agg)}.{nota_morti} The change from elector to non-elector is calculated from the date of birth each time the site is updated.</p>
    <div class="fonti"><span class="label">Sources</span><ul>{fonti}</ul></div>
    <p class="ultima-p"><a href="/en/filo/topics/consistory/">Instalments on consistories</a> · <a href="/en/filo/pope-leo-xiv-in-numbers/">Pope Leo XIV in numbers</a> · <a href="/en/filo/today/">Pope Leo XIV today</a> · <a href="/en/filo/">All instalments</a> · <a href="{path_it}" hreflang="it" lang="it">In Italian</a></p>
  </main>
</div>
'''
        title = f'How many cardinals are there today: {len(el)} electors and {len(ne)} non-electors'
        desc = taglia(f'The College of Cardinals as of {oggi_s}: {len(vivi)} cardinals, {len(el)} electors. Who turns 80, the consistory of 22 February 2027, the full list.', 158)
    else:
        nota_morti = (f' Rispetto a quei dati, {usciti} cardinali sono morti nel frattempo e non sono più contati.' if usciti > 1 else ' Rispetto a quei dati, un cardinale è morto nel frattempo e non è più contato.' if usciti else '')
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
    <p class="ultima-p"><a href="/filo/concistori/">I concistori di Leone XIV</a> · <a href="/filo/cardinali-morti-2026/">Cardinali morti nel 2026</a> · <a href="/filo/leone-xiv-in-numeri/">Leone XIV in numeri</a> · <a href="/filo/temi/concistoro/">Le puntate sul concistoro</a> · <a href="/filo/oggi/">Papa Leone XIV oggi</a> · <a href="/en/filo/college-of-cardinals/" hreflang="en" lang="en">In English</a></p>
  </main>
</div>
'''
        title = f'Quanti sono i cardinali oggi: {len(vivi)}, di cui {len(el)} elettori. In Italia {it_tot}'
        desc = taglia(f'Al {oggi_s} i cardinali sono {len(vivi)}, gli elettori {len(el)}. In Italia {it_tot} cardinali, di cui {it_el} elettori. L’elenco completo e il concistoro del 22 febbraio.', 158)
    graph = [{"@type": "WebPage", "@id": SITE + path, "url": SITE + path, "name": title, "inLanguage": lang, "dateModified": oggi.isoformat(),
              "isPartOf": {"@id": SITE + ("/en/filo/" if en else "/filo/")}, "author": {"@id": SITE + "/#riccardo-benotti"},
              "about": {"@type": "Organization", "name": "College of Cardinals" if en else "Collegio cardinalizio"},
              "mainEntity": {"@type": "Dataset", "name": "Cardinal electors and non-electors" if en else "Cardinali elettori e non elettori", "description": intro,
                             "creator": {"@type": "Person", "@id": SITE + "/#riccardo-benotti", "name": "Riccardo Benotti", "url": SITE + "/"}, "isBasedOn": (cfg['fonti_en'] if en else cfg['fonti'])[0][1],
                             "temporalCoverage": oggi.isoformat()}}, bld]
    if en:
        _pagina_en(title, desc, path, body, graph, img='rif/collegio-cardinalizio-1200.webp',
                   alt=[('it', path_it), ('en', path), ('x-default', path_it)], switch=path_it)
    else:
        _pagina(title, desc, path, body, graph, img='rif/collegio-cardinalizio-1200.webp')
    return [(path, oggi.isoformat(), 'rif/collegio-cardinalizio-1200.webp')]
