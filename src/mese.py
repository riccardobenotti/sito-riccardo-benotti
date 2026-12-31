# «Leone, il filo del mese»: un editoriale al mese che rilegge le puntate e ne tira fuori le notizie vere.
# Dati in data/mese.json (il più recente in cima). Eseguito da build.py (usa le sue funzioni e quelle di archivio.py).
# Impaginazione da long-form: foto a tutta larghezza, citazioni, video (caricati solo al clic), grafico, galleria del mese.
# Versioni inglese e spagnola: testi in data/mese_en.json e data/mese_es.json (stessa struttura, inserti nello stesso ordine),
# pagine in /en/filo/month/ e /es/filo/mes/, collegate all'originale italiano con hreflang.
# Gli stili stanno nella pagina, per non cambiare il foglio di stile (e la sua impronta) di tutto il sito.
from calendar import monthrange
SERIE_MESE = 'Leone, il filo del mese'
SERIE_MESE_EN = 'Leo, the Thread of the Month'
SERIE_MESE_ES = 'León, el hilo del mes'
INTRO_MESE = ('Una volta al mese, un editoriale di Riccardo Benotti che rilegge le puntate del filo del giorno '
              'e porta in superficie quello che il mese di papa Leone XIV ha davvero detto, oltre la cronaca.')

