# Podcast «Leone, il filo della settimana»: pagina della serie, pagina di ogni puntata, feed RSS per Apple Podcasts e Spotify,
# riquadro in home. Dati in data/podcast.json; audio in public/audio/, copertine in public/img/podcast/.
# Eseguito da build.py (usa head, nav, footer, write, _briciole, SEGNO, SITE, typo, data_it).

import email.utils

PODCAST = json.loads((ROOT / 'data' / 'podcast.json').read_text()) if (ROOT / 'data' / 'podcast.json').exists() else None


def _durata_txt(s):
    m, s = divmod(int(s), 60)
    return f'{m} min {s:02d} s'


def _durata_iso(s):
    m, s = divmod(int(s), 60)
    return f'PT{m}M{s}S'


def _cop(serie, w, sizes):
    c = serie['copertina']
    return (f'<img src="/img/podcast/{c}-600.webp" srcset="/img/podcast/{c}-300.webp 300w, /img/podcast/{c}-600.webp 600w, /img/podcast/{c}-1200.webp 1200w" '
            f'sizes="{sizes}" width="{w}" height="{w}" alt="Copertina del podcast «{html.escape(serie["titolo"])}»" decoding="async">')


def _player(ep, cls='pod-player', ident=''):
    return (f'<audio class="{cls}"{ident} controls preload="none" src="/audio/{ep["audio"]}">'
            f'<a href="/audio/{ep["audio"]}">Scarica l’audio della puntata (MP3)</a></audio>')


# pulsante grande in cima alla pagina della puntata: avvia e mette in pausa il lettore (i browser non permettono l'avvio automatico)
ASCOLTA = ('<button class="pod-ascolta" type="button" aria-controls="pod-audio">'
           '<svg class="pod-ic-play" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l11-6.5z"/></svg>'
           '<svg class="pod-ic-pausa" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 5h3.6v14H7zM13.4 5H17v14h-3.6z"/></svg>'
           '<span class="pod-lab">Ascolta la puntata</span><span class="pod-dur">{{DUR}}</span></button>\n'
           '<script>document.addEventListener("DOMContentLoaded",function(){var b=document.querySelector(".pod-ascolta"),a=document.getElementById("pod-audio");if(!b||!a)return;'
           'function s(){var p=!a.paused;b.classList.toggle("in-corso",p);b.setAttribute("aria-pressed",String(p));'
           'b.querySelector(".pod-lab").textContent=p?"In ascolto":"Ascolta la puntata";}'
           'b.addEventListener("click",function(){if(a.paused){a.play();}else{a.pause();}});'
           'a.addEventListener("play",s);a.addEventListener("pause",s);a.addEventListener("ended",s);});</script>')


def _url_ep(ep):
    return f'/podcast/{ep["slug"]}/'


def podcast_box_home():
    """Riquadro in home, sotto il filo del giorno: l'ultima puntata del podcast con il lettore."""
    if not PODCAST or not PODCAST['puntate']:
        return ''
    s, ep = PODCAST, PODCAST['puntate'][0]
    u = _url_ep(ep)
    return (f'\n    <aside class="pod-home" aria-label="Il podcast">'
            f'<a class="pod-home-cop" href="{u}" tabindex="-1" aria-hidden="true">{_cop(s, 300, "(max-width: 760px) 6.5rem, 9.5rem")}</a>'
            f'<div class="pod-home-testo"><span class="label gold">Il podcast · puntata {ep["numero"]}</span>'
            f'<a class="pod-home-tit" href="{u}">{html.escape(ep["titolo"])}</a>'
            f'<p class="pod-home-serie">{html.escape(s["titolo"])} · {data_it(ep["data"])} · {round(ep["durata"] / 60)} minuti</p>'
            f'</div>{_player(ep)}'
            f'<p class="pod-home-link"><a href="{u}">Il testo e le fonti</a> · <a href="/podcast/">Tutte le puntate</a></p></aside>\n    ')


