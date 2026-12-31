# «Leone, il filo dell'anno»: l'editoriale di fine anno, uno solo, con la foto di apertura a tutta pagina.
# Dati in data/anno.json (il più recente in cima), testi nelle tre lingue nella stessa voce. Eseguito da build.py dopo mese.py,
# di cui usa le funzioni (paragrafi con i rimandi alle puntate, condivisione, ingrandimento delle foto).
# «in_apertura»: true mette l'editoriale in cima alle tre home. Per toglierlo dalla home basta false: la pagina resta.
ANNO_T = {
 'it': {'base': '/filo/anno/', 'serie': 'Leone, il filo dell’anno', 'cosa': 'il filo dell’anno', 'nome': 'Leone', 'leggi': 'Leggi l’editoriale',
        'mesi_t': 'I dodici mesi del {}', 'mesi_s': 'Per ogni mese un editoriale, con le puntate da cui nasce.', 'mesi_n': 'Gli editoriali da gennaio a novembre e le puntate di dicembre.', 'mesi_dic': 'Le {} puntate di dicembre',
        'fonti_t': 'I testi del Papa citati', 'fonti_s': 'Tutti sul sito della Santa Sede.', 'lingua_it': '', 'lettera': 'La lettera della domenica'},
 'en': {'base': '/en/filo/year/', 'serie': 'Leo, the Thread of the Year', 'cosa': 'the Thread of the Year', 'nome': 'Leo', 'leggi': 'Read the editorial',
        'mesi_t': 'The twelve months of {}', 'mesi_s': 'An editorial for each month, with the instalments from which it grew.', 'mesi_n': 'The editorials from January to November and the December instalments.', 'mesi_dic': 'The {} instalments of December',
        'fonti_t': 'The Pope’s texts quoted here', 'fonti_s': 'All on the website of the Holy See.', 'lingua_it': 'in Italian', 'lettera': ''},
 'es': {'base': '/es/filo/anual/', 'serie': 'León, el hilo del año', 'cosa': 'el hilo del año', 'nome': 'León', 'leggi': 'Leer el editorial',
        'mesi_t': 'Los doce meses de {}', 'mesi_s': 'Un editorial por cada mes, con las entregas de las que nace.', 'mesi_n': 'Los editoriales de enero a noviembre y las entregas de diciembre.', 'mesi_dic': 'Las {} entregas de diciembre',
        'fonti_t': 'Los textos del Papa citados', 'fonti_s': 'Todos en la web de la Santa Sede.', 'lingua_it': 'en italiano', 'lettera': ''},
}
ANNO_EN, ANNO_ES = {}, {}