CSS_MESE = '''<style>
body{overflow-x:clip}
.fm-progress{position:fixed;top:0;left:0;height:3px;width:100%;transform-origin:0 50%;transform:scaleX(0);background:var(--oro);z-index:50}
.fm-hero{width:100vw;margin:0 0 0 calc(50% - 50vw);position:relative}
.fm-hero img{display:block;width:100%;height:min(72vh,46rem);object-fit:cover;object-position:50% 30%}
.fm-hero figcaption{max-width:68rem;margin:0.5rem auto 0;padding:0 1rem;font-size:0.85rem;color:var(--ink-soft);text-align:right}
.fm-testa{margin:2.6rem 0 2rem}
.fm-testa h1{font-size:clamp(2.6rem,7vw,4.6rem);line-height:1.02;letter-spacing:-0.02em;margin:0.6rem 0 1.1rem;text-wrap:balance}
.fm-dek{font-family:var(--display);font-size:clamp(1.18rem,2.4vw,1.42rem);line-height:1.45;color:var(--ink-soft);margin:0 0 1.4rem;max-width:38em;text-wrap:pretty}
.fm-meta{display:flex;flex-wrap:wrap;align-items:center;gap:0.5rem 1.2rem;padding:0.9rem 0;border-top:1px solid var(--rule);border-bottom:1px solid var(--rule);font-size:0.95rem;color:var(--ink-soft)}
.fm-meta .firma-art{margin:0;color:var(--ink)}
.fm-azioni{display:contents}
@media (min-width:761px){.fm-azioni{display:flex;align-items:center;flex:1 1 100%}}
.fm-share{display:flex;gap:0.4rem;margin-left:auto}
.fm-share a,.fm-share button{display:inline-flex;align-items:center;justify-content:center;width:2.3rem;height:2.3rem;border:1px solid var(--rule);border-radius:50%;color:var(--ink);background:none;cursor:pointer;text-decoration:none;font:inherit}
.fm-share a:hover,.fm-share button:hover{border-color:var(--oro);color:var(--oro)}
.fm-share svg{width:1rem;height:1rem;fill:currentColor}
.fm-corpo{font-size:1.14rem;line-height:1.72}
.fm-corpo>p{margin:0 0 1.3em}
.fm-corpo>p:first-of-type::first-letter{font-family:var(--display);float:left;font-size:4.6em;line-height:0.82;padding:0.06em 0.12em 0 0;color:var(--oro);font-weight:600}
.fm-corpo strong{font-weight:700}
.fm-cit{margin:2.6rem 0;padding:0.2rem 0 0.2rem 1.6rem;border-left:3px solid var(--oro)}
.fm-cit p{font-family:var(--display);font-size:clamp(1.5rem,3.6vw,2.05rem);line-height:1.22;margin:0;text-wrap:balance;letter-spacing:-0.01em}
.fm-cit footer,.fm-cit cite{display:block;margin-top:0.7rem;font-family:var(--body);font-style:normal;font-size:0.92rem;color:var(--ink-soft);background:none;padding:0}
.fm-fig{margin:2.4rem 0}
.fm-fig.largo{width:min(100vw - 2rem,64rem);margin-left:50%;transform:translateX(-50%)}
.fm-fig button{display:block;width:100%;padding:0;border:0;background:none;cursor:zoom-in}
.fm-fig img{display:block;width:100%;height:auto;border-radius:3px}
.fm-fig figcaption,.fm-video figcaption,.fm-graf figcaption{font-size:0.9rem;line-height:1.45;color:var(--ink-soft);margin-top:0.55rem}
.fm-graf figcaption{margin-top:0.8rem;padding-top:0.7rem;border-top:1px solid var(--rule);font-size:0.85rem}
.fm-fig figcaption a{color:inherit}
.fm-cr{white-space:nowrap}
.fm-video{margin:2.4rem 0}
.fm-video .schermo{position:relative;aspect-ratio:16/9;background:#000;border-radius:3px;overflow:hidden}
.fm-video button{position:absolute;inset:0;width:100%;height:100%;padding:0;border:0;cursor:pointer;background:#000}
.fm-video button img{width:100%;height:100%;object-fit:cover;opacity:0.82;transition:opacity .2s}
.fm-video button:hover img,.fm-video button:focus-visible img{opacity:1}
.fm-video .play{position:absolute;left:1.1rem;bottom:1.1rem;display:flex;align-items:center;gap:0.7rem;color:#fff;font-family:var(--display);font-size:clamp(1.05rem,2.6vw,1.35rem);text-align:left;text-shadow:0 1px 8px rgba(0,0,0,.6)}
.fm-video .play i{flex:none;width:3.2rem;height:3.2rem;border-radius:50%;background:var(--oro);display:grid;place-items:center}
.fm-video .play i::before{content:"";border-style:solid;border-width:0.55rem 0 0.55rem 0.9rem;border-color:transparent transparent transparent #fff;margin-left:0.2rem}
.fm-video iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.fm-viaggio{margin:2.2rem 0 2.6rem}
.fm-viaggio .tappe{display:flex;gap:3px}
.fm-viaggio .tappa{min-width:0;border-top:4px solid var(--oro);padding-top:0.6rem}
.fm-viaggio .tappa+.tappa{border-top-color:var(--ink)}
.fm-viaggio .tappa+.tappa+.tappa{border-top-color:var(--oro)}
.fm-viaggio .paese{display:flex;align-items:center;gap:0.45rem;font-family:var(--display);font-size:1.15rem;font-weight:600}
.fm-viaggio .paese img{width:1.5rem;height:1rem;border-radius:2px;box-shadow:0 0 0 1px var(--rule)}
.fm-viaggio .quando{font-size:0.85rem;color:var(--oro);font-weight:600;margin:0.1rem 0 0.2rem}
.fm-viaggio .dove{font-size:0.88rem;line-height:1.4;color:var(--ink-soft)}
.fm-viaggio .nota{font-size:0.88rem;color:var(--ink-soft);margin:0.8rem 0 0}
.fm-graf{margin:2.8rem 0;padding:1.4rem 1.5rem 1.2rem;background:var(--paper-alt);border-top:3px solid var(--oro);border-radius:0 0 4px 4px;font-size:1rem;line-height:1.5}
.fm-graf .occhiello{display:block;font-size:0.78rem;font-weight:700;letter-spacing:0.1em;text-transform:uppercase;color:var(--oro);margin:0 0 0.4rem}
.fm-graf h3,.fm-gal h2{font-family:var(--display);font-weight:600;font-size:1.3rem;margin:0 0 0.3rem}
.fm-graf .sotto{font-size:0.95rem;color:var(--ink-soft);margin:0 0 1rem}
.fm-graf svg{width:100%;max-width:32rem;height:auto;display:block}
.fm-graf text{font-family:var(--body);fill:var(--ink)}
.fm-graf .tenue{fill:var(--ink-soft)}
.fm-graf .b80{fill:var(--ink-soft);fill-opacity:0.35}
.fm-graf .b24{fill:var(--oro)}
.fm-cron ol{list-style:none;margin:0.2rem 0 0;padding:0;position:relative}
.fm-cron ol::before{content:"";position:absolute;left:4.35rem;top:0.7rem;bottom:0.7rem;width:1px;background:var(--oro);opacity:0.55}
.fm-cron li{display:grid;grid-template-columns:3.6rem minmax(0,1fr);gap:0 1.5rem;padding:0.36rem 0;position:relative}
.fm-cron li::before{content:"";position:absolute;left:calc(4.35rem - 4px);top:0.82rem;width:9px;height:9px;border-radius:50%;background:var(--paper-alt);box-shadow:inset 0 0 0 1.5px var(--oro)}
.fm-cron li.forte::before{background:var(--oro);box-shadow:none}
.fm-cron time{font-size:0.8rem;font-weight:700;letter-spacing:0.02em;color:var(--oro);text-align:right;padding-top:0.18rem;white-space:nowrap}
.fm-cron li.forte span{font-weight:600}
.fm-cron a{color:inherit;text-decoration-color:var(--rule);text-underline-offset:0.18em}
.fm-cron a:hover{text-decoration-color:var(--oro)}
.fm-gal{width:min(100vw - 2rem,64rem);margin:4rem 0 0 50%;transform:translateX(-50%);padding-top:2rem;border-top:2px solid var(--ink)}
.fm-gal .sotto{color:var(--ink-soft);margin:0 0 1.4rem}
.fm-gal ol{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(11.5rem,1fr));gap:1.4rem 1rem}
.fm-gal a{display:block;text-decoration:none;color:var(--ink)}
.fm-gal img{display:block;width:100%;height:auto;aspect-ratio:3/2;object-fit:cover;border-radius:3px;transition:filter .2s}
.fm-gal a:hover img{filter:brightness(1.08)}
.fm-gal time{display:block;font-size:0.8rem;font-weight:700;color:var(--oro);margin:0.5rem 0 0.15rem}
.fm-gal span{display:block;font-family:var(--display);font-size:1rem;line-height:1.3}
.fm-gal a:hover span{text-decoration:underline}
.fm-gal .crediti{font-size:0.85rem;color:var(--ink-soft);margin:1.4rem 0 0}
dialog.fm-lb{max-width:none;max-height:none;width:100vw;height:100vh;margin:0;padding:0;border:0;background:rgba(8,12,18,.94);color:#eee}
dialog.fm-lb::backdrop{background:rgba(8,12,18,.94)}
dialog.fm-lb figure{margin:0;height:100%;display:grid;grid-template-rows:1fr auto;place-items:center;padding:3.5rem 1rem 1rem}
dialog.fm-lb img{max-width:100%;max-height:100%;object-fit:contain}
dialog.fm-lb figcaption{max-width:50rem;font-size:0.95rem;padding:0.8rem 0 0;text-align:center}
dialog.fm-lb button{position:absolute;top:0.8rem;right:1rem;width:2.6rem;height:2.6rem;border-radius:50%;border:1px solid #888;background:none;color:#fff;font-size:1.4rem;cursor:pointer}
.fm-num{--o:#D2AE5C;width:min(100vw - 2rem,64rem);margin:3.4rem 0 3.4rem 50%;transform:translateX(-50%);padding:2.2rem 2.4rem 1.6rem;background:var(--band);color:var(--band-ink);border-radius:4px;box-shadow:inset 0 0 0 1px rgba(255,255,255,.06);font-size:1rem;line-height:1.45}
.fm-num .testa{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,2fr);gap:1.4rem 2.8rem}
.fm-num .occhiello{display:block;font-size:0.78rem;font-weight:700;letter-spacing:0.1em;text-transform:uppercase;color:var(--o);margin:0 0 0.6rem}
.fm-num h3{font-family:var(--display);font-weight:600;font-size:clamp(1.6rem,3vw,2.1rem);line-height:1.15;margin:0 0 0.8rem;color:var(--band-ink)}
.fm-num .sotto{margin:0;color:var(--band-soft);font-size:0.98rem}
.fm-num dl{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1.5rem 1.8rem;margin:0}
.fm-num dl div{border-top:1px solid rgba(243,241,236,.22);padding-top:0.7rem}
.fm-num dt{font-family:var(--display);font-size:clamp(2.4rem,4.6vw,3.3rem);line-height:0.95;font-weight:600;color:var(--o);font-variant-numeric:lining-nums}
.fm-num dd{margin:0.45rem 0 0;font-size:0.93rem;color:var(--band-ink)}
.fm-num .testi{margin:2.2rem 0 0;padding-top:1.3rem;border-top:1px solid rgba(243,241,236,.22);display:grid;grid-template-columns:minmax(0,1fr) minmax(0,2fr);gap:0.8rem 2.8rem;align-items:center}
.fm-num h4{font-family:var(--display);font-size:1.25rem;font-weight:600;margin:0;color:var(--band-ink)}
.fm-num h4 small{display:block;font-family:var(--body);font-size:0.85rem;font-weight:400;color:var(--band-soft);margin-top:0.2rem}
.fm-num .barra{display:flex;height:2.1rem;gap:3px}
.fm-num .barra span{display:flex;align-items:center;padding-left:0.55rem;font-weight:700;font-size:0.95rem;color:#17283A;border-radius:2px;white-space:nowrap;overflow:hidden}
.fm-num .leg{display:flex;flex-wrap:wrap;gap:0.3rem 1.3rem;margin:0.6rem 0 0;padding:0;list-style:none;font-size:0.92rem;color:var(--band-soft)}
.fm-num .leg i{display:inline-block;width:0.75rem;height:0.75rem;border-radius:2px;margin-right:0.4rem;vertical-align:-0.05rem}
.fm-num .leg b{color:var(--band-ink)}
.fm-num figcaption .fonte{display:block;margin-top:0.35rem;font-style:italic}
.fm-num figcaption{margin-top:1.5rem;padding-top:0.8rem;border-top:1px solid rgba(243,241,236,.22);font-size:0.84rem;line-height:1.5;color:var(--band-soft)}
@media (max-width:760px){
 .fm-num{width:100vw;border-radius:0;padding:1.8rem 1.25rem 1.3rem}
 .fm-num .testa,.fm-num .testi{grid-template-columns:1fr}
 .fm-num dl{grid-template-columns:repeat(2,minmax(0,1fr));gap:1.2rem 1.2rem}
 .fm-num .testi{gap:0.7rem}
 .fm-graf{padding:1.1rem 1rem 1rem;margin-left:-0.25rem;margin-right:-0.25rem}
 .fm-hero img{height:52vh}
 .fm-corpo{font-size:1.07rem}
 .fm-share{margin-left:0}
 .fm-viaggio .tappe{flex-direction:column;gap:1rem}
 .fm-viaggio .tappa{flex:none!important}
 .fm-gal ol{grid-template-columns:repeat(2,minmax(0,1fr));gap:1.1rem 0.8rem}
 .fm-video .play i{width:2.6rem;height:2.6rem}
}
@media (prefers-reduced-motion:reduce){.fm-progress{display:none}}
</style>
'''

