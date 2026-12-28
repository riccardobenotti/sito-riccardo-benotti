# Podcast «Leone, il filo della settimana»: pagina della serie, pagina di ogni puntata, feed RSS per Apple Podcasts e Spotify,
# riquadro in home. Dati in data/podcast.json; audio in public/audio/, copertine in public/img/podcast/.
# Eseguito da build.py (usa head, nav, footer, write, _briciole, SEGNO, SITE, typo, data_it).

import email.utils

PODCAST = json.loads((ROOT / 'data' / 'podcast.json').read_text()) if (ROOT / 'data' / 'podcast.json').exists() else None
PODCAST_RSS = json.loads((ROOT / 'data' / 'podcast_rss.json').read_text()) if PODCAST else {}


# Icona nera ufficiale di Spotify, servita dal sito senza incorporare un lettore esterno.
_SPOTIFY_BASE = '''<style>
.pod-spotify { display:inline-flex; align-items:center; justify-content:center; gap:0.75rem;
  min-height:3rem; max-width:100%; padding:0.75rem 1.25rem; border-radius:999px;
  background:#1ed760; color:#000; font:700 0.96rem/1.3 var(--body); text-decoration:none; text-align:center; }
.pod-spotify img { width:1.55rem; height:auto; flex:none; }
.pod-spotify:hover { background:#3be477; color:#000; }
.pod-spotify:focus-visible { outline:3px solid var(--link); outline-offset:4px; }
'''
CSS_SPOTIFY = _SPOTIFY_BASE + '''.pod-testa .pod-spotify { margin-bottom:0.65rem; }
.pod-piattaforma { grid-area:cop; display:flex; flex-direction:column; gap:1.1rem; }
@media (max-width:760px) {
  .pod-piattaforma { display:contents; }
  .pod-testata { grid-template-areas:'cop tit' 'spotify spotify' 'intro intro' 'dati dati'; }
  .pod-piattaforma .pod-spotify { grid-area:spotify; margin-top:1.2rem; justify-self:start; }
}
@media (max-width:480px) {
  .pod-spotify { width:100%; }
}
</style>
'''


CSS_SPOTIFY_HOME = _SPOTIFY_BASE + '''.pod-home .pod-spotify {
  grid-column:1 / -1; align-self:flex-start; justify-self:start; margin-top:1rem;
}
.pod-home .pod-spotify:focus-visible { outline-color:#f2d27a; }
@media (min-width:761px) and (max-width:1159px) {
  .sett-due.sett-modulo .pod-home { grid-template-columns:18rem minmax(0, 1fr); }
  .pod-home-corpo { justify-content:center; }
}
@media (min-width:761px) {
  .sett-due .pod-home-cop { align-self:center; }
  .sett-due .pod-home-cop img { min-height:0; height:auto; }
}
@media (min-width:1160px) {
  .sett-due .pod-home-cop { align-self:stretch; }
  .sett-due .pod-home-cop img { height:100%; object-position:left center; }
}
@media (max-width:480px) { .pod-home .pod-spotify { width:100%; } }
</style>
'''

CSS_SPOTIFY_LISTA = '''<style>
.pod-ep .pod-ep-l { display:flex; align-items:center; flex-wrap:wrap; gap:0.8rem 1.4rem; }
.pod-ep-l a.pod-spotify { color:#000; font-weight:700; }
</style>
'''


STATISTICHE_PODCAST = '<script>\n' + (SRC / 'podcast-statistiche.js').read_text() + '</script>'


def _dati_podcast(ep):
    numero = f"{int(ep['numero']):02d}" if ep else 'serie'
    titolo = html.escape(ep['titolo'], quote=True) if ep else 'Serie'
    return f'data-podcast="{numero}" data-puntata="{titolo}"'


def _spotify(meta, titolo, tipo, ep=None):
    # L'ID di puntata viene assegnato dopo l'importazione. Mai mandare alla puntata sbagliata.
    ident = meta.get('spotify_id')
    if not ident:
        return ''
    if not re.fullmatch(r'[A-Za-z0-9]{22}', ident):
        raise ValueError(f'ID Spotify non valido per {titolo}')
    return (f'<a class="pod-spotify" href="https://open.spotify.com/{tipo}/{ident}" '
            f'{_dati_podcast(ep)} aria-label="Ascolta su Spotify «{html.escape(titolo)}»">'
            '<img src="/img/podcast/spotify.svg" width="26" height="25" alt="">'
            'Ascolta su Spotify</a>')


