# «Leone, il filo del mese»: un editoriale al mese che rilegge le puntate e ne tira fuori le notizie vere.
# Dati in data/mese.json (il più recente in cima). Eseguito da build.py (usa le sue funzioni e quelle di archivio.py).
# Impaginazione da long-form: foto a tutta larghezza, citazioni, video (caricati solo al clic), grafico, galleria del mese.
# Gli stili stanno nella pagina, per non cambiare il foglio di stile (e la sua impronta) di tutto il sito.
from calendar import monthrange
SERIE_MESE = 'Leone, il filo del mese'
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
if(c&&navigator.clipboard){c.addEventListener('click',function(){navigator.clipboard.writeText(location.href.split('#')[0]);c.setAttribute('aria-label','Link copiato');c.title='Link copiato'})}else if(c){c.remove()}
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


def _img_dim(nome):
    from PIL import Image
    return Image.open(PUB / 'img' / 'filo' / nome).size


def _grande(nome):
    g = nome.rsplit('.', 1)[0] + '-1200.webp'
    return g if (PUB / 'img' / 'filo' / g).exists() else nome


def _viaggio(v):
    tappe = ''
    for sig, nome, quando, peso, dove in v['viaggio']:
        tappe += (f'<div class="tappa" style="flex:{peso} 1 0"><div class="paese"><img src="/img/bandiere/{sig}.svg" alt="" width="24" height="16">{nome}</div>'
                  f'<div class="quando">{quando}</div><div class="dove">{html.escape(dove)}</div></div>')
    n = sum(len(t[4].split(', ')) for t in v['viaggio'])
    return (f'<aside class="fm-viaggio" aria-label="Le tappe del viaggio"><div class="tappe">{tappe}</div>'
            f'<p class="nota">{html.escape(v.get("viaggio_nota") or f"Il sesto viaggio apostolico: dodici giorni, {n} località, oltre trentamila chilometri.")}</p></aside>')


def _grafico():
    righe = [('Battesimi', 625, 330), ('Matrimoni religiosi', 153, 20)]
    W, sx, y, out = 440, 280 / 625, 8, ''
    for nome, a, b in righe:
        out += f'<text x="0" y="{y + 14}" font-size="15" font-weight="700">{nome}</text>'
        y += 24
        for anno, val, cls in (('1980', a, 'b80'), ('2024', b, 'b24')):
            w = max(val * sx, 3)
            out += (f'<text x="0" y="{y + 17}" font-size="13" class="tenue">{anno}</text>'
                    f'<rect x="48" y="{y + 3}" width="{w:.1f}" height="20" rx="2" class="{cls}"/>'
                    f'<text x="{48 + w + 8:.1f}" y="{y + 18}" font-size="14" font-weight="600">{val}mila</text>')
            y += 28
        y += 14
    calo = lambda a, b: round((a - b) / a * 100)
    return (f'<figure class="fm-graf" role="group" aria-label="Box: Argentina, i sacramenti in calo"><span class="occhiello">I numeri</span><h3>Argentina, i sacramenti in calo</h3>'
            f'<p class="sotto">Battesimi e matrimoni religiosi celebrati in un anno, 1980 e 2024: {calo(625, 330)} per cento in meno i primi, {calo(153, 20)} per cento in meno i secondi.</p>'
            f'<svg viewBox="0 0 {W} {y}" role="img" aria-label="Battesimi in Argentina: 625mila nel 1980, 330mila nel 2024. Matrimoni religiosi: 153mila nel 1980, 20mila nel 2024.">{out}</svg>'
            f'<figcaption>Fonte: dati diffusi dalla Sala Stampa della Santa Sede alla vigilia del viaggio (<a href="/filo/2026-11-03/">puntata del 3 novembre</a>).</figcaption></figure>')


def _numeri(it):
    celle = ''.join(f'<div><dt>{n}</dt><dd>{html.escape(t)}</dd></div>' for n, t in it['celle'])
    barra = ''.join(f'<span style="flex:{v} 1 0;background:{c}"></span>' for _, v, c in it['testi'])
    leg = ''.join(f'<li><i style="background:{c}"></i>{html.escape(n)} <b>{v}</b></li>' for n, v, c in it['testi'])
    return (f'<figure class="fm-num" role="group" aria-label="Box: {html.escape(it["titolo"])}"><div class="testa"><div><span class="occhiello">I numeri</span><h3>{html.escape(it["titolo"])}</h3>'
            f'<p class="sotto">{html.escape(it["sotto"])}</p></div><dl>{celle}</dl></div>'
            f'<div class="testi"><h4>{html.escape(it["testi_titolo"])}<small>{html.escape(it["testi_sotto"])}</small></h4><div>'
            f'<div class="barra" role="img" aria-label="{html.escape(", ".join(f"{n} {v}" for n, v, _ in it["testi"]))}">{barra}</div><ul class="leg">{leg}</ul></div></div>'
            f'<figcaption>{html.escape(it["nota"])}<span class="fonte">{html.escape(it["fonte"])}</span></figcaption></figure>')