JS_MESE = '''<script>
(function(){
var bar=document.querySelector('.fm-progress'),art=document.querySelector('.fm-corpo');
if(bar&&art){var f=function(){var r=art.getBoundingClientRect(),t=r.height-innerHeight*0.6;bar.style.transform='scaleX('+Math.max(0,Math.min(1,-r.top/(t>0?t:1)))+')'};addEventListener('scroll',f,{passive:true});f()}
document.querySelectorAll('.fm-video button').forEach(function(b){b.addEventListener('click',function(){
 var i=document.createElement('iframe');i.src='https://www.youtube-nocookie.com/embed/'+b.dataset.id+'?autoplay=1&rel=0';
 i.title=b.dataset.titolo;i.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';i.allowFullscreen=true;b.replaceWith(i)})});
var lb=document.querySelector('dialog.fm-lb');
if(lb&&lb.showModal){document.querySelectorAll('.fm-fig button').forEach(function(b){b.addEventListener('click',function(){
 lb.querySelector('img').src=b.dataset.grande;lb.querySelector('img').alt=b.querySelector('img').alt;
 lb.querySelector('figcaption').textContent=b.dataset.cap;lb.showModal()})});
 lb.addEventListener('click',function(e){if(e.target.tagName!=='IMG')lb.close()})}
var c=document.querySelector('.fm-copia');
if(c&&navigator.clipboard){c.addEventListener('click',function(){navigator.clipboard.writeText(location.href.split('#')[0]);c.setAttribute('aria-label','__COPIATO__');c.title='__COPIATO__'})}else if(c){c.remove()}
})();
</script>
'''

ICONE = {
 'linkedin': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9h4v12H3zM9 9h3.8v1.7h.05c.53-1 1.83-2.05 3.77-2.05C20.6 8.65 21 11.2 21 14.5V21h-4v-5.8c0-1.4-.03-3.2-1.95-3.2-1.95 0-2.25 1.52-2.25 3.1V21H9z"/></svg>',
 'x': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M17.8 3h3.1l-6.8 7.8 8 10.2h-6.3l-4.9-6.4L5.3 21H2.2l7.3-8.4L1.8 3h6.4l4.4 5.9zm-1.1 16.2h1.7L7.4 4.7H5.6z"/></svg>',
 'whatsapp': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3z"/></svg>',
 'mail': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 5h18a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1zm1 2.4V17h16V7.4l-8 5.3zM5.6 7l6.4 4.2L18.4 7z"/></svg>',
 'link': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10.6 13.4a1 1 0 0 1 0-1.4l3-3a1 1 0 1 1 1.4 1.4l-3 3a1 1 0 0 1-1.4 0zM8.5 19a4.5 4.5 0 0 1-3.2-7.7l2-2a1 1 0 0 1 1.4 1.4l-2 2a2.5 2.5 0 0 0 3.5 3.5l2-2a1 1 0 0 1 1.4 1.4l-2 2A4.5 4.5 0 0 1 8.5 19zm7.6-5.1a1 1 0 0 1-.7-1.7l2-2a2.5 2.5 0 0 0-3.5-3.5l-2 2a1 1 0 1 1-1.4-1.4l2-2a4.5 4.5 0 0 1 6.4 6.4l-2 2a1 1 0 0 1-.8.2z"/></svg>',
}



# Testi dell'interfaccia nelle tre lingue
TXT = {
 'it': {'base': '/filo/mese/', 'home': '/', 'filo': '/filo/', 'serie': SERIE_MESE, 'serie_giorno': 'Leone, il filo del giorno',
        'home_lab': 'Home', 'bric_aria': 'Percorso', 'mese_lab': 'Il filo del mese', 'di': 'di', 'min': '{} minuti di lettura',
        'prec': '← Mese precedente', 'succ': 'Mese successivo →', 'vicini': 'Mesi vicini',
        'gal_t': '{}, giorno per giorno', 'gal_s': 'Le puntate del filo del giorno da cui nasce questo editoriale. Ogni immagine apre la puntata.',
        'foto': 'Foto', 'puntata': 'La puntata', 'ingr': 'Ingrandisci la foto', 'foto_ingr': 'Foto ingrandita', 'chiudi': 'Chiudi',
        'video_t': 'Guarda il video: {}', 'video_c': 'Video Vatican News, {}. Si carica da YouTube solo al clic. <a href="https://www.youtube.com/watch?v={}">Apri su YouTube</a>',
        'numeri': 'I numeri', 'box': 'Box: {}', 'cron': 'La cronologia', 'tappe': 'Le tappe del viaggio',
        'share': ('Condividi su LinkedIn', 'Condividi su X', 'Condividi su WhatsApp', 'Invia per email'), 'copia': 'Copia il link', 'copiato': 'Link copiato',
        'tutti': 'Tutti gli editoriali del mese', 'giorno': 'Il filo del giorno', 'e': 'e', 'etichetta': 'Editoriale mensile',
        'h1': 'Leone, <em>il filo del mese</em>'},
 'en': {'base': '/en/filo/month/', 'home': '/en/', 'filo': '/en/filo/', 'serie': SERIE_MESE_EN, 'serie_giorno': 'Leo, the Thread of the Day',
        'home_lab': 'Home', 'bric_aria': 'Breadcrumb', 'mese_lab': 'The Thread of the Month', 'di': 'by', 'min': '{} min read',
        'prec': '← Previous month', 'succ': 'Next month →', 'vicini': 'Adjacent months',
        'gal_t': '{}, day by day', 'gal_s': 'The instalments of the Thread of the Day from which this editorial grew. Each picture opens the instalment.',
        'foto': 'Photo', 'puntata': 'The instalment', 'ingr': 'Enlarge the photo', 'foto_ingr': 'Enlarged photo', 'chiudi': 'Close',
        'video_t': 'Watch the video: {}', 'video_c': 'Video Vatican News, {}. It loads from YouTube only when you click. <a href="https://www.youtube.com/watch?v={}">Open on YouTube</a>',
        'numeri': 'The figures', 'box': 'Box: {}', 'cron': 'Timeline', 'tappe': 'The stages of the journey',
        'share': ('Share on LinkedIn', 'Share on X', 'Share on WhatsApp', 'Send by email'), 'copia': 'Copy the link', 'copiato': 'Link copied',
        'tutti': 'All the monthly editorials', 'giorno': 'The Thread of the Day', 'e': 'and', 'etichetta': 'Monthly editorial',
        'h1': 'Leo, <em>the Thread of the Month</em>'},
 'es': {'base': '/es/filo/mes/', 'home': '/es/', 'filo': '/es/filo/', 'serie': SERIE_MESE_ES, 'serie_giorno': 'León, el hilo del día',
        'home_lab': 'Inicio', 'bric_aria': 'Ruta de navegación', 'mese_lab': 'El hilo del mes', 'di': 'por', 'min': '{} minutos de lectura',
        'prec': '← Mes anterior', 'succ': 'Mes siguiente →', 'vicini': 'Meses cercanos',
        'gal_t': '{}, día a día', 'gal_s': 'Las entregas del hilo del día de las que nace este editorial. Cada imagen abre la entrega.',
        'foto': 'Foto', 'puntata': 'La entrega', 'ingr': 'Ampliar la foto', 'foto_ingr': 'Foto ampliada', 'chiudi': 'Cerrar',
        'video_t': 'Ver el vídeo: {}', 'video_c': 'Vídeo de Vatican News, {}. Se carga desde YouTube solo al hacer clic. <a href="https://www.youtube.com/watch?v={}">Abrir en YouTube</a>',
        'numeri': 'Las cifras', 'box': 'Recuadro: {}', 'cron': 'La cronología', 'tappe': 'Las etapas del viaje',
        'share': ('Compartir en LinkedIn', 'Compartir en X', 'Compartir en WhatsApp', 'Enviar por correo'), 'copia': 'Copiar el enlace', 'copiato': 'Enlace copiado',
        'tutti': 'Todos los editoriales del mes', 'giorno': 'El hilo del día', 'e': 'y', 'etichetta': 'Editorial mensual',
        'h1': 'León, <em>el hilo del mes</em>'},
}
INTRO_MESE_T = {
 'en': ('Once a month, an editorial by Riccardo Benotti that rereads the instalments of the Thread of the Day '
        'and draws out what the month of Pope Leo XIV really said, beyond the day-to-day news. '
        'It is written in Italian and published here in an English adaptation.'),
 'es': ('Una vez al mes, un editorial de Riccardo Benotti que relee las entregas del hilo del día '
        'y saca a la luz lo que de verdad dijo el mes del papa León XIV, más allá de la crónica. '
        'Se escribe en italiano y se publica aquí en una adaptación al español.'),
}
NOTA_MESE = {
 'en': 'English adaptation of the <a href="{it}" hreflang="it" lang="it">Italian original</a>, which remains the reference text.',
 'es': 'Adaptación al español del <a href="{it}" hreflang="it" lang="it">original italiano</a>, que sigue siendo el texto de referencia.',
}
# indirizzi delle versioni tradotte: italiano -> inglese / spagnolo (per sitemap e rimandi dalle pagine del filo)
MESE_EN, MESE_ES = {}, {}
MESE_LINK = {'en': {}, 'es': {}}