def _spotify_puntata(ep):
    meta = PODCAST_RSS['puntate'].get(ep['slug'], {})
    return _spotify(meta, ep['titolo'], 'episode', ep)


def _durata_txt(s):
    m, s = divmod(int(s), 60)
    return f'{m} min {s:02d} s'


def _durata_iso(s):
    m, s = divmod(int(s), 60)
    return f'PT{m}M{s}S'


def _cop_ep(serie, ep):
    """Copertina della puntata, se c'è (campo «copertina»); altrimenti quella della serie."""
    return ep.get('copertina') or serie['copertina']


def _cop(serie, w, sizes, ep=None):
    c = _cop_ep(serie, ep or {})
    alt = f'Copertina della puntata «{ep["titolo"]}»' if ep and ep.get('copertina') else f'Copertina del podcast «{serie["titolo"]}»'
    return (f'<img src="/img/podcast/{c}-600.webp" srcset="/img/podcast/{c}-300.webp 300w, /img/podcast/{c}-600.webp 600w, /img/podcast/{c}-1200.webp 1200w" '
            f'sizes="{sizes}" width="{w}" height="{w}" alt="{html.escape(alt)}" decoding="async">')


def _player(ep, cls='pod-player', ident=''):
    return (f'<audio class="{cls}"{ident} controls preload="none" src="/audio/{ep["audio"]}" {_dati_podcast(ep)}>'
            f'<a href="/audio/{ep["audio"]}">Scarica l’audio della puntata (MP3)</a></audio>')


def _mmss(t):
    return f'{int(t) // 60}:{int(t) % 60:02d}'


def _crediti_txt(ep):
    c = ep['crediti']
    return c if isinstance(c, str) else ' '.join(f'{k}: {v}.' for k, v in c)


# lettore della pagina della puntata: senza JavaScript resta il lettore del browser; con JavaScript compare il lettore
# del sito, con pulsante grande, barra di avanzamento e capitoli (che seguono i titoletti del testo)
LETTORE_JS = ('<script>document.addEventListener("DOMContentLoaded",function(){'
    'var a=document.getElementById("pod-audio"),L=document.querySelector(".pod-lettore");if(!a||!L)return;'
    'var u=L.querySelector(".pod-ui"),b=L.querySelector(".pod-play"),r=L.querySelector(".pod-barra"),o=L.querySelector(".pod-ora"),D=+L.dataset.durata;'
    'a.removeAttribute("controls");a.hidden=true;u.hidden=false;'
    'var cap=[].slice.call(L.querySelectorAll(".pod-cap button")),tit=[].slice.call(document.querySelectorAll(".pod-sez"));'
    'function f(s){s=Math.max(0,Math.floor(s));return Math.floor(s/60)+":"+("0"+s%60).slice(-2);}'
    'function st(){var p=!a.paused;L.classList.toggle("in-corso",p);b.setAttribute("aria-label",p?"Metti in pausa":"Ascolta la puntata");'
    'L.querySelector(".pod-lab").textContent=p?"In ascolto":"Ascolta";}'
    'function ag(){var c=a.currentTime||0;r.value=c;o.textContent=f(c);r.setAttribute("aria-valuetext",f(c)+" di "+f(D));'
    'r.style.setProperty("--p",Math.min(100,c/D*100)+"%");var i=-1;cap.forEach(function(x,k){if(+x.dataset.t<=c+0.3)i=k;});'
    'var on=c>0||!a.paused;cap.forEach(function(x,k){if(on&&k===i)x.setAttribute("aria-current","true");else x.removeAttribute("aria-current");});'
    'tit.forEach(function(x,k){x.classList.toggle("in-ascolto",on&&k===i);});}'
    'b.addEventListener("click",function(){if(a.paused)a.play();else a.pause();});'
    'r.addEventListener("input",function(){a.currentTime=+r.value;ag();});'
    'function va(t){if(a.readyState>0){a.currentTime=t;}else{a.addEventListener("loadedmetadata",function(){a.currentTime=t;},{once:true});}a.play();ag();}'
    '[].forEach.call(document.querySelectorAll("button[data-t]"),function(x){x.addEventListener("click",function(){va(+x.dataset.t);});});'
    'a.addEventListener("timeupdate",ag);["play","pause","ended"].forEach(function(e){a.addEventListener(e,function(){st();ag();});});'
    '});</script>')