def _cronologia(it):
    li = ''
    for v in it['voci']:
        d, testo = v[0], v[1]
        punt = v[2] if len(v) > 2 else None
        forte = len(v) > 3 and v[3]
        t = html.escape(typo(testo), quote=False)
        if punt:
            t = f'<a href="/filo/{punt}/">{t}</a>'
        li += (f'<li{" class=\"forte\"" if forte else ""}><time datetime="{d}">{int(d[8:])} {MESI[int(d[5:7]) - 1][:3]}</time>'
               f'<span>{t}</span></li>')
    return (f'<figure class="fm-graf fm-cron" role="group" aria-label="Box: {html.escape(it["titolo"])}"><span class="occhiello">{html.escape(it.get("occhiello", "La cronologia"))}</span>'
            f'<h3>{html.escape(it["titolo"])}</h3><p class="sotto">{html.escape(typo(it["sotto"]), quote=False)}</p>'
            f'<ol>{li}</ol><figcaption>{html.escape(it["fonte"])}</figcaption></figure>')

def _inserto(it, video_ld):
    t = it['tipo']
    if t == 'citazione':
        return (f'<figure class="fm-cit"><blockquote><p>{html.escape(typo(chr(34) + it["testo"] + chr(34)), quote=False)}</p></blockquote>'
                f'<figcaption><cite>{html.escape(it["fonte"])}</cite></figcaption></figure>')
    if t == 'foto':
        w, h = _img_dim(it['file'])
        g = _grande(it['file'])
        gw, gh = _img_dim(g)
        cap = html.escape(typo(it['didascalia']), quote=False)
        cr = f' <span class="fm-cr">Foto {html.escape(it["credito"])}</span>' if it.get('credito') else ''
        rimando = f' <a href="/filo/{it["puntata"]}/">La puntata</a>' if it.get('puntata') else ''
        return (f'<figure class="fm-fig{" largo" if it.get("largo") else ""}">'
                f'<button type="button" data-grande="/img/filo/{g}" data-cap="{html.escape(typo(it["didascalia"]))}" aria-label="Ingrandisci la foto">'
                f'<img src="/img/filo/{it["file"]}" srcset="/img/filo/{it["file"]} {w}w, /img/filo/{g} {gw}w" sizes="(max-width: 760px) 100vw, {"1024px" if it.get("largo") else "736px"}" width="{w}" height="{h}" alt="{html.escape(it["didascalia"])}" loading="lazy"></button>'
                f'<figcaption>{cap}.{cr}{rimando}</figcaption></figure>')
    if t == 'video':
        vid, tit = it['id'], it['titolo']
        video_ld.append({"@type": "VideoObject", "name": tit, "description": it['descrizione'],
                         "thumbnailUrl": f'https://i.ytimg.com/vi/{vid}/hqdefault.jpg', "uploadDate": it['data'],
                         "embedUrl": f'https://www.youtube-nocookie.com/embed/{vid}', "url": f'https://www.youtube.com/watch?v={vid}',
                         "publisher": {"@type": "Organization", "name": "Vatican News"}})
        return (f'<figure class="fm-video"><div class="schermo"><button type="button" data-id="{vid}" data-titolo="{html.escape(tit)}" aria-label="Guarda il video: {html.escape(tit)}">'
                f'<img src="https://i.ytimg.com/vi/{vid}/hqdefault.jpg" alt="" loading="lazy" width="480" height="360">'
                f'<span class="play"><i></i>{html.escape(typo(tit), quote=False)}</span></button></div>'
                f'<figcaption>Video Vatican News, {data_it(it["data"])}. Si carica da YouTube solo al clic. <a href="https://www.youtube.com/watch?v={vid}">Apri su YouTube</a></figcaption></figure>')
    if t == 'grafico':
        return _grafico()
    if t == 'numeri':
        return _numeri(it)
    if t == 'cronologia':
        return _cronologia(it)
    return ''