def _mesi(lang):
    return {'it': MESI, 'en': MONTHS}.get(lang) or MESES


def _nome_mese(k, lang):
    """'novembre 2026', 'November 2026', 'noviembre de 2026'"""
    if lang == 'it':
        return _mese(k + '-01')
    if lang == 'en':
        return f'{MONTHS[int(k[5:7]) - 1]} {k[:4]}'
    return mes_es(k)


def _data_mese(iso, lang):
    return {'it': data_it, 'en': data_en}.get(lang, data_es)(iso)


def _cap(s):
    return s[:1].upper() + s[1:]


def _url_punt(data, lang):
    """Indirizzo della puntata nella lingua della pagina, se esiste; altrimenti l'originale italiano (con hreflang)."""
    if lang == 'en' and data in EN_MAP:
        return f'/en/filo/{data}/', ''
    if lang == 'es' and data in ES_MAP:
        return f'/es/filo/{data}/', ''
    return f'/filo/{data}/', ('' if lang == 'it' else ' hreflang="it"')


def _q(testo, lang):
    """Citazione tra virgolette: alte nell'italiano e nell'inglese, caporali nello spagnolo (come nelle puntate spagnole)."""
    return '«' + testo + '»' if lang == 'es' else chr(34) + testo + chr(34)


def _par_mese(par, link, usati, lang='it'):
    t = html.escape(typo(par), quote=False)
    for frase, data in link:
        if data in usati:
            continue
        f = html.escape(typo(frase), quote=False)
        if f in t:
            u, hl = _url_punt(data, lang)
            t = t.replace(f, f'<a href="{u}"{hl}>{f}</a>', 1)
            usati.add(data)
    return re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)


def _img_dim(nome):
    from PIL import Image
    return Image.open(PUB / 'img' / 'filo' / nome).size


def _grande(nome):
    g = nome.rsplit('.', 1)[0] + '-1200.webp'
    return g if (PUB / 'img' / 'filo' / g).exists() else nome


def _viaggio(v, lang='it'):
    tappe = ''
    for sig, nome, quando, peso, dove in v['viaggio']:
        tappe += (f'<div class="tappa" style="flex:{peso} 1 0"><div class="paese"><img src="/img/bandiere/{sig}.svg" alt="" width="24" height="16">{nome}</div>'
                  f'<div class="quando">{quando}</div><div class="dove">{html.escape(dove)}</div></div>')
    n = sum(len(t[4].split(', ')) for t in v['viaggio'])
    return (f'<aside class="fm-viaggio" aria-label="{TXT[lang]["tappe"]}"><div class="tappe">{tappe}</div>'
            f'<p class="nota">{html.escape(v.get("viaggio_nota") or f"Il sesto viaggio apostolico: dodici giorni, {n} località, oltre trentamila chilometri.")}</p></aside>')


GRAFICO = {
 'it': {'righe': ('Battesimi', 'Matrimoni religiosi'), 'val': '{}mila', 'titolo': 'Argentina, i sacramenti in calo',
        'sotto': 'Battesimi e matrimoni religiosi celebrati in un anno, 1980 e 2024: {a} per cento in meno i primi, {b} per cento in meno i secondi.',
        'aria': 'Battesimi in Argentina: 625mila nel 1980, 330mila nel 2024. Matrimoni religiosi: 153mila nel 1980, 20mila nel 2024.',
        'fonte': 'Fonte: dati diffusi dalla Sala Stampa della Santa Sede alla vigilia del viaggio (<a href="{u}"{hl}>puntata del 3 novembre</a>).'},
 'en': {'righe': ('Baptisms', 'Religious marriages'), 'val': '{},000', 'titolo': 'Argentina, the sacraments in decline',
        'sotto': 'Baptisms and religious marriages celebrated in a year, 1980 and 2024: {a} per cent fewer of the former, {b} per cent fewer of the latter.',
        'aria': 'Baptisms in Argentina: 625,000 in 1980, 330,000 in 2024. Religious marriages: 153,000 in 1980, 20,000 in 2024.',
        'fonte': 'Source: figures released by the Holy See Press Office on the eve of the journey (<a href="{u}"{hl}>instalment of 3 November</a>).'},
 'es': {'righe': ('Bautismos', 'Matrimonios religiosos'), 'val': '{}.000', 'titolo': 'Argentina, los sacramentos en descenso',
        'sotto': 'Bautismos y matrimonios religiosos celebrados en un año, 1980 y 2024: un {a} por ciento menos los primeros, un {b} por ciento menos los segundos.',
        'aria': 'Bautismos en Argentina: 625.000 en 1980, 330.000 en 2024. Matrimonios religiosos: 153.000 en 1980, 20.000 en 2024.',
        'fonte': 'Fuente: datos difundidos por la Oficina de Prensa de la Santa Sede en vísperas del viaje (<a href="{u}"{hl}>entrega del 3 de noviembre</a>, en italiano).'},
}


def _grafico(lang='it'):
    g = GRAFICO[lang]
    righe = [(g['righe'][0], 625, 330), (g['righe'][1], 153, 20)]
    W, sx, y, out = 440, 280 / 625, 8, ''
    for nome, a, b in righe:
        out += f'<text x="0" y="{y + 14}" font-size="15" font-weight="700">{nome}</text>'
        y += 24
        for anno, val, cls in (('1980', a, 'b80'), ('2024', b, 'b24')):
            w = max(val * sx, 3)
            out += (f'<text x="0" y="{y + 17}" font-size="13" class="tenue">{anno}</text>'
                    f'<rect x="48" y="{y + 3}" width="{w:.1f}" height="20" rx="2" class="{cls}"/>'
                    f'<text x="{48 + w + 8:.1f}" y="{y + 18}" font-size="14" font-weight="600">{g["val"].format(val)}</text>')
            y += 28
        y += 14
    calo = lambda a, b: round((a - b) / a * 100)
    u, hl = _url_punt('2026-11-03', lang)
    return (f'<figure class="fm-graf" role="group" aria-label="{TXT[lang]["box"].format(g["titolo"])}"><span class="occhiello">{TXT[lang]["numeri"]}</span><h3>{g["titolo"]}</h3>'
            f'<p class="sotto">{g["sotto"].format(a=calo(625, 330), b=calo(153, 20))}</p>'
            f'<svg viewBox="0 0 {W} {y}" role="img" aria-label="{g["aria"]}">{out}</svg>'
            f'<figcaption>{g["fonte"].format(u=u, hl=hl)}</figcaption></figure>')