def _lettore(ep):
    """Lettore grande della pagina della puntata, sulla fascia scura del sito."""
    d = ep['durata']
    au = ep['audio']
    capi = [b for b in ep['testo'] if b[0] == 'h']
    lista = ''.join(f'<li><button type="button" data-t="{t}"><span class="pod-cap-t">{_mmss(t)}</span> {html.escape(n)}</button></li>' for _, n, t in capi)
    return (f'<section class="pod-lettore" data-durata="{d}" aria-label="Ascolta la puntata">\n'
            f'      <audio id="pod-audio" controls preload="metadata" src="/audio/{au}" {_dati_podcast(ep)}><a href="/audio/{au}">Scarica l’audio della puntata (MP3)</a></audio>\n'
            f'      <div class="pod-ui" hidden>\n'
            f'        <div class="pod-riga">\n'
            f'          <button class="pod-play" type="button" aria-label="Ascolta la puntata">'
            f'<svg class="pod-ic-play" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l11-6.5z"/></svg>'
            f'<svg class="pod-ic-pausa" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 5h3.6v14H7zM13.4 5H17v14h-3.6z"/></svg></button>\n'
            f'          <div class="pod-corsa">\n'
            f'            <p class="pod-lab-riga"><span class="pod-lab">Ascolta</span><span class="pod-dur-tot">{_durata_txt(d)}</span></p>\n'
            f'            <input class="pod-barra" type="range" min="0" max="{d}" step="1" value="0" aria-label="Avanzamento della puntata">\n'
            f'            <p class="pod-tempi"><span class="pod-ora">0:00</span><span>{_mmss(d)}</span></p>\n'
            f'          </div>\n'
            f'        </div>\n'
            f'        <ol class="pod-cap" aria-label="Capitoli">{lista}</ol>\n'
            f'      </div>\n'
            f'      <p class="pod-scarica"><a href="/audio/{au}" download>Scarica l’MP3</a><a href="/podcast/feed.xml">Feed RSS del podcast</a></p>\n'
            f'    </section>\n    {LETTORE_JS}{STATISTICHE_PODCAST}')


def _url_ep(ep):
    return f'/podcast/{ep["slug"]}/'


CUFFIE = ('<svg class="pod-cuffie" viewBox="0 0 24 24" aria-hidden="true"><path d="M3.5 15v-3a8.5 8.5 0 0 1 17 0v3"/>'
          '<rect x="2.5" y="14" width="4.5" height="7" rx="1.6"/><rect x="17" y="14" width="4.5" height="7" rx="1.6"/></svg>')

MINI_JS = ('<script>document.addEventListener("DOMContentLoaded",function(){'
    'var T=[].slice.call(document.querySelectorAll(".pod-mini"));T.forEach(function(M){var a=M.querySelector("audio"),u=M.querySelector(".pod-mini-ui"),'
    'b=M.querySelector(".pod-mini-play"),r=M.querySelector(".pod-barra"),o=M.querySelector(".pod-ora"),D=+M.dataset.durata;'
    'a.removeAttribute("controls");a.hidden=true;u.hidden=false;'
    'function f(s){s=Math.max(0,Math.floor(s));return Math.floor(s/60)+":"+("0"+s%60).slice(-2);}'
    'function ag(){var c=a.currentTime||0;r.value=c;o.textContent=f(c);r.setAttribute("aria-valuetext",f(c)+" di "+f(D));r.style.setProperty("--p",Math.min(100,c/D*100)+"%");}'
    'function st(){var p=!a.paused;M.classList.toggle("in-corso",p);b.setAttribute("aria-label",p?"Metti in pausa":"Ascolta la puntata");'
    'M.querySelector(".pod-mini-lab").textContent=p?"In ascolto":"Ascolta";}'
    'b.addEventListener("click",function(){if(a.paused){T.forEach(function(x){if(x!==M)x.querySelector("audio").pause();});a.play();}else a.pause();});'
    'r.addEventListener("input",function(){if(a.readyState>0){a.currentTime=+r.value;}else{var t=+r.value;a.addEventListener("loadedmetadata",function(){a.currentTime=t;},{once:true});a.load();}ag();});'
    'a.addEventListener("timeupdate",ag);["play","pause","ended"].forEach(function(e){a.addEventListener(e,st);});'
    '});});</script>')