# Copertina: la stessa in home e nella pagina. Su schermi larghi il titolo sta sulla foto, a sinistra, dove l'immagine è più scura;
# sul telefono la foto è un altro ritaglio, in piedi, e sfuma nel fondo blu del testo.
CSS_COPERTINA = '''<style>
section.an-cop,header.an-cop{padding:0;margin:0;border:0}
.an-cop{position:relative;background:#101C2A;color:#F3F1EC;overflow:hidden;isolation:isolate}
.an-cop picture{display:block}
.an-cop img{display:block;width:100%;height:100%;object-fit:cover}
.an-in{max-width:74rem;margin:0 auto;padding:0 max(16px,env(safe-area-inset-right,0px)) 0 max(16px,env(safe-area-inset-left,0px))}
.an-serie{display:flex;align-items:center;gap:0.7rem;margin:0;font-family:var(--display);font-style:italic;font-weight:400;font-size:clamp(1.25rem,2vw,1.6rem);line-height:1.15;color:#E3C67F}
.an-serie .filo-nodo{width:2.4rem}
.an-serie .filo-nodo path{stroke:#E3C67F}
.an-serie a{color:inherit;text-decoration:none}
.an-cop h1,.an-cop h2{font-family:var(--display);font-weight:600;color:#fff;letter-spacing:-0.022em;line-height:0.98;margin:0;text-wrap:balance;border:0;padding:0}
.an-cop h2 a{color:inherit;text-decoration:none}
.an-dek{font-family:var(--display);margin:0;color:#F3F1EC;text-wrap:balance}
.an-vai{display:inline-flex;align-items:center;gap:0.55rem;font-weight:700;font-size:1.02rem;color:#101C2A;background:#E3C67F;border-radius:3px;padding:0.72rem 1.15rem;text-decoration:none}
.an-vai:hover{background:#F0DCA6}
.an-cop a:focus-visible{outline:3px solid #fff;outline-offset:3px}
.an-cr{font-size:0.8rem;line-height:1.4;color:#C9D2DA;margin:0}
.an-home h2 a::after{content:"";position:absolute;inset:0;z-index:1}
.an-home .an-vai,.an-home .an-serie a{position:relative;z-index:2}
@media (min-width:761px){
 .an-cop{height:clamp(33rem,min(78vh,46vw),64rem)}
 .an-home{height:clamp(31rem,min(72vh,44vw),62rem)}
 .an-cop picture{position:absolute;inset:0;z-index:-2}
 .an-cop img{object-position:50% 12%}
 .an-cop::before{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(90deg,rgba(11,20,31,.94) 0%,rgba(11,20,31,.88) 26%,rgba(11,20,31,.62) 40%,rgba(11,20,31,.12) 54%,rgba(11,20,31,0) 64%)}
 .an-in{height:100%;display:flex;flex-direction:column;justify-content:center;gap:clamp(1rem,2.2vh,1.5rem);align-items:flex-start}
 .an-cop h1,.an-cop h2{font-size:clamp(3.1rem,6.3vw,5.5rem);max-width:6.6em}
 html[lang=en] .an-cop h1,html[lang=en] .an-cop h2{font-size:clamp(2.7rem,5.35vw,4.8rem)}
 .an-dek{font-size:clamp(1.12rem,1.55vw,1.32rem);line-height:1.45;max-width:24em}
 .an-cr{position:absolute;right:max(16px,env(safe-area-inset-right,0px));bottom:0.7rem;color:#fff;text-shadow:0 0 6px rgba(0,0,0,.85),0 0 2px rgba(0,0,0,.9);z-index:2}
}
@media (min-width:1900px){
 .an-cop h1,.an-cop h2{font-size:6.6rem}
 html[lang=en] .an-cop h1,html[lang=en] .an-cop h2{font-size:5rem}
 .an-dek{font-size:1.5rem}
}
@media (max-width:760px){
 .an-cop picture{position:relative;height:min(112vw,66vh)}
 .an-cop picture::after{content:"";position:absolute;inset:auto 0 -1px;height:34%;background:linear-gradient(180deg,rgba(16,28,42,0),#101C2A)}
 .an-cop img{object-position:50% 12%}
 .an-in{position:relative;z-index:1;margin-top:-2.6rem;padding-bottom:1.5rem;display:grid;gap:0.85rem;justify-items:start}
 .an-cop h1,.an-cop h2{font-size:clamp(2.7rem,13.4vw,3.7rem)}
 .an-dek{font-size:1.12rem;line-height:1.45}
}
</style>
'''