def _numeri(it, lang='it'):
    celle = ''.join(f'<div><dt>{n}</dt><dd>{html.escape(t)}</dd></div>' for n, t in it['celle'])
    barra = ''.join(f'<span style="flex:{v} 1 0;background:{c}"></span>' for _, v, c in it['testi'])
    leg = ''.join(f'<li><i style="background:{c}"></i>{html.escape(n)} <b>{v}</b></li>' for n, v, c in it['testi'])
    return (f'<figure class="fm-num" role="group" aria-label="{html.escape(TXT[lang]["box"].format(it["titolo"]))}"><div class="testa"><div><span class="occhiello">{TXT[lang]["numeri"]}</span><h3>{html.escape(it["titolo"])}</h3>'
            f'<p class="sotto">{html.escape(it["sotto"])}</p></div><dl>{celle}</dl></div>'
            f'<div class="testi"><h4>{html.escape(it["testi_titolo"])} <small>{html.escape(it["testi_sotto"])}</small></h4><div>'
            f'<div class="barra" role="img" aria-label="{html.escape(", ".join(f"{n} {v}" for n, v, _ in it["testi"]))}">{barra}</div><ul class="leg">{leg}</ul></div></div>'
            f'<figcaption>{html.escape(it["nota"])}<span class="fonte">{html.escape(it["fonte"])}</span></figcaption></figure>')


def _cronologia(it, lang='it'):
    li = ''
    for v in it['voci']:
        d, testo = v[0], v[1]
        punt = v[2] if len(v) > 2 else None
        forte = len(v) > 3 and v[3]
        t = html.escape(typo(testo), quote=False)
        if punt:
            u, hl = _url_punt(punt, lang)
            t = f'<a href="{u}"{hl}>{t}</a>'
        li += (f'<li{" class=\"forte\"" if forte else ""}><time datetime="{d}">{int(d[8:])} {_mesi(lang)[int(d[5:7]) - 1][:3]}</time>'
               f'<span>{t}</span></li>')
    return (f'<figure class="fm-graf fm-cron" role="group" aria-label="{html.escape(TXT[lang]["box"].format(it["titolo"]))}"><span class="occhiello">{html.escape(it.get("occhiello", TXT[lang]["cron"]))}</span>'
            f'<h3>{html.escape(it["titolo"])}</h3><p class="sotto">{html.escape(typo(it["sotto"]), quote=False)}</p>'
            f'<ol>{li}</ol><figcaption>{html.escape(it["fonte"])}</figcaption></figure>')


def _inserto(it, video_ld, lang='it'):
    T = TXT[lang]
    t = it['tipo']
    if t == 'citazione':
        return (f'<figure class="fm-cit"><blockquote><p>{html.escape(typo(_q(it["testo"], lang)), quote=False)}</p></blockquote>'
                f'<figcaption><cite>{html.escape(it["fonte"])}</cite></figcaption></figure>')
    if t == 'foto':
        w, h = _img_dim(it['file'])
        g = _grande(it['file'])
        gw, gh = _img_dim(g)
        cap = html.escape(typo(it['didascalia']), quote=False)
        cr = f' <span class="fm-cr">{T["foto"]} {html.escape(it["credito"])}</span>' if it.get('credito') else ''
        rimando = ''
        if it.get('puntata'):
            u, hl = _url_punt(it['puntata'], lang)
            rimando = f' <a href="{u}"{hl}>{T["puntata"]}</a>'
        return (f'<figure class="fm-fig{" largo" if it.get("largo") else ""}">'
                f'<button type="button" data-grande="/img/filo/{g}" data-cap="{html.escape(typo(it["didascalia"]))}" aria-label="{T["ingr"]}">'
                f'<img src="/img/filo/{it["file"]}" srcset="/img/filo/{it["file"]} {w}w, /img/filo/{g} {gw}w" sizes="(max-width: 760px) 100vw, {"1024px" if it.get("largo") else "736px"}" width="{w}" height="{h}" alt="{html.escape(it["didascalia"])}" loading="lazy"></button>'
                f'<figcaption>{cap}.{cr}{rimando}</figcaption></figure>')
    if t == 'video':
        vid, tit = it['id'], it['titolo']
        video_ld.append({"@type": "VideoObject", "name": tit, "description": it['descrizione'],
                         "thumbnailUrl": f'https://i.ytimg.com/vi/{vid}/hqdefault.jpg', "uploadDate": it['data'],
                         "embedUrl": f'https://www.youtube-nocookie.com/embed/{vid}', "url": f'https://www.youtube.com/watch?v={vid}',
                         "publisher": {"@type": "Organization", "name": "Vatican News"}})
        return (f'<figure class="fm-video"><div class="schermo"><button type="button" data-id="{vid}" data-titolo="{html.escape(tit)}" aria-label="{html.escape(T["video_t"].format(tit))}">'
                f'<img src="https://i.ytimg.com/vi/{vid}/hqdefault.jpg" alt="" loading="lazy" width="480" height="360">'
                f'<span class="play"><i></i>{html.escape(typo(tit), quote=False)}</span></button></div>'
                f'<figcaption>{T["video_c"].format(_data_mese(it["data"], lang), vid)}</figcaption></figure>')
    if t == 'grafico':
        return _grafico(lang)
    if t == 'numeri':
        return _numeri(it, lang)
    if t == 'cronologia':
        return _cronologia(it, lang)
    return ''


def _galleria(puntate, mese, nome, lang='it'):
    T = TXT[lang]
    voci = [p for p in sorted(puntate, key=lambda p: p['data']) if p['data'].startswith(mese) and p.get('foto') and p['data'] not in ('2026-11-18',)]
    abbr = _mesi(lang)[int(mese[5:]) - 1]
    li = ''
    for p in voci:
        g = int(p['data'][8:])
        titolo, url, attr = p['titolo_txt'], p['url'], ''
        if lang == 'en' and p['slug'] in EN_MAP:
            q = puntata_en(p, EN_MAP[p['slug']]); titolo, url = q['titolo_txt'], q['url']
        elif lang == 'es' and p['slug'] in ES_MAP:
            q = puntata_es(p, ES_MAP[p['slug']]); titolo, url = q['titolo_txt'], q['url']
        elif lang != 'it':
            attr = ' lang="it"'
        li += (f'<li><a href="{url}"{" hreflang=" + chr(34) + "it" + chr(34) if attr else ""}><img src="/img/filo/{p["foto"]}" alt="" loading="lazy" width="320" height="213"{fuoco(p)}>'
               f'<time datetime="{p["data"]}">{g} {abbr[:3]}</time><span{attr}>{html.escape(taglia(titolo, 90))}</span></a></li>')
    crediti = {}
    for p in voci:
        crediti.setdefault(p.get('credito') or 'Vatican Media', []).append(str(int(p['data'][8:])))
    princ = max(crediti, key=lambda k: len(crediti[k]))
    di = ' de ' if lang == 'es' else ' '
    altri = ' '.join(f'{(" " + T["e"] + " ").join(gg)}{di}{abbr}: {html.escape(k)}.' for k, gg in crediti.items() if k != princ)
    cr = {'it': 'Foto', 'en': 'Photos', 'es': 'Fotos'}[lang] + (': ' if lang != 'it' else ' ') + f'{html.escape(princ)}.' + (f' {altri}' if altri else '')
    sotto = T['gal_s']
    if lang == 'es' and not any(p['slug'] in ES_MAP for p in voci):
        sotto = 'Las entregas del hilo del día, en italiano, de las que nace este editorial. Cada imagen abre la entrega.'
    return (f'<section class="fm-gal" aria-labelledby="gal-t"><h2 id="gal-t">{T["gal_t"].format(_cap(nome))}</h2>'
            f'<p class="sotto">{sotto}</p>'
            f'<ol>{li}</ol><p class="crediti">{cr}</p></section>')