def _mini(ep):
    """Lettore compatto: riquadro in home ed elenco delle puntate."""
    d = ep['durata']
    return (f'<div class="pod-mini" data-durata="{d}">'
            f'<audio controls preload="none" src="/audio/{ep["audio"]}" {_dati_podcast(ep)}><a href="/audio/{ep["audio"]}">Scarica l’audio della puntata (MP3)</a></audio>'
            f'<div class="pod-mini-ui" hidden>'
            f'<button class="pod-mini-play" type="button" aria-label="Ascolta la puntata">'
            f'<svg class="pod-ic-play" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l11-6.5z"/></svg>'
            f'<svg class="pod-ic-pausa" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 5h3.6v14H7zM13.4 5H17v14h-3.6z"/></svg>'
            f'<span class="pod-mini-lab">Ascolta</span></button>'
            f'<div class="pod-mini-corsa"><input class="pod-barra" type="range" min="0" max="{d}" step="1" value="0" aria-label="Avanzamento della puntata">'
            f'<p class="pod-tempi"><span class="pod-ora">0:00</span><span>{_mmss(d)}</span></p></div>'
            f'</div></div>')


def podcast_box_home():
    """Riquadro in home, sotto il filo del giorno: l'ultima puntata del podcast, con un lettore compatto."""
    if not PODCAST or not PODCAST['puntate']:
        return ''
    s, ep = PODCAST, PODCAST['puntate'][0]
    u = _url_ep(ep)
    d = ep['durata']
    return (f'\n    <aside class="pod-home" aria-labelledby="pod-home-t">'
            f'<a class="pod-home-cop" href="{u}" tabindex="-1" aria-hidden="true">{_cop(s, 600, "(max-width: 600px) 42vw, (max-width: 760px) 17rem, (max-width: 1159px) 18rem, 21rem", ep)}</a>'
            f'<div class="pod-home-corpo">'
            f'<p class="pod-home-testa">{CUFFIE}<span class="pod-home-nome">Il podcast</span><span class="pod-home-serie">{html.escape(s["titolo"])}</span></p>'
            f'<h3 class="pod-home-tit" id="pod-home-t"><a href="{u}">{html.escape(ep["titolo"])}</a></h3>'
            f'<p class="pod-home-info">Puntata {ep["numero"]}, <span>{data_it(ep["data"])}</span></p>'
            f'{_mini(ep)}{_spotify_puntata(ep)}'
            f'<p class="pod-home-link"><a href="{u}">Il testo e le fonti</a><a href="/podcast/">Tutte le puntate</a></p>'
            f'</div></aside>{MINI_JS}{STATISTICHE_PODCAST}\n    ')