CSS_ANNO = '''<style>
.an-pag{max-width:none;padding-top:0}
.an-barra{margin:1.5rem 0 2.6rem}
.an-barra .briciole{margin:0 0 1rem}
.an-corpo{font-family:var(--display);font-size:clamp(1.2rem,1.5vw,1.32rem);line-height:1.62}
.an-col{max-width:41rem;margin-left:auto;margin-right:auto}
.an-corpo>p{max-width:41rem;margin:0 auto 1.35em;hanging-punctuation:first}
.an-corpo>p:first-of-type::first-letter{font-size:4.7em;line-height:0.8;padding:0.07em 0.1em 0 0}
.an-corpo strong{font-weight:680}
.an-corpo a{color:inherit;text-decoration-color:var(--oro);text-decoration-thickness:1px;text-underline-offset:0.2em}
.an-corpo a:hover{color:var(--oro)}
.an-foto{margin:3.2rem 0;font-family:var(--body)}
.an-foto button{display:block;width:100%;padding:0;border:0;background:none;cursor:zoom-in}
.an-foto img{display:block;width:100%;height:auto}
.an-foto figcaption{font-size:0.88rem;line-height:1.45;color:var(--ink-soft);margin-top:0.6rem}
.an-foto.larga,.an-foto.coppia,.an-mesi,.an-fonti{width:min(100vw - 2rem,72rem);margin-left:50%;transform:translateX(-50%)}
.an-foto.larga img,.an-foto.coppia img{border-radius:3px}
.an-foto.piena{width:100vw;margin-left:calc(50% - 50vw)}
.an-foto.piena img{border-radius:0;height:min(86vh,58vw);object-fit:cover}
.an-foto.piena figcaption{max-width:74rem;margin-left:auto;margin-right:auto;padding:0 max(16px,env(safe-area-inset-left,0px))}
.an-foto.coppia .due{display:grid;grid-template-columns:1fr 1fr;gap:1rem}
.an-foto.coppia figure{margin:0}
.an-fine{margin-bottom:2.2rem}
section.an-mesi{margin-top:2.4rem;padding:1.5rem 0 0;border-top:2px solid var(--ink)}
.an-mesi h2,.an-fonti h2{font-family:var(--display);font-weight:600;font-size:clamp(1.6rem,3vw,2.1rem);line-height:1.15;margin:0 0 0.25rem;border:0;padding:0;color:var(--ink)}
.an-mesi .sotto,.an-fonti .sotto{color:var(--ink-soft);margin:0 0 1.2rem}
.an-fonti .sotto{margin-bottom:0.7rem}
.an-mesi ol{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:1.7rem 0}
.an-mesi li{position:relative;padding-top:1.5rem}
.an-mesi li::before{content:"";position:absolute;left:0;right:0;top:0.42rem;height:1px;background:var(--oro)}
.an-mesi li:first-child::before{left:0.3rem}
.an-mesi li:last-child::before{right:1rem}
.an-mesi li::after{content:"";position:absolute;left:0;top:0.12rem;width:0.62rem;height:0.62rem;border-radius:50%;background:var(--oro)}
.an-mesi a{display:block;margin-right:1rem;text-decoration:none;color:var(--ink)}
.an-mesi img{display:block;width:100%;height:auto;aspect-ratio:3/2;object-fit:cover;border-radius:3px;transition:filter .2s}
.an-mesi a:hover img{filter:brightness(1.08)}
.an-mesi span{display:block;font-family:var(--display);font-size:1.12rem;line-height:1.25;margin-top:0.6rem;text-wrap:balance}
.an-mesi a:hover span{text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:0.16em}
section.an-fonti{margin-top:2.6rem;padding:1.4rem 1.6rem 1.5rem;background:var(--paper-alt);border-top:3px solid var(--oro);border-radius:0 0 4px 4px}
.an-fonti ul{list-style:none;margin:0;padding:0;columns:2;column-gap:2.6rem;font-size:0.95rem;line-height:1.45}
.an-fonti li{break-inside:avoid;padding:0.42rem 0;display:grid;grid-template-columns:6.6rem minmax(0,1fr);gap:0.7rem}
.an-fonti time{color:var(--oro);font-weight:600;font-size:0.88rem;padding-top:0.05rem}
.an-pag .puntata-meta{margin-top:2.4rem}
@media (max-width:760px){
 .an-barra{margin:1.1rem 0 1.7rem}
 .an-corpo{font-size:1.17rem;line-height:1.58}
 .an-foto{margin:2.1rem 0}
 .an-foto.larga,.an-foto.coppia{width:100vw;margin-left:calc(50% - 50vw);transform:none}
 .an-foto.larga img,.an-foto.coppia img{border-radius:0}
 .an-foto.larga figcaption,.an-foto.coppia figcaption{padding:0 16px}
 .an-foto.piena img{height:auto;aspect-ratio:4/5;object-position:var(--tel,50% 50%)!important}
 .an-foto.coppia .due{grid-template-columns:1fr;gap:1.1rem}
 .an-mesi ol{grid-template-columns:repeat(2,minmax(0,1fr));gap:1.3rem 0}
 .an-mesi a{margin-right:0.8rem}
 .an-mesi span{font-size:1.02rem}
 section.an-fonti{padding:1.1rem 1rem 1.2rem}
 .an-fonti ul{columns:1}
 .an-fonti li{grid-template-columns:6.1rem minmax(0,1fr)}
}
</style>
'''