def _galleria(puntate, mese, nome):
    voci = [p for p in sorted(puntate, key=lambda p: p['data']) if p['data'].startswith(mese) and p.get('foto') and p['data'] not in ('2026-11-18',)]
    li = ''
    for p in voci:
        g = int(p['data'][8:])
        li += (f'<li><a href="{p["url"]}"><img src="/img/filo/{p["foto"]}" alt="" loading="lazy" width="320" height="213"{fuoco(p)}>'
               f'<time datetime="{p["data"]}">{g} {MESI[int(mese[5:]) - 1][:3]}</time><span>{html.escape(taglia(p["titolo_txt"], 90))}</span></a></li>')
    crediti = {}
    for p in voci:
        crediti.setdefault(p.get('credito') or 'Vatican Media', []).append(str(int(p['data'][8:])))
    princ = max(crediti, key=lambda k: len(crediti[k]))
    altri = ' '.join(f'{" e ".join(gg)} {MESI[int(mese[5:]) - 1]}: {html.escape(k)}.' for k, gg in crediti.items() if k != princ)
    cr = f'Foto {html.escape(princ)}.' + (f' {altri}' if altri else '')
    return (f'<section class="fm-gal" aria-labelledby="gal-t"><h2 id="gal-t">{nome.capitalize()}, giorno per giorno</h2>'
            f'<p class="sotto">Le puntate del filo del giorno da cui nasce questo editoriale. Ogni immagine apre la puntata.</p>'
            f'<ol>{li}</ol><p class="crediti">{cr}</p></section>')


def _condividi(url, titolo):
    u = urllib.parse.quote(url, safe='')
    t = urllib.parse.quote(titolo, safe='')
    voci = [('linkedin', f'https://www.linkedin.com/sharing/share-offsite/?url={u}', 'Condividi su LinkedIn'),
            ('x', f'https://x.com/intent/post?url={u}&text={t}', 'Condividi su X'),
            ('whatsapp', f'https://wa.me/?text={t}%20{u}', 'Condividi su WhatsApp'),
            ('mail', f'mailto:?subject={t}&body={u}', 'Invia per email')]
    a = ''.join(f'<a href="{h}" aria-label="{lab}" title="{lab}" rel="noopener" target="_blank">{ICONE[k]}</a>' if k != 'mail'
                else f'<a href="{h}" aria-label="{lab}" title="{lab}">{ICONE[k]}</a>' for k, h, lab in voci)
    return f'<div class="fm-share">{a}<button type="button" class="fm-copia" aria-label="Copia il link" title="Copia il link">{ICONE["link"]}</button></div>'