def _condividi(url, titolo, lang='it'):
    T = TXT[lang]
    u = urllib.parse.quote(url, safe='')
    t = urllib.parse.quote(titolo, safe='')
    voci = [('linkedin', f'https://www.linkedin.com/sharing/share-offsite/?url={u}', T['share'][0]),
            ('x', f'https://x.com/intent/post?url={u}&text={t}', T['share'][1]),
            ('whatsapp', f'https://wa.me/?text={t}%20{u}', T['share'][2]),
            ('mail', f'mailto:?subject={t}&body={u}', T['share'][3])]
    a = ''.join(f'<a href="{h}" aria-label="{lab}" title="{lab}" rel="noopener" target="_blank">{ICONE[k]}</a>' if k != 'mail'
                else f'<a href="{h}" aria-label="{lab}" title="{lab}">{ICONE[k]}</a>' for k, h, lab in voci)
    return f'<div class="fm-share">{a}<button type="button" class="fm-copia" aria-label="{T["copia"]}" title="{T["copia"]}">{ICONE["link"]}</button></div>'


def _tradotto(v, t):
    """Voce del mese in un'altra lingua: dati e immagini dell'originale italiano v, testi della traduzione t."""
    w = dict(v)
    for k in ('titolo', 'seo', 'descrizione_seo', 'sommario', 'parole_chiave', 'didascalia', 'paragrafi', 'link',
              'viaggio_nota', 'pubblicato', 'modificato', 'nota'):
        if k in t:
            w[k] = t[k]
        elif k in ('seo', 'descrizione_seo', 'parole_chiave', 'viaggio_nota', 'nota', 'modificato'):
            w.pop(k, None)
    if 'viaggio' in t:
        w['viaggio'] = [[sig, nome, quando, it[3], dove] for (sig, nome, quando, dove), it in zip(t['viaggio'], v['viaggio'])]
    ins = t.get('inserti', [])
    assert len(ins) == len(v.get('inserti', [])), f'{v["mese"]}: inserti tradotti {len(ins)} contro {len(v.get("inserti", []))}'
    w['inserti'] = [[dopo, {**it, **(o or {})}] for (dopo, it), o in zip(v.get('inserti', []), ins)]
    nomi = t.get('nomi', {})
    w['menzioni'] = [[nomi.get(q, n), q, ty] for n, q, ty in v.get('menzioni', [])]
    w['url_it'] = f'/filo/mese/{v["slug"]}/'
    return w