def _nodo():
    return re.search(r'<svg class="filo-nodo".*?</svg>', (SRC / 'body_it.html').read_text(), flags=re.S).group(0)


def _anno_img(v, alt, prio=True):
    """Foto di apertura: ritaglio orizzontale per gli schermi larghi, verticale per il telefono (file <hero>-<larghezza> e <hero>-v-<larghezza>)."""
    h = v['hero']
    larg = [x for x in (800, 1200, 1600, 2400) if (PUB / 'img' / 'filo' / f'{h}-{x}.webp').exists()]
    vert = [x for x in (800, 1200) if (PUB / 'img' / 'filo' / f'{h}-v-{x}.webp').exists()]
    sl = ', '.join(f'/img/filo/{h}-{x}.webp {x}w' for x in larg)
    sv = ', '.join(f'/img/filo/{h}-v-{x}.webp {x}w' for x in vert)
    w, hh = _img_dim(f'{h}-1600.webp')
    pic = (f'<picture><source media="(max-width: 760px)" srcset="{sv}" sizes="100vw">'
           f'<img src="/img/filo/{h}-1600.webp" srcset="{sl}" sizes="100vw" width="{w}" height="{hh}" alt="{html.escape(alt)}" fetchpriority="high"></picture>')
    pre = (f'<link rel="preload" as="image" media="(min-width: 761px)" imagesrcset="{sl}" imagesizes="100vw">\n'
           f'<link rel="preload" as="image" media="(max-width: 760px)" imagesrcset="{sv}" imagesizes="100vw">\n')
    return pic, pre


def _copertina(v, lang, home=False):
    A, t = ANNO_T[lang], v[lang]
    url = f'{A["base"]}{v["anno"]}/'
    pic, pre = _anno_img(v, t['didascalia'])
    serie = f'{A["nome"]}, {A["cosa"]}'
    cr = f'{TXT[lang]["foto"]} {html.escape(v["credito"])}'
    dek = html.escape(typo(t['sommario']), quote=False)
    if home:
        # in home: la prima parte del sommario, senza l'ultima frase, che resta nella pagina
        corto = html.escape(typo(re.split(r'(?<=[.])\s+(?=(?:E che|And who|Y que)\b)', t['sommario'])[0]), quote=False)
        dentro = (f'<p class="an-serie">{_nodo()}<span>{serie}</span></p><h2><a href="{url}">{html.escape(typo(t["titolo"]))}</a></h2>'
                  f'<p class="an-dek">{corto}</p><a class="an-vai" href="{url}">{A["leggi"]} <span aria-hidden="true">→</span></a>'
                  f'<p class="an-cr">{cr}</p>')
        return f'<section class="an-cop an-home" aria-label="{serie}">{pic}<div class="an-in">{dentro}</div></section>\n', pre
    dentro = (f'<p class="an-serie">{_nodo()}<span>{serie}</span></p><h1>{html.escape(typo(t["titolo"]))}</h1><p class="an-dek">{dek}</p><p class="an-cr">{cr}</p>')
    return f'<header class="an-cop">{pic}<div class="an-in">{dentro}</div></header>\n', pre


def anno_home(lang):
    """Copertina dell'editoriale dell'anno in cima alla home, finché in data/anno.json c'è «in_apertura»: true. (html, stili)"""
    f = ROOT / 'data' / 'anno.json'
    voci = [v for v in json.loads(f.read_text()) if v.get('in_apertura') and lang in v] if f.exists() else []
    if not voci:
        return '', ''
    h, pre = _copertina(voci[0], lang, home=True)
    return h, pre + CSS_COPERTINA