def podcast():
    if not PODCAST:
        return []
    s = PODCAST
    rss = PODCAST_RSS
    eps = s['puntate']
    urls = []
    serie_ld = {"@type": "PodcastSeries", "@id": SITE + "/podcast/#serie", "name": s['titolo'], "description": s['descrizione'],
                "url": SITE + "/podcast/", "inLanguage": "it", "image": f"{SITE}/img/podcast/{s['copertina']}-1400.jpg",
                "webFeed": SITE + "/podcast/feed.xml", "author": {"@id": SITE + "/#riccardo-benotti"}}
    if rss.get('spotify_id'):
        serie_ld["sameAs"] = "https://open.spotify.com/show/" + rss['spotify_id']

    # pagine delle puntate
    for i, ep in enumerate(eps):
        u = _url_ep(ep)
        spotify = _spotify_puntata(ep)
        testo = ''
        for blocco in ep['testo']:
            if blocco[0] == 'h':
                testo += (f'\n      <h3 class="pod-sez"><button type="button" data-t="{blocco[2]}" aria-label="Ascolta da {_mmss(blocco[2])}">'
                          f'{_mmss(blocco[2])}</button> {html.escape(blocco[1])}</h3>')
            elif blocco[0] == 'p':
                testo += f'\n      <p>{html.escape(typo(blocco[1]), quote=False)}</p>'
            else:
                lg = f' lang="{blocco[3]}"' if len(blocco) > 3 and blocco[3] != 'it' else ''
                testo += (f'\n      <blockquote class="pod-inserto"><p{lg}>«{html.escape(blocco[1], quote=False)}»</p>'
                          f'<p class="pod-fonte">{html.escape(typo(blocco[2]), quote=False)}</p></blockquote>')
        crediti = ''.join(f'<div><dt>{html.escape(k)}</dt><dd>{html.escape(typo(v), quote=False)}</dd></div>' for k, v in ep['crediti'])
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
  <main id="contenuto" class="pagina pagina-pod pagina-ep">
    {bric}
    <header class="pod-testata">
      <div class="pod-piattaforma">
        <figure class="pod-cop">{_cop(s, 600, "(max-width: 760px) 7.5rem, 15rem", ep)}</figure>
        {spotify}
      </div>
      <div class="pod-tit">
        <span class="label gold"><a href="/podcast/">{html.escape(s["titolo"])}</a> · puntata {ep["numero"]}</span>
        <h1>{html.escape(ep["titolo"])}</h1>
        {SEGNO}
      </div>
      <p class="intro">{html.escape(typo(ep["sommario"]), quote=False)}</p>
      <dl class="pod-dati">
        <div><dt>Uscita</dt><dd><time datetime="{ep["data"]}">{data_it(ep["data"])}</time></dd></div>
        <div><dt>Durata</dt><dd>{_durata_txt(ep["durata"])}</dd></div>
        <div><dt>La settimana</dt><dd>{html.escape(ep["settimana"])}</dd></div>
      </dl>
    </header>
    {_lettore(ep)}
    <section class="pod-testo" aria-labelledby="pod-testo-t">
      <h2 id="pod-testo-t">Il testo della puntata</h2>{testo}
    </section>
    <div class="pod-piede">
      <div class="fonti">
        <h2 class="label">Le fonti</h2>
        <ul>{fonti}
        </ul>
      </div>
      <div class="fonti pod-filo">
        <h2 class="label">Nel filo del giorno</h2>
        <ul class="viaggio-puntate">{filo_l}
        </ul>
      </div>
      <div class="fonti pod-crediti">
        <h2 class="label">Crediti</h2>
        <dl>{crediti}</dl>
      </div>
    </div>{vic}
    <p class="ultima-p"><a href="/podcast/">Tutte le puntate del podcast</a> · <a href="/filo/">Leone, il filo del giorno</a></p>
  </main>