def _pagina_mese(lang, v, i, voci, puntate, alt_di, trad_di):
    """Una pagina dell'editoriale mensile in una lingua. alt_di: slug -> [(lingua, path)] per gli hreflang."""
    T = TXT[lang]
    nome = _nome_mese(v['mese'], lang)
    path = f'{T["base"]}{v["slug"]}/'
    per_data = {p['slug'] for p in puntate}
    usati = set()
    paras = [_par_mese(x, [l for l in v.get('link', []) if l[1] in per_data], usati, lang) for x in v['paragrafi']]
    testo_piano = ' '.join(x.replace('**', '') for x in v['paragrafi'])
    minuti = max(1, round(len(testo_piano.split()) / 200))
    video_ld = []
    ins = {}
    for dopo, it in v.get('inserti', []):
        ins.setdefault(dopo, []).append(it)
    corpo = ''
    for k, par in enumerate(paras):
        corpo += f'<p>{par}</p>\n'
        for it in ins.get(k, []):
            corpo += (_viaggio(v, lang) if it['tipo'] == 'viaggio' else _inserto(it, video_ld, lang)) + '\n'
    hero, grande, srcset, gw, gh = '', None, '', None, None
    if v.get('foto'):
        w, h = _img_dim(v['foto'])
        grande = _grande(v['foto'])
        gw, gh = _img_dim(grande)
        cap = html.escape(typo(v.get('didascalia', '')), quote=False) + (f'. {T["foto"]} {html.escape(v["credito"])}' if v.get('credito') else '')
        if v.get('hero'):
            # foto di apertura ad alta risoluzione, in più larghezze (file <hero>-<larghezza>.webp)
            larg = [x for x in (800, 1200, 1600, 2400) if (PUB / 'img' / 'filo' / f'{v["hero"]}-{x}.webp').exists()]
            srcset = ', '.join(f'/img/filo/{v["hero"]}-{x}.webp {x}w' for x in larg)
            grande = f'{v["hero"]}-1200.webp'
            gw, gh = _img_dim(grande)
            hw, hh = _img_dim(f'{v["hero"]}-{larg[-1]}.webp')
            src_h = f'{v["hero"]}-1600.webp'
        else:
            srcset = f'/img/filo/{v["foto"]} {w}w, /img/filo/{grande} {gw}w'
            hw, hh, src_h = gw, gh, grande
        hero = (f'<figure class="fm-hero"><img src="/img/filo/{src_h}" srcset="{srcset}" sizes="100vw" ' + (f'style="object-position:{v["hero_fuoco"]}" ' if v.get("hero_fuoco") else '') + f''
                f'width="{hw}" height="{hh}" alt="{html.escape(v.get("didascalia") or v["titolo"])}" fetchpriority="high"><figcaption>{cap}</figcaption></figure>')
    prec = voci[i + 1] if i + 1 < len(voci) else None
    succ = voci[i - 1] if i > 0 else None
    vic = ''
    if prec or succ:
        vic = f'<nav class="vicine" aria-label="{T["vicini"]}">'
        vic += f'<a href="{T["base"]}{prec["slug"]}/" rel="prev"><span class="label">{T["prec"]}</span>{html.escape(prec["titolo"])}</a>' if prec else '<span></span>'
        vic += f'<a href="{T["base"]}{succ["slug"]}/" rel="next" style="text-align:right"><span class="label">{T["succ"]}</span>{html.escape(succ["titolo"])}</a>' if succ else '<span></span>'
        vic += '</nav>'
    k = v['mese']
    if lang == 'it':
        n_punt = sum(1 for p in puntate if p['data'].startswith(k))
        piede = f'<a href="{_mese_url(k + "-01")}">Le {n_punt} puntate di {nome}</a>'
    elif lang == 'en':
        n_punt = sum(1 for p in puntate if p['data'].startswith(k) and p['slug'] in EN_MAP)
        piede = f'<a href="/en/filo/{k[:4]}/{k[5:7]}/">The {n_punt} instalments of {nome}</a>' if n_punt else ''
    else:
        n_es = sum(1 for p in puntate if p['data'].startswith(k) and p['slug'] in ES_MAP)
        n_punt = sum(1 for p in puntate if p['data'].startswith(k))
        piede = (f'<a href="/es/filo/{k[:4]}/{k[5:7]}/">Las {n_es} entregas de {nome}</a>' if n_es
                 else f'<a href="{_mese_url(k + "-01")}" hreflang="it">Las {n_punt} entregas de {nome} (en italiano)</a>')
    if lang == 'it':
        bric_voci = [('Home', '/'), (SERIE, '/filo/'), (T['mese_lab'], T['base']), (_cap(nome), None)]
    else:
        bric_voci = [(T['home_lab'], T['home']), (T['serie_giorno'], T['filo']), (T['mese_lab'], T['base']), (_cap(nome), None)]
    bric, bld = _briciole(bric_voci, T['bric_aria'])
    nota = f'\n      <p class="nota-trad">{NOTA_MESE[lang].format(it=v["url_it"])}' + (f' {html.escape(v["nota"])}' if v.get('nota') else '') + '</p>' if lang != 'it' else ''
    body = f'''<div class="fm-progress" aria-hidden="true"></div>
<div class="wrap">
  <main id="contenuto" class="pagina">
    {bric}
    <article>
      {hero}
      <header class="fm-testa">
        <span class="label gold"><a href="{T["base"]}">{T["serie"]}</a> · <time datetime="{v["mese"]}">{nome}</time></span>
        <h1>{html.escape(v["titolo"])}</h1>
        <p class="fm-dek">{html.escape(typo(v["sommario"]), quote=False)}</p>
        <div class="fm-meta"><p class="firma-art">{T["di"]} <a href="{T["home"]}" rel="author">Riccardo Benotti</a></p><time datetime="{v["pubblicato"]}">{_data_mese(v["pubblicato"][:10], lang)}</time><span>{T["min"].format(minuti)}</span><div class="fm-azioni"><!--lingue-->{_condividi(SITE + path, v["titolo"], lang)}</div></div>
      </header>
      <div class="fm-corpo">
{corpo}      </div>{nota}
      <div class="filo-chiusa">{CHIUSA}</div>
      {_galleria(puntate, v["mese"], nome, lang)}
      <div class="meta puntata-meta">{piede}<a href="{T["base"]}">{T["tutti"]}</a><a href="{T["filo"]}">{T["giorno"]}</a></div>
    </article>
    {vic}
  </main>
</div>
<dialog class="fm-lb" aria-label="{T["foto_ingr"]}"><button type="button" aria-label="{T["chiudi"]}">×</button><figure><img src="" alt=""><figcaption></figcaption></figure></dialog>
{JS_MESE.replace("__COPIATO__", T["copiato"])}'''
    img_url = SITE + '/img/filo/' + grande if grande else SITE + '/img/og-2.jpg'
    leone = {'it': LEONE_LD, 'en': LEONE_LD_EN, 'es': LEONE_LD_ES}[lang]
    alt_head = {'it': 'Papa Leone XIV', 'en': 'Pope Leo XIV', 'es': 'Papa León XIV'}[lang]
    kw0 = {'it': f'Leone XIV, papa Leone XIV, {nome}, {SERIE_MESE}, Santa Sede',
           'en': f'Leo XIV, Pope Leo XIV, {nome}, {SERIE_MESE_EN}, Holy See',
           'es': f'León XIV, papa León XIV, {nome}, {SERIE_MESE_ES}, Santa Sede'}[lang]
    if lang == 'en':
        base_su = [{"@id": SITE + f'/en/filo/{p["slug"]}/#articolo'} if p['slug'] in EN_MAP else {"@id": SITE + p['url'] + '#articolo'} for p in puntate if p['data'].startswith(k)]
    elif lang == 'es':
        base_su = [{"@id": SITE + f'/es/filo/{p["slug"]}/#articolo'} if p['slug'] in ES_MAP else {"@id": SITE + p['url'] + '#articolo'} for p in puntate if p['data'].startswith(k)]
    else:
        base_su = [{"@id": SITE + p['url'] + '#articolo'} for p in puntate if p['data'].startswith(k)]
    art = {"@type": "AnalysisNewsArticle", "@id": SITE + path + '#articolo', "headline": v['titolo'],
           "alternativeHeadline": f'{alt_head}, {nome}', "description": typo(v['sommario']), "abstract": typo(v['sommario']),
           "datePublished": v['pubblicato'], "dateModified": v.get('modificato', v['pubblicato']),
           "inLanguage": lang, "url": SITE + path, "mainEntityOfPage": SITE + path,
           "wordCount": len(testo_piano.split()), "timeRequired": f'PT{minuti}M', "articleSection": T['serie'],
           "author": {"@type": "Person", "@id": SITE + "/#riccardo-benotti", "name": "Riccardo Benotti", "url": SITE + "/"},
           "publisher": {"@id": SITE + "/#riccardo-benotti"}, "isPartOf": {"@id": SITE + T['base'] + "#serie"}, "about": leone,
           "temporalCoverage": f'{k}-01/{k}-{monthrange(int(k[:4]), int(k[5:]))[1]:02d}',
           "keywords": kw0 + (', ' + v['parole_chiave'] if v.get('parole_chiave') else ''),
           "image": [img_url] + [SITE + '/img/filo/' + _grande(it['file']) for _, it in v.get('inserti', []) if it['tipo'] == 'foto'],
           "isBasedOn": base_su}
    if lang != 'it':
        art["translationOfWork"] = {"@id": SITE + v['url_it'] + '#articolo'}
        art["translator"] = {"@id": SITE + "/#riccardo-benotti"}
    elif trad_di.get(v['slug']):
        art["workTranslation"] = [{"@id": SITE + p + '#articolo'} for p in trad_di[v['slug']]]
    if video_ld:
        art["video"] = video_ld
    if v.get('menzioni'):
        art["mentions"] = [{"@type": "Thing" if t == "Event" else t, "name": n, "sameAs": f'https://www.wikidata.org/wiki/{q}'} for n, q, t in v['menzioni']]
    extra = (f'<meta property="article:published_time" content="{v["pubblicato"]}">\n'
             f'<meta property="article:modified_time" content="{v.get("modificato", v["pubblicato"])}">\n'
             f'<meta property="article:author" content="{SITE}/">\n<meta property="article:section" content="{T["serie"]}">\n'
             + (f'<meta property="og:image:width" content="{gw}">\n<meta property="og:image:height" content="{gh}">\n' if grande else '')
             + (f'<meta property="og:image:alt" content="{html.escape(typo(v["didascalia"]))}">\n<meta name="twitter:image:alt" content="{html.escape(typo(v["didascalia"]))}">\n' if grande and v.get('didascalia') else '')
             + (f'<link rel="preload" as="image" imagesrcset="{srcset}" imagesizes="100vw">\n' if grande else '') + CSS_MESE)
    serie = {"@type": "CreativeWorkSeries", "@id": SITE + T['base'] + "#serie", "name": T['serie'], "url": SITE + T['base'],
             "inLanguage": lang, "author": {"@id": SITE + "/#riccardo-benotti"}, "about": leone}
    if lang == 'it':
        title = v.get('seo') or f'Papa Leone XIV, {nome}: {v["titolo"]} | Il filo del mese'
    elif lang == 'en':
        title = v.get('seo') or f'Pope Leo XIV, {nome}: {v["titolo"]} | The Thread of the Month'
    else:
        title = v.get('seo') or f'Papa León XIV, {nome}: {v["titolo"]} | El hilo del mes'
    alt = alt_di[v['slug']]
    desc = taglia(typo(v.get('descrizione_seo') or v['sommario']), 158)
    img = ('filo/' + grande) if grande else None
    if lang == 'it':
        _pagina(title, desc, path, body, [art, serie, bld], og_type='article', img=img, extra=extra, alt=alt)
    elif lang == 'en':
        _pagina_en(title, desc, path, body, [art, serie, bld], alt=alt, switch=v['url_it'], og_type='article', img=img, extra=extra)
    else:
        _pagina_es(title, desc, path, body, [art, serie, bld], alt=alt, switch=v['url_it'], og_type='article', img=img, extra=extra)
    return path, (v.get('modificato') or v['pubblicato'])[:10], img