def _anno_foto(v, lang, tipo, files, fuoco_, ultima):
    T, t = TXT[lang], v[lang]

    larga_f, _, tel = fuoco_.partition(' | ')  # «x y | x y»: punto di ritaglio su computer e, dopo la barra, su telefono

    def una(nome, sizes):
        larg = [(x, f'{nome}-{x}.webp') for x in (800, 1200, 1600, 2400) if (PUB / 'img' / 'filo' / f'{nome}-{x}.webp').exists()]
        if (PUB / 'img' / 'filo' / f'{nome}.webp').exists():
            larg.insert(0, (_img_dim(f'{nome}.webp')[0], f'{nome}.webp'))
        grande = f'{nome}-1600.webp' if any(x == 1600 for x, _ in larg) else larg[-1][1]
        w, h = _img_dim(grande)
        cap = t['didascalie'][nome]
        st = f' style="object-position:{larga_f}{";--tel:" + tel if tel else ""}"' if fuoco_ else ''
        return (f'<button type="button" data-grande="/img/filo/{grande}" data-cap="{html.escape(typo(cap))}" aria-label="{T["ingr"]}">'
                f'<img src="/img/filo/{larg[0][1]}" srcset="{", ".join(f"/img/filo/{n} {x}w" for x, n in larg)}" sizes="{sizes}" width="{w}" height="{h}"{st} '
                f'alt="{html.escape(cap)}" loading="lazy" decoding="async"></button>',
                f'<figcaption>{html.escape(typo(cap), quote=False)}. <span class="fm-cr">{T["foto"]} {html.escape(v["credito"])}</span></figcaption>')
    cls = f'fm-fig an-foto {tipo}{" an-fine" if ultima else ""}'
    if tipo == 'coppia':
        return f'<div class="{cls}"><div class="due">' + ''.join('<figure>' + ''.join(una(n, '(max-width: 760px) 100vw, 36rem')) + '</figure>' for n in files) + '</div></div>'
    return f'<figure class="{cls}">' + ''.join(una(files[0], '100vw' if tipo == 'piena' else '(max-width: 760px) 100vw, 72rem')) + '</figure>'


def _anno_mesi(v, lang, puntate):
    """I dodici mesi: gli editoriali del filo del mese usciti in questa lingua; per i mesi senza editoriale, le puntate."""
    A = ANNO_T[lang]
    voci = {m['mese']: m for m in json.loads((ROOT / 'data' / 'mese.json').read_text())}
    li = ''
    for n in range(1, 13):
        k = f'{v["anno"]}-{n:02d}'
        m = voci.get(k)
        punt = [p for p in puntate if p['data'].startswith(k)]
        if m:
            tit, url = (m['titolo'], f'/filo/mese/{m["slug"]}/') if lang == 'it' else (None, None)
            if lang != 'it' and k in MESE_LINK[lang]:
                url, tit = MESE_LINK[lang][k]
            img, fc = f'{m["hero"]}-800.webp', m.get('hero_fuoco') or '50% 30%'
        if not m or not url:
            url = {'it': _mese_url(k + '-01'), 'en': f'/en/filo/{v["anno"]}/{n:02d}/', 'es': f'/es/filo/{v["anno"]}/{n:02d}/'}[lang]
            q = {'it': len(punt), 'en': sum(p['slug'] in EN_MAP for p in punt), 'es': sum(p['slug'] in ES_MAP for p in punt)}[lang]
            if not q:
                continue
            tit = A['mesi_dic'].format(q) if n == 12 else _cap(_nome_mese(k, lang))
            f = next(p for p in punt if p.get('foto') and (PUB / 'img' / 'filo' / _grande(p['foto'])).exists())
            img, fc = _grande(f['foto']), f.get('fuoco') or '50% 30%'
        li += (f'<li><a href="{url}"><img src="/img/filo/{img}" alt="" width="800" height="533" loading="lazy" decoding="async" style="object-position:{fc}">'
               f'<span>{html.escape(typo(tit))}</span></a></li>')
    return (f'<section class="an-mesi" aria-labelledby="an-mesi-t"><h2 id="an-mesi-t">{A["mesi_t"].format(v["anno"])}</h2><p class="sotto">{A["mesi_s"] if f'{v["anno"]}-12' in voci else A["mesi_n"]}</p><ol>{li}</ol></section>')