def filo_mese(puntate):
    import urllib.parse
    globals()['urllib'] = urllib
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
        minuti = max(1, round(len(testo_piano.split()) / 200))
        video_ld = []
        ins = {}
        for dopo, it in v.get('inserti', []):
            ins.setdefault(dopo, []).append(it)
        corpo = ''
        for k, par in enumerate(paras):
            corpo += f'<p>{par}</p>\n'
            for it in ins.get(k, []):
                corpo += (_viaggio(v) if it['tipo'] == 'viaggio' else _inserto(it, video_ld)) + '\n'
        hero = ''
        grande = None
        if v.get('foto'):
            w, h = _img_dim(v['foto'])
            grande = _grande(v['foto'])
            gw, gh = _img_dim(grande)
            cap = html.escape(typo(v.get('didascalia', '')), quote=False) + (f'. Foto {html.escape(v["credito"])}' if v.get('credito') else '')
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
            vic = '<nav class="vicine" aria-label="Mesi vicini">'
            vic += f'<a href="/filo/mese/{prec["slug"]}/" rel="prev"><span class="label">← Mese precedente</span>{html.escape(prec["titolo"])}</a>' if prec else '<span></span>'
            vic += f'<a href="/filo/mese/{succ["slug"]}/" rel="next" style="text-align:right"><span class="label">Mese successivo →</span>{html.escape(succ["titolo"])}</a>' if succ else '<span></span>'
            vic += '</nav>'
        n_punt = sum(1 for p in puntate if p['data'].startswith(v['mese']))
        bric, bld = _briciole([('Home', '/'), (SERIE, '/filo/'), ('Il filo del mese', '/filo/mese/'), (nome.capitalize(), None)])
        body = f'''<div class="fm-progress" aria-hidden="true"></div>
<div class="wrap">
  <main id="contenuto" class="pagina">
    {bric}
    <article>
      {hero}
      <header class="fm-testa">
        <span class="label gold"><a href="/filo/mese/">{SERIE_MESE}</a> · <time datetime="{v["mese"]}">{nome}</time></span>
        <h1>{html.escape(v["titolo"])}</h1>
        <p class="fm-dek">{html.escape(typo(v["sommario"]), quote=False)}</p>
        <div class="fm-meta"><p class="firma-art">di <a href="/" rel="author">Riccardo Benotti</a></p><time datetime="{v["pubblicato"]}">{data_it(v["pubblicato"][:10])}</time><span>{minuti} minuti di lettura</span>{_condividi(SITE + path, v["titolo"])}</div>
      </header>
      <div class="fm-corpo">
{corpo}      </div>
      <div class="filo-chiusa">{CHIUSA}</div>
      {_galleria(puntate, v["mese"], nome)}
      <div class="meta puntata-meta"><a href="{_mese_url(v["mese"] + "-01")}">Le {n_punt} puntate di {nome}</a><a href="/filo/mese/">Tutti gli editoriali del mese</a><a href="/filo/">Il filo del giorno</a></div>
    </article>
    {vic}
  </main>
</div>
<dialog class="fm-lb" aria-label="Foto ingrandita"><button type="button" aria-label="Chiudi">×</button><figure><img src="" alt=""><figcaption></figcaption></figure></dialog>
{JS_MESE}'''
        img_url = SITE + '/img/filo/' + grande if grande else SITE + '/img/og-2.jpg'
        art = {"@type": "AnalysisNewsArticle", "@id": SITE + path + '#articolo', "headline": v['titolo'],
               "alternativeHeadline": f'Papa Leone XIV, {nome}', "description": typo(v['sommario']), "abstract": typo(v['sommario']),
               "datePublished": v['pubblicato'], "dateModified": v.get('modificato', v['pubblicato']),
               "inLanguage": "it", "url": SITE + path, "mainEntityOfPage": SITE + path,
               "wordCount": len(testo_piano.split()), "timeRequired": f'PT{minuti}M', "articleSection": SERIE_MESE,
               "author": {"@type": "Person", "@id": SITE + "/#riccardo-benotti", "name": "Riccardo Benotti", "url": SITE + "/"},
               "publisher": {"@id": SITE + "/#riccardo-benotti"}, "isPartOf": {"@id": SITE + "/filo/mese/#serie"}, "about": LEONE_LD,
               "temporalCoverage": f'{v["mese"]}-01/{v["mese"]}-{monthrange(int(v["mese"][:4]), int(v["mese"][5:]))[1]:02d}',
               "keywords": f'Leone XIV, papa Leone XIV, {nome}, {SERIE_MESE}, Santa Sede' + (', ' + v['parole_chiave'] if v.get('parole_chiave') else ''),
               "image": [img_url] + [SITE + '/img/filo/' + _grande(it['file']) for _, it in v.get('inserti', []) if it['tipo'] == 'foto'],
               "isBasedOn": [{"@id": SITE + p['url'] + '#articolo'} for p in puntate if p['data'].startswith(v['mese'])]}
        if video_ld:
            art["video"] = video_ld
        if v.get('menzioni'):
            art["mentions"] = [{"@type": t, "name": n, "sameAs": f'https://www.wikidata.org/wiki/{q}'} for n, q, t in v['menzioni']]
        extra = (f'<meta property="article:published_time" content="{v["pubblicato"]}">\n'
                 f'<meta property="article:author" content="{SITE}/">\n<meta property="article:section" content="{SERIE_MESE}">\n'
                 + (f'<meta property="og:image:width" content="{gw}">\n<meta property="og:image:height" content="{gh}">\n' if grande else '')
                 + (f'<link rel="preload" as="image" imagesrcset="{srcset}" imagesizes="100vw">\n' if grande else '') + CSS_MESE)
        _pagina(v.get('seo') or f'Papa Leone XIV, {nome}: {v["titolo"]} | Il filo del mese', taglia(typo(v.get('descrizione_seo') or v['sommario']), 158), path, body,
                [art, serie, bld], og_type='article', img=('filo/' + grande) if grande else None, extra=extra,
                alt=[('it', path), ('x-default', path)])
        urls.append((path, (v.get('modificato') or v['pubblicato'])[:10], ('filo/' + grande) if grande else None))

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
    urls.append(('/filo/mese/', max((x.get('modificato') or x['pubblicato']) for x in voci)[:10]))
    return urls