def _indice_mese(lang, voci, alt):
    T = TXT[lang]
    righe = ''
    for v in voci:
        th = f'<a class="th" href="{T["base"]}{v["slug"]}/" tabindex="-1" aria-hidden="true"><img src="/img/filo/{v["foto"]}" alt="" loading="lazy" width="160" height="107"></a>' if v.get('foto') else ''
        righe += f'''
      <li class="voce-mese">
        {th}<div><time class="mono" datetime="{v["mese"]}">{_nome_mese(v["mese"], lang)}</time>
        <h2><a href="{T["base"]}{v["slug"]}/">{html.escape(v["titolo"])}</a></h2>
        <p>{html.escape(typo(v["sommario"]), quote=False)}</p></div>
      </li>'''
    if lang == 'it':
        bric, bld = _briciole([('Home', '/'), (SERIE, '/filo/'), (T['mese_lab'], None)])
        intro = f'{html.escape(INTRO_MESE)} Le puntate quotidiane sono nell’<a href="/filo/">archivio del filo del giorno</a>.'
        desc_i = INTRO_MESE
    else:
        bric, bld = _briciole([(T['home_lab'], T['home']), (T['serie_giorno'], T['filo']), (T['mese_lab'], None)], T['bric_aria'])
        desc_i = INTRO_MESE_T[lang]
        intro = html.escape(desc_i) + {'en': ' The daily instalments are in the <a href="/en/filo/">archive of the Thread of the Day</a>. <a href="/filo/mese/" hreflang="it" lang="it">The Italian originals</a>.',
                                       'es': ' Las entregas diarias están en el <a href="/es/filo/">archivo del hilo del día</a>. <a href="/filo/mese/" hreflang="it" lang="it">Los originales en italiano</a>.'}[lang]
    body = f'''<div class="wrap">
  <main id="contenuto" class="pagina larga">
    {bric}
    <span class="label gold">{T["etichetta"]}</span>
    <h1>{T["h1"]}</h1>
    {SEGNO}
    <p class="intro">{intro}</p>
    {riga_anno(lang)}
    <ol class="lista-mese filo-linea">{righe}
    </ol>
  </main>
</div>
'''
    leone = {'it': LEONE_LD, 'en': LEONE_LD_EN, 'es': LEONE_LD_ES}[lang]
    serie = {"@type": "CreativeWorkSeries", "@id": SITE + T['base'] + "#serie", "name": T['serie'], "url": SITE + T['base'],
             "inLanguage": lang, "author": {"@id": SITE + "/#riccardo-benotti"}, "about": leone}
    if lang != 'it':
        serie["translationOfWork"] = {"@id": SITE + "/filo/mese/#serie"}
    graph = [{"@type": "CollectionPage", "@id": SITE + T['base'], "url": SITE + T['base'], "name": T['serie'],
              "description": desc_i, "inLanguage": lang, "isPartOf": {"@id": SITE + "/#sito"}, "mainEntity": {"@id": SITE + T['base'] + "#serie"},
              "author": {"@id": SITE + "/#riccardo-benotti"}}, serie, bld]
    title = {'it': f'{SERIE_MESE}: il mese di papa Leone XIV | Riccardo Benotti',
             'en': f'{SERIE_MESE_EN}: the month of Pope Leo XIV | Riccardo Benotti',
             'es': f'{SERIE_MESE_ES}: el mes del papa León XIV | Riccardo Benotti'}[lang]
    if lang == 'it':
        _pagina(title, taglia(desc_i, 158), T['base'], body, graph, alt=alt)
    elif lang == 'en':
        _pagina_en(title, taglia(desc_i, 158), T['base'], body, graph, alt=alt, switch='/filo/mese/')
    else:
        _pagina_es(title, taglia(desc_i, 158), T['base'], body, graph, alt=alt, switch='/filo/mese/')
    return (T['base'], max((x.get('modificato') or x['pubblicato']) for x in voci)[:10])


def filo_mese(puntate):
    import urllib.parse
    globals()['urllib'] = urllib
    voci = json.loads((ROOT / 'data' / 'mese.json').read_text())
    if not voci:
        return []
    for v in voci:
        v['url'] = f'/filo/mese/{v["slug"]}/'
        v['url_it'] = v['url']
    trad = {}
    for lang in ('en', 'es'):
        f = ROOT / 'data' / f'mese_{lang}.json'
        tm = {t['mese']: t for t in json.loads(f.read_text())} if f.exists() else {}
        trad[lang] = [_tradotto(v, tm[v['mese']]) for v in voci if v['mese'] in tm]
    # hreflang: per ogni mese le lingue disponibili
    alt_di, trad_di = {}, {}
    MESE_EN.clear(); MESE_ES.clear(); MESE_LINK['en'].clear(); MESE_LINK['es'].clear()
    for v in voci:
        a = [('it', v['url'])]
        for lang in ('en', 'es'):
            if any(w['slug'] == v['slug'] for w in trad[lang]):
                p = f'{TXT[lang]["base"]}{v["slug"]}/'
                a.append((lang, p))
                trad_di.setdefault(v['slug'], []).append(p)
                (MESE_EN if lang == 'en' else MESE_ES)[v['url']] = p
                w = next(w for w in trad[lang] if w['slug'] == v['slug'])
                MESE_LINK[lang][v['mese']] = (p, w['titolo'])
        alt_di[v['slug']] = a + [('x-default', v['url'])]
    urls = []
    for i, v in enumerate(voci):
        urls.append(_pagina_mese('it', v, i, voci, puntate, alt_di, trad_di))
    a_idx = [('it', '/filo/mese/')] + [(l, TXT[l]['base']) for l in ('en', 'es') if trad[l]] + [('x-default', '/filo/mese/')]
    urls.append(_indice_mese('it', voci, a_idx))
    for lang in ('en', 'es'):
        if not trad[lang]:
            continue
        for i, v in enumerate(trad[lang]):
            urls.append(_pagina_mese(lang, v, i, trad[lang], puntate, alt_di, trad_di))
        urls.append(_indice_mese(lang, trad[lang], a_idx))
        (MESE_EN if lang == 'en' else MESE_ES)['/filo/mese/'] = TXT[lang]['base']
    return urls


def _riga_mese_t(lang, k=None):
    """Rimando all'editoriale mensile tradotto: negli indici l'ultimo uscito, nelle pagine dei mesi quello del mese."""
    m = MESE_LINK.get(lang) or {}
    if not m:
        return ''
    if k is not None:
        if k not in m:
            return ''
        u, t = m[k]
        return {'en': f' The month in one editorial: <a href="{u}">{html.escape(t)}</a>.', 'es': f' El mes en un editorial: <a href="{u}">{html.escape(t)}</a>.'}[lang]
    u, t = m[max(m)]
    lab = {'en': ('Monthly editorial', 'All the editorials'), 'es': ('Editorial del mes', 'Todos los editoriales')}[lang]
    return (f'<p class="ultima-p"><span class="label">{lab[0]}</span> <a href="{u}">{html.escape(t)}</a> · '
            f'<a href="{TXT[lang]["base"]}">{lab[1]}</a></p>\n    ')