def podcast():
    if not PODCAST:
        return []
    s = PODCAST
    eps = s['puntate']
    urls = []
    serie_ld = {"@type": "PodcastSeries", "@id": SITE + "/podcast/#serie", "name": s['titolo'], "description": s['descrizione'],
                "url": SITE + "/podcast/", "inLanguage": "it", "image": f"{SITE}/img/podcast/{s['copertina']}-1400.jpg",
                "webFeed": SITE + "/podcast/feed.xml", "author": {"@id": SITE + "/#riccardo-benotti"}}

    # pagine delle puntate
    for i, ep in enumerate(eps):
        u = _url_ep(ep)
        testo = ''
        for blocco in ep['testo']:
            if blocco[0] == 'p':
                testo += f'\n      <p>{html.escape(typo(blocco[1]), quote=False)}</p>'
            else:
                lg = f' lang="{blocco[3]}"' if len(blocco) > 3 and blocco[3] != 'it' else ''
                testo += (f'\n      <blockquote class="pod-inserto"><p{lg}>«{html.escape(blocco[1], quote=False)}»</p>'
                          f'<p class="pod-fonte">{html.escape(typo(blocco[2]), quote=False)}</p></blockquote>')
        fonti = ''.join(f'\n        <li><a href="{html.escape(fu)}">{html.escape(ft)}</a></li>' for ft, fu in ep['fonti'])
        fili = json.loads((ROOT / 'data' / 'filo.json').read_text())
        tit_f = {p['data']: unb(p['titolo']) for p in fili}
        filo_l = ''.join(f'\n        <li><time class="mono" datetime="{d}">{data_it(d)}</time> <a href="/filo/{d}/">{html.escape(typo(tit_f[d]), quote=False)}</a></li>'
                         for d in ep.get('filo', []) if d in tit_f)
        bric, bld = _briciole([('Home', '/'), ('Podcast', '/podcast/'), (ep['titolo'], None)])
        vic = ''
        if len(eps) > 1:
            prec = eps[i + 1] if i + 1 < len(eps) else None
            succ = eps[i - 1] if i > 0 else None
            vic = ('\n    <nav class="vicine" aria-label="Puntate vicine">'
                   + (f'<a href="{_url_ep(prec)}"><span class="label">Puntata precedente</span>{html.escape(prec["titolo"])}</a>' if prec else '<span></span>')
                   + (f'<a href="{_url_ep(succ)}" style="text-align:right"><span class="label">Puntata successiva</span>{html.escape(succ["titolo"])}</a>' if succ else '')
                   + '</nav>')
        body = f'''<div class="wrap">
  <main id="contenuto" class="pagina pagina-pod">
    {bric}
    <span class="label gold">{html.escape(s["titolo"])} · puntata {ep["numero"]}</span>
    <h1>{html.escape(ep["titolo"])}</h1>
    {SEGNO}
    {ASCOLTA.replace("{{DUR}}", f"{round(ep['durata'] / 60)} minuti")}
    <div class="pod-testa">
      <figure class="pod-cop">{_cop(s, 600, "(max-width: 760px) 9rem, 13rem")}</figure>
      <div class="pod-testa-t">
        <p class="pod-meta"><time datetime="{ep["data"]}">{data_it(ep["data"])}</time> · {_durata_txt(ep["durata"])} · la settimana {html.escape(ep["settimana"])}</p>
        <p class="intro">{html.escape(typo(ep["sommario"]), quote=False)}</p>
      </div>
    </div>
    {_player(ep, "pod-player pod-player-grande", ' id="pod-audio"')}
    <p class="pod-scarica"><a href="/audio/{ep["audio"]}" download>Scarica l’MP3</a> · <a href="/podcast/feed.xml">Feed RSS del podcast</a></p>
    <section class="pod-testo" aria-labelledby="pod-testo-t">
      <h2 id="pod-testo-t" class="label">Il testo della puntata</h2>{testo}
    </section>
    <div class="fonti">
      <span class="label">Le fonti</span>
      <ul>{fonti}
      </ul>
    </div>
    <div class="fonti pod-filo">
      <span class="label">Nel filo del giorno</span>
      <ul class="viaggio-puntate">{filo_l}
      </ul>
    </div>
    <p class="pod-crediti">{html.escape(typo(ep["crediti"]), quote=False)}</p>{vic}
    <p class="ultima-p"><a href="/podcast/">Tutte le puntate del podcast</a> · <a href="/filo/">Leone, il filo del giorno</a></p>
  </main>
</div>
'''
        ld = {"@context": "https://schema.org", "@graph": [
            {"@type": "PodcastEpisode", "@id": SITE + u + "#puntata", "url": SITE + u, "name": ep['titolo'], "episodeNumber": ep['numero'],
             "description": ep['sommario'], "datePublished": ep['pubblicato'], "inLanguage": "it", "timeRequired": _durata_iso(ep['durata']),
             "image": f"{SITE}/img/podcast/{s['copertina']}-1400.jpg",
             "associatedMedia": {"@type": "MediaObject", "contentUrl": f"{SITE}/audio/{ep['audio']}", "encodingFormat": "audio/mpeg",
                                 "duration": _durata_iso(ep['durata']), "contentSize": str(ep['byte'])},
             "author": {"@id": SITE + "/#riccardo-benotti"}, "partOfSeries": serie_ld,
             "mentions": [LEONE_LD]},
            {**bld}]}
        title = f'{ep["titolo"]} | {s["titolo"]}, il podcast di Riccardo Benotti'
        desc = taglia(f'Puntata {ep["numero"]} del podcast sulla settimana di papa Leone XIV. {ep["sommario"]}', 158)
        extra = (f'<link rel="alternate" type="application/rss+xml" title="{html.escape(s["titolo"])}" href="{SITE}/podcast/feed.xml">\n'
                 f'<meta property="og:audio" content="{SITE}/audio/{ep["audio"]}">\n<meta property="og:audio:type" content="audio/mpeg">\n')
        page = head('it', title, desc, u, og_type='article', jsonld=ld, extra=extra)
        page = (page.replace(f'{SITE}/img/og-2.jpg', f'{SITE}/img/podcast/{s["copertina"]}-1400.jpg')
                    .replace('<meta property="og:image:width" content="1200">', '<meta property="og:image:width" content="1400">')
                    .replace('<meta property="og:image:height" content="630">', '<meta property="og:image:height" content="1400">'))
        write(u, page + nav('it', False, '/en/') + body + footer('it') + '</body>\n</html>\n')
        urls.append((u, ep['data'], f'podcast/{s["copertina"]}-1400.jpg'))

    # pagina della serie
    lista = ''
    for ep in eps:
        u = _url_ep(ep)
        lista += (f'\n      <li class="pod-ep"><p class="data"><span class="label">Puntata {ep["numero"]}</span> · <time datetime="{ep["data"]}">{data_it(ep["data"])}</time> · {_durata_txt(ep["durata"])}</p>'
                  f'<h2><a href="{u}">{html.escape(ep["titolo"])}</a></h2><p>{html.escape(typo(ep["sommario"]), quote=False)}</p>{_player(ep)}</li>')
    bric, bld = _briciole([('Home', '/'), ('Podcast', None)])
    body = f'''<div class="wrap">
  <main id="contenuto" class="pagina pagina-pod">
    {bric}
    <span class="label gold">Il podcast</span>
    <h1>Leone, <em>il filo della settimana</em></h1>
    {SEGNO}
    <div class="pod-testa">
      <figure class="pod-cop">{_cop(s, 600, "(max-width: 760px) 9rem, 13rem")}</figure>
      <div class="pod-testa-t">
        <p class="intro">{html.escape(typo(s["descrizione"]), quote=False)}</p>
        <p class="pod-scarica"><a href="/podcast/feed.xml">Feed RSS</a> per ascoltarlo con qualsiasi app di podcast</p>
      </div>
    </div>
    <ol class="pod-lista" reversed>{lista}
    </ol>
    <p class="ultima-p">Ogni giorno, per iscritto: <a href="/filo/">Leone, il filo del giorno</a> · <a href="/filo/mese/">Il filo del mese</a></p>
  </main>
</div>
'''
    ld = {"@context": "https://schema.org", "@graph": [{**serie_ld, "hasPart": [{"@id": SITE + _url_ep(e) + "#puntata"} for e in eps]}, {**bld}]}
    title = f'{s["titolo"]}, il podcast di Riccardo Benotti su papa Leone XIV'
    desc = taglia(s['descrizione'], 158)
    extra = f'<link rel="alternate" type="application/rss+xml" title="{html.escape(s["titolo"])}" href="{SITE}/podcast/feed.xml">\n'
    page = head('it', title, desc, '/podcast/', jsonld=ld, extra=extra)
    page = (page.replace(f'{SITE}/img/og-2.jpg', f'{SITE}/img/podcast/{s["copertina"]}-1400.jpg')
                .replace('<meta property="og:image:width" content="1200">', '<meta property="og:image:width" content="1400">')
                .replace('<meta property="og:image:height" content="630">', '<meta property="og:image:height" content="1400">'))
    write('/podcast/', page + nav('it', False, '/en/') + body + footer('it') + '</body>\n</html>\n')
    urls.append(('/podcast/', eps[0]['data'], f'podcast/{s["copertina"]}-1400.jpg'))

    # feed RSS con i tag di Apple Podcasts (validi anche per Spotify e le altre app)
    def x(t):
        return html.escape(t, quote=False)
    items = ''
    for ep in eps:
        dt = datetime.datetime.fromisoformat(ep['pubblicato'])
        u = SITE + _url_ep(ep)
        items += f'''
  <item>
   <title>{x(ep["titolo"])}</title>
   <itunes:title>{x(ep["titolo"])}</itunes:title>
   <itunes:episode>{ep["numero"]}</itunes:episode>
   <itunes:episodeType>full</itunes:episodeType>
   <link>{u}</link>
   <guid isPermaLink="false">riccardobenotti.it/podcast/{ep["slug"]}</guid>
   <pubDate>{email.utils.format_datetime(dt)}</pubDate>
   <description>{x(typo(ep["sommario"]) + " " + typo(ep["crediti"]) + " Testo e fonti: " + u)}</description>
   <itunes:summary>{x(typo(ep["sommario"]))}</itunes:summary>
   <enclosure url="{SITE}/audio/{ep["audio"]}" length="{ep["byte"]}" type="audio/mpeg"/>
   <itunes:duration>{ep["durata"]}</itunes:duration>
   <itunes:image href="{SITE}/img/podcast/{s["copertina"]}-3000.jpg"/>
   <itunes:explicit>false</itunes:explicit>
  </item>'''
    feed = f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd" xmlns:atom="http://www.w3.org/2005/Atom" xmlns:podcast="https://podcastindex.org/namespace/1.0">
 <channel>
  <title>{x(s["titolo"])}</title>
  <link>{SITE}/podcast/</link>
  <atom:link href="{SITE}/podcast/feed.xml" rel="self" type="application/rss+xml"/>
  <language>it</language>
  <copyright>© {eps[0]["data"][:4]} Riccardo Benotti</copyright>
  <description>{x(s["descrizione"])}</description>
  <itunes:subtitle>{x(s["sottotitolo"])}</itunes:subtitle>
  <itunes:summary>{x(s["descrizione"])}</itunes:summary>
  <itunes:author>Riccardo Benotti</itunes:author>
  <itunes:owner><itunes:name>Riccardo Benotti</itunes:name><itunes:email>info@riccardobenotti.it</itunes:email></itunes:owner>
  <itunes:image href="{SITE}/img/podcast/{s["copertina"]}-3000.jpg"/>
  <image><url>{SITE}/img/podcast/{s["copertina"]}-1400.jpg</url><title>{x(s["titolo"])}</title><link>{SITE}/podcast/</link></image>
  <itunes:category text="Religion &amp; Spirituality"><itunes:category text="Christianity"/></itunes:category>
  <itunes:category text="News"><itunes:category text="News Commentary"/></itunes:category>
  <itunes:explicit>false</itunes:explicit>
  <itunes:type>episodic</itunes:type>
  <podcast:locked>yes</podcast:locked>
  <lastBuildDate>{email.utils.format_datetime(datetime.datetime.fromisoformat(eps[0]["pubblicato"]))}</lastBuildDate>{items}
 </channel>
</rss>
'''
    write('/podcast/feed.xml', feed)
    return urls