</div>
'''
        ld = {"@context": "https://schema.org", "@graph": [
            {"@type": "PodcastEpisode", "@id": SITE + u + "#puntata", "url": SITE + u, "name": ep['titolo'], "episodeNumber": ep['numero'],
             "description": ep['sommario'], "datePublished": ep['pubblicato'], "inLanguage": "it", "timeRequired": _durata_iso(ep['durata']),
             "image": f"{SITE}/img/podcast/{_cop_ep(s, ep)}-1400.jpg",
             "associatedMedia": {"@type": "MediaObject", "contentUrl": f"{SITE}/audio/{ep['audio']}", "encodingFormat": "audio/mpeg",
                                 "duration": _durata_iso(ep['durata']), "contentSize": str(ep['byte'])},
             "author": {"@id": SITE + "/#riccardo-benotti"}, "partOfSeries": serie_ld,
             "mentions": [LEONE_LD]},
            {**bld}]}
        su_spotify = rss['puntate'].get(ep['slug'], {}).get('spotify_id')
        if su_spotify:
            ld["@graph"][0]["sameAs"] = "https://open.spotify.com/episode/" + su_spotify
        title = f'{ep["titolo"]} | {s["titolo"]}, il podcast di Riccardo Benotti'
        desc = taglia(f'Puntata {ep["numero"]} del podcast sulla settimana di papa Leone XIV. {ep["sommario"]}', 158)
        extra = (f'<link rel="alternate" type="application/rss+xml" title="{html.escape(s["titolo"])}" href="{SITE}/podcast/feed.xml">\n'
                 f'<meta property="og:audio" content="{SITE}/audio/{ep["audio"]}">\n<meta property="og:audio:type" content="audio/mpeg">\n')
        page = head('it', title, desc, u, og_type='article', jsonld=ld, extra=extra + CSS_SPOTIFY)
        page = (page.replace(f'{SITE}/img/og-2.jpg', f'{SITE}/img/podcast/{_cop_ep(s, ep)}-1400.jpg')
                    .replace('<meta property="og:image:width" content="1200">', '<meta property="og:image:width" content="1400">')
                    .replace('<meta property="og:image:height" content="630">', '<meta property="og:image:height" content="1400">'))
        write(u, page + nav('it', False, '/en/') + body + footer('it') + '</body>\n</html>\n')
        urls.append((u, ep['data'], f'podcast/{_cop_ep(s, ep)}-1400.jpg'))

    # pagina della serie
    lista = ''
    for ep in eps:
        u = _url_ep(ep)
        lista += (f'\n      <li class="pod-ep"><a class="pod-ep-cop" href="{u}" tabindex="-1" aria-hidden="true">{_cop(s, 600, "(max-width: 760px) 5.5rem, 10rem", ep)}</a><div class="pod-ep-t"><p class="pod-ep-n">Puntata {ep["numero"]}</p>'
                  f'<h2><a href="{u}">{html.escape(ep["titolo"])}</a></h2>'
                  f'<p class="pod-ep-d"><time datetime="{ep["data"]}">{data_it(ep["data"])}</time><span>{_durata_txt(ep["durata"])}</span></p></div>'
                  f'<div class="pod-ep-c"><p>{html.escape(typo(ep["sommario"]), quote=False)}</p>{_mini(ep)}'
                  f'<p class="pod-ep-l">{_spotify_puntata(ep)}<a href="{u}">Il testo e le fonti</a></p></div></li>')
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
        {_spotify(rss, s["titolo"], "show")}
        <p class="pod-scarica"><a href="/podcast/feed.xml">Feed RSS</a> per ascoltarlo con qualsiasi app di podcast</p>
      </div>
    </div>
    <ol class="pod-lista" reversed>{lista}
    </ol>{MINI_JS}{STATISTICHE_PODCAST}
    <section class="pod-leggi" aria-labelledby="pod-leggi-t">
      <h2 class="label" id="pod-leggi-t">Anche da leggere</h2>
      <ul>
        <li><a href="/filo/">Leone, il filo del giorno</a><span>Ogni giorno</span></li>
        <li><a href="/filo/mese/">Leone, il filo del mese</a><span>Ogni mese</span></li>
      </ul>
    </section>
  </main>
</div>
'''
    ld = {"@context": "https://schema.org", "@graph": [{**serie_ld, "hasPart": [{"@id": SITE + _url_ep(e) + "#puntata"} for e in eps]}, {**bld}]}
    title = f'{s["titolo"]}, il podcast di Riccardo Benotti su papa Leone XIV'
    desc = taglia(s['descrizione'], 158)
    extra = f'<link rel="alternate" type="application/rss+xml" title="{html.escape(s["titolo"])}" href="{SITE}/podcast/feed.xml">\n'
    page = head('it', title, desc, '/podcast/', jsonld=ld, extra=extra + CSS_SPOTIFY + CSS_SPOTIFY_LISTA)
    page = (page.replace(f'{SITE}/img/og-2.jpg', f'{SITE}/img/podcast/{s["copertina"]}-1400.jpg')
                .replace('<meta property="og:image:width" content="1200">', '<meta property="og:image:width" content="1400">')
                .replace('<meta property="og:image:height" content="630">', '<meta property="og:image:height" content="1400">'))
    write('/podcast/', page + nav('it', False, '/en/') + body + footer('it') + '</body>\n</html>\n')
    urls.append(('/podcast/', eps[0]['data'], f'podcast/{s["copertina"]}-1400.jpg'))

    # feed RSS con i tag di Apple Podcasts (validi anche per Spotify e le altre app)
    def x(t):
        return html.escape(t, quote=False)
    descrizione = rss.get('descrizione', s['descrizione'])
    aggiornato = max(datetime.datetime.fromisoformat(d) for d in
                     [eps[0]['pubblicato'], rss.get('aggiornamento', eps[0]['pubblicato'])])
    items = ''
    for ep in eps:
        dt = datetime.datetime.fromisoformat(ep['pubblicato'])
        u = SITE + _url_ep(ep)
        meta = rss['puntate'].get(ep['slug'], {})
        sommario = typo(meta.get('sommario', ep['sommario']))
        note = (f'<p>{x(sommario)}</p>'
                f'<p><a href="{u}">Testo e fonti della puntata</a><br>'
                f'<a href="{SITE}/filo/">Leone, il filo del giorno</a> · '
                f'<a href="{SITE}/newsletter/">La lettera della domenica</a></p>')
        if isinstance(ep['crediti'], list):
            righe = []
            for chiave, valore in ep['crediti']:
                if chiave == 'Musica' and valore == 'Tema originale «Reportage»':
                    righe.append('<b>Musica originale</b> · «Reportage»')
                else:
                    righe.append(f'<b>{x(chiave)}</b> · {x(typo(valore))}')
            note += '<p>' + '<br>'.join(righe) + '</p>'
        else:
            note += f'<p>{x(typo(_crediti_txt(ep)))}</p>'

        # I tempi editoriali, ove disponibili, vengono dai capitoli dei master.
        capitoli = meta.get('capitoli')
        if capitoli is None:
            capitoli = []
            for blocco in ep['testo']:
                if blocco[0] == 'h' and (not capitoli or blocco[2] - capitoli[-1][0] >= 30):
                    capitoli.append((blocco[2], blocco[1]))
        extra_rss = ''
        if len(capitoli) >= 3 and capitoli[0][0] == 0:
            extra_rss += '\n   <psc:chapters version="1.2">'
            for t, nome in capitoli:
                mm, ss = divmod(round(t * 1000), 60000)
                inizio = f'{mm // 60:02}:{mm % 60:02}:{ss // 1000:02}.{ss % 1000:03}'
                extra_rss += f'\n    <psc:chapter start="{inizio}" title="{html.escape(nome)}"/>'
            extra_rss += '\n   </psc:chapters>'
        if (PUB / 'podcast' / ep['slug'] / 'trascrizione.vtt').is_file():
            extra_rss += f'\n   <podcast:transcript url="{u}trascrizione.vtt" type="text/vtt" language="it" rel="captions"/>'
        items += f'''
  <item>
   <title>{x(ep["titolo"])}</title>
   <itunes:title>{x(ep["titolo"])}</itunes:title>
   <itunes:episode>{ep["numero"]}</itunes:episode>
   <itunes:episodeType>full</itunes:episodeType>
   <link>{u}</link>
   <guid isPermaLink="false">riccardobenotti.it/podcast/{ep["slug"]}</guid>
   <pubDate>{email.utils.format_datetime(dt)}</pubDate>
   <description>{x(note)}</description>
   <itunes:summary>{x(sommario)}</itunes:summary>{extra_rss}
   <enclosure url="{SITE}/audio/{ep["audio"]}" length="{ep["byte"]}" type="audio/mpeg"/>
   <itunes:duration>{ep["durata"]}</itunes:duration>
   <itunes:image href="{SITE}/img/podcast/{_cop_ep(s, ep)}-{ep.get("copertina_max", 3000)}.jpg"/>
   <itunes:explicit>false</itunes:explicit>
  </item>'''
    feed = f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd" xmlns:atom="http://www.w3.org/2005/Atom" xmlns:podcast="https://podcastindex.org/namespace/1.0" xmlns:psc="http://podlove.org/simple-chapters">
 <channel>
  <title>{x(s["titolo"])}</title>
  <link>{SITE}/podcast/</link>
  <atom:link href="{SITE}/podcast/feed.xml" rel="self" type="application/rss+xml"/>
  <language>it</language>
  <copyright>© {eps[0]["data"][:4]} Riccardo Benotti</copyright>
  <description>{x(descrizione)}</description>
  <itunes:subtitle>{x(s["sottotitolo"])}</itunes:subtitle>
  <itunes:summary>{x(descrizione)}</itunes:summary>
  <itunes:author>Riccardo Benotti</itunes:author>
  <itunes:owner><itunes:name>Riccardo Benotti</itunes:name><itunes:email>info@riccardobenotti.it</itunes:email></itunes:owner>
  <itunes:image href="{SITE}/img/podcast/{s["copertina"]}-3000.jpg"/>
  <image><url>{SITE}/img/podcast/{s["copertina"]}-1400.jpg</url><title>{x(s["titolo"])}</title><link>{SITE}/podcast/</link></image>
  <itunes:category text="Religion &amp; Spirituality"><itunes:category text="Christianity"/></itunes:category>
  <itunes:category text="News"><itunes:category text="News Commentary"/></itunes:category>
  <itunes:explicit>false</itunes:explicit>
  <itunes:type>episodic</itunes:type>
  <podcast:locked>yes</podcast:locked>
  <lastBuildDate>{email.utils.format_datetime(aggiornato)}</lastBuildDate>{items}
 </channel>
</rss>
'''
    write('/podcast/feed.xml', feed)
    return urls