def _pagina_anno(v, lang, puntate, alt):
    A, T, t = ANNO_T[lang], TXT[lang], v[lang]
    path = f'{A["base"]}{v["anno"]}/'
    per_data = {p['slug'] for p in puntate}
    usati = set()
    paras = [_par_mese(x, [l for l in t['link'] if l[1] in per_data], usati, lang) for x in t['paragrafi']]
    persi = [l for l in t['link'] if l[1] not in usati]
    assert not persi, f'editoriale dell’anno ({lang}): rimandi senza aggancio nel testo {persi}'
    piano = ' '.join(x.replace('**', '') for x in t['paragrafi'])
    minuti = max(1, round(len(piano.split()) / 200))
    foto = {f[0]: f[1:] for f in v['foto']}
    corpo = ''
    for k, par in enumerate(paras):
        corpo += f'<p>{par}</p>\n'
        if k in foto:
            corpo += _anno_foto(v, lang, *foto[k], ultima=k == len(paras) - 1) + '\n'
    cop, pre = _copertina(v, lang)
    bric, bld = _briciole([(T['home_lab'], T['home']), (T['serie_giorno'], T['filo']), (_cap(A['cosa']) + ' ' + v['anno'], None)], T['bric_aria'])
    fonti = ''
    for quando, titolo, url, ll in t['fonti']:
        extra_l = f' <span class="fm-cr">({A["lingua_it"]})</span>' if ll != lang else ''
        fonti += f'<li><time>{html.escape(quando)}</time><span><a href="{url}"{f" hreflang={chr(34)}{ll}{chr(34)}" if ll != lang else ""}>{html.escape(titolo)}</a>{extra_l}</span></li>'
    nota = ''
    if lang != 'it':
        nota = f'\n      <p class="nota-trad an-col">{NOTA_MESE[lang].format(it=ANNO_T["it"]["base"] + v["anno"] + "/")} {html.escape(t["nota"])}</p>'
    lettera = f'<a href="/newsletter/">{A["lettera"]}</a>' if A['lettera'] else ''
    body = f'''<div class="fm-progress" aria-hidden="true"></div>
<main id="contenuto" class="an-pag">
<article>
{cop}<div class="wrap">
      <div class="an-barra an-col">
        {bric}
        <div class="fm-meta"><p class="firma-art">{T["di"]} <a href="{T["home"]}" rel="author">Riccardo Benotti</a></p><time datetime="{v["pubblicato"]}">{_data_mese(v["pubblicato"][:10], lang)}</time><span>{T["min"].format(minuti)}</span><div class="fm-azioni"><!--lingue-->{_condividi(SITE + path, t["titolo"], lang)}</div></div>
      </div>
      <div class="fm-corpo an-corpo">
{corpo}      </div>{nota}
      <div class="filo-chiusa">{CHIUSA}</div>
      {_anno_mesi(v, lang, puntate)}
      <section class="fonti an-fonti" aria-labelledby="an-fonti-t"><h2 id="an-fonti-t">{A["fonti_t"]}</h2><p class="sotto">{A["fonti_s"]}</p><ul>{fonti}</ul></section>
      <div class="meta puntata-meta"><a href="{T["base"]}">{T["tutti"]}</a><a href="{T["filo"]}">{T["giorno"]}</a>{lettera}</div>
</div>
</article>
</main>
<dialog class="fm-lb" aria-label="{T["foto_ingr"]}"><button type="button" aria-label="{T["chiudi"]}">×</button><figure><img src="" alt=""><figcaption></figcaption></figure></dialog>
{JS_MESE.replace("__COPIATO__", T["copiato"])}'''
    leone = {'it': LEONE_LD, 'en': LEONE_LD_EN, 'es': LEONE_LD_ES}[lang]
    immagini = [f'{SITE}/img/filo/{v["hero"]}-2400.webp', f'{SITE}/img/{v["hero"]}-og.jpg'] + [
        f'{SITE}/img/filo/{n}-1600.webp' if (PUB / 'img' / 'filo' / f'{n}-1600.webp').exists() else f'{SITE}/img/filo/{n}-1200.webp' for f in v['foto'] for n in f[2]]
    art = {"@type": "AnalysisNewsArticle", "@id": SITE + path + '#articolo', "headline": typo(t['titolo']),
           "alternativeHeadline": t['seo'].split(' | ')[0], "description": typo(t['descrizione_seo']), "abstract": typo(t['sommario']),
           "datePublished": v['pubblicato'], "dateModified": v['modificato'], "inLanguage": lang, "url": SITE + path, "mainEntityOfPage": SITE + path,
           "wordCount": len(piano.split()), "timeRequired": f'PT{minuti}M', "articleSection": A['serie'],
           "author": {"@type": "Person", "@id": SITE + "/#riccardo-benotti", "name": "Riccardo Benotti", "url": SITE + "/"},
           "publisher": {"@id": SITE + "/#riccardo-benotti"}, "about": leone, "temporalCoverage": f'{v["anno"]}-01-01/{v["anno"]}-12-31',
           "keywords": t['parole_chiave'], "image": immagini, "citation": [u for _, _, u, _ in t['fonti']],
           "isBasedOn": [{"@id": SITE + p + '#articolo'} for p in
                         ([MESE_LINK[lang][k][0] for k in sorted(MESE_LINK[lang]) if k.startswith(v['anno'])] if lang != 'it'
                          else [f'/filo/mese/{m["slug"]}/' for m in json.loads((ROOT / 'data' / 'mese.json').read_text()) if m['mese'].startswith(v['anno'])])],
           "mentions": [{"@type": ty, "name": n, "sameAs": f'https://www.wikidata.org/wiki/{q}'} for n, q, ty in v['menzioni']]}
    it_art = {"@id": f'{SITE}{ANNO_T["it"]["base"]}{v["anno"]}/#articolo'}
    if lang == 'it':
        art["workTranslation"] = [{"@id": f'{SITE}{ANNO_T[l]["base"]}{v["anno"]}/#articolo'} for l in ('en', 'es') if l in v]
    else:
        art["translationOfWork"] = it_art
        art["translator"] = {"@id": SITE + "/#riccardo-benotti"}
    did = html.escape(typo(t['didascalia']))
    extra = (f'<meta property="article:published_time" content="{v["pubblicato"]}">\n<meta property="article:modified_time" content="{v["modificato"]}">\n'
             f'<meta property="article:author" content="{SITE}/">\n<meta property="article:section" content="{A["serie"]}">\n'
             f'<meta property="og:image:alt" content="{did}">\n<meta name="twitter:image:alt" content="{did}">\n'
             + pre + CSS_MESE + CSS_COPERTINA + CSS_ANNO)
    # l'anteprima è 1200x630, come quella generale del sito: larghezza e altezza restano dichiarate
    og = f'{v["hero"]}-og.jpg'
    desc = taglia(typo(t['descrizione_seo']), 158)
    f = {'it': _pagina, 'en': _pagina_en, 'es': _pagina_es}[lang]
    kw = {'switch': f'/en/filo/year/{v["anno"]}/' if lang == 'it' else ANNO_T['it']['base'] + v['anno'] + '/'}
    f(t['seo'], desc, path, body, [art, bld], og_type='article', img=og, extra=extra, alt=alt, **kw)
    p = PUB / path.lstrip('/') / 'index.html'
    s = p.read_text().replace(f'<meta property="og:image" content="{SITE}/img/{og}">',
                              f'<meta property="og:image" content="{SITE}/img/{og}">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">', 1)
    p.write_text(s)
    return path, v['modificato'][:10], f'filo/{v["hero"]}-2400.webp'


def filo_anno(puntate):
    f = ROOT / 'data' / 'anno.json'
    if not f.exists():
        return []
    urls = []
    ANNO_EN.clear(); ANNO_ES.clear()
    for v in json.loads(f.read_text()):
        alt = [(l, f'{ANNO_T[l]["base"]}{v["anno"]}/') for l in ('it', 'en', 'es') if l in v]
        it_u = alt[0][1]
        for l, u in alt[1:]:
            (ANNO_EN if l == 'en' else ANNO_ES)[it_u] = u
        for l, _ in alt:
            urls.append(_pagina_anno(v, l, puntate, alt + [('x-default', it_u)]))
    return urls


def riga_anno(lang):
    """Rimando all'editoriale dell'anno in testa agli elenchi degli editoriali mensili."""
    f = ROOT / 'data' / 'anno.json'
    v = json.loads(f.read_text())[0] if f.exists() else None
    if not v or lang not in v:
        return ''
    lab = {'it': 'L’editoriale dell’anno', 'en': 'The editorial of the year', 'es': 'El editorial del año'}[lang]
    return f'<p class="ultima-p"><span class="label">{lab}</span> <a href="{ANNO_T[lang]["base"]}{v["anno"]}/">{html.escape(typo(v[lang]["titolo"]))}</a></p>'
