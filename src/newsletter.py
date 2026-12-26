# Newsletter «Leone, il filo della settimana»: riquadro di iscrizione, pagina /newsletter/ e informativa.
# L'elenco è una mailing list della posta Aruba del dominio. Ci si iscrive con una mail: il pulsante della pagina apre un messaggio già indirizzato a
# <lista>-subscribe@, Aruba chiede conferma e chi risponde è iscritto. Nel sito non ci sono moduli o servizi esterni.
import os

NL = json.loads((ROOT / 'data' / 'newsletter.json').read_text())
NL_ON = bool(NL['attiva'] or os.environ.get('NL_PROVA'))
NL_SI = NL['lista'] + '-subscribe@riccardobenotti.it'
NL_NO = NL['lista'] + '-unsubscribe@riccardobenotti.it'
NL_NOME = 'Leone, il filo della settimana'
NL_TIT = 'Per non perdere il filo'
NL_NODO = '<svg class="nl-nodo" viewBox="0 0 56 16" aria-hidden="true" focusable="false"><path d="M1 9.5 H19 C 23 9.5 25.5 7.6 26.6 5.2 C 27.8 2.6 31.4 2.8 31.6 5.6 C 31.8 8.4 28.2 9.9 25.2 9.2 C 23 8.7 22.5 10.4 24.6 10.7 C 29 11.3 34 9.5 37 9.5 H55"/></svg>'


def newsletter_iscriviti():
    return (f'<div class="nl-azione"><a class="nl-btn" href="mailto:{NL_SI}">Iscrivetevi con una mail</a>'
            f'<ol class="nl-passi"><li>Si apre un messaggio già indirizzato. Inviatelo anche vuoto.</li><li>Vi arriva una richiesta di conferma. Rispondete e siete iscritti.</li></ol>'
            f'<p class="nl-nota">Il pulsante non apre la posta? Scrivete a <a class="nl-ind" href="mailto:{NL_SI}">{NL_SI}</a> <button class="nl-copia" type="button" data-testo="{NL_SI}" hidden>Copiate l’indirizzo</button></p></div>')


# Chi legge la posta dal browser non ha un programma che si apra con il pulsante: può copiare l'indirizzo.
NL_JS = """<script>(function(){var b=document.querySelector('.nl-copia');if(!b||!navigator.clipboard)return;b.hidden=false;var t=b.textContent,z;b.addEventListener('click',function(){navigator.clipboard.writeText(b.dataset.testo).then(function(){b.textContent='Copiato';clearTimeout(z);z=setTimeout(function(){b.textContent=t;},2500);},function(){b.textContent='Selezionate e copiate l’indirizzo';});});})();</script>
"""

# In home e in fondo alle puntate il pulsante porta alla pagina: un collegamento diretto alla posta, senza un programma impostato, non fa nulla.
NL_VAI = '<a class="nl-btn" href="/newsletter/#iscrizione">Iscrivetevi</a>'


def newsletter_box(dove, tag='h3'):
    if not NL_ON:
        return ''
    return (f'\n    <aside class="nl-box nl-{dove}" aria-labelledby="nl-t-{dove}"><div class="nl-testo"><{tag} class="nl-tit" id="nl-t-{dove}">{NL_TIT}</{tag}>{CHIUSA if dove == "home" else ""}'
            f'<p>La domenica vi scrivo una lettera sulla settimana del Papa. Dentro ci sono anche il podcast, le date da segnare e le puntate da rileggere.</p>'
            f'<p class="nl-piu"><a href="/newsletter/">Com’è fatta la newsletter</a></p></div><div class="nl-azione">{NL_VAI}<p class="nl-nota">Bastano due mail: vi spiego come.</p></div></aside>\n    ')


def newsletter_home():
    """In home, accanto al podcast: senza riquadro, con il solo pulsante."""
    if not NL_ON:
        return ''
    return (f'<div class="nl-home"><h3>{NL_TIT}</h3>'
            f'<p>La domenica vi scrivo una lettera sulla settimana del Papa, con le date da segnare e le puntate da rileggere.</p>'
            f'{NL_VAI}<p class="nl-nota">Bastano due mail: vi spiego come.</p></div>')


NL_PRIVACY = f'''<h2 id="newsletter">Newsletter</h2>
    <p>Titolare del trattamento è Riccardo Benotti, Roma, <a href="mailto:info@riccardobenotti.it">info@riccardobenotti.it</a>. Per iscriversi alla newsletter «{NL_NOME}» si manda una mail: l’indirizzo da cui parte entra nell’elenco degli iscritti e serve soltanto a spedire la newsletter. Dell’iscrizione si conserva traccia, per poter dimostrare il consenso.</p>
    <p>La base giuridica è il consenso (articolo 6, paragrafo 1, lettera a, del Regolamento UE 2016/679), dato con la mail di iscrizione e ripetuto rispondendo alla richiesta di conferma.</p>
    <p>L’elenco e gli invii stanno nella posta di questo sito, fornita da Aruba S.p.A., via San Clemente 53, Ponte San Pietro (Bergamo), che tratta i dati per conto del titolare. Gli indirizzi non vengono ceduti ad altri.</p>
    <p>La newsletter non contiene strumenti per registrare chi la apre. Le immagini si caricano da questo sito, ospitato su GitHub Pages.</p>
    <p>Per cancellarsi basta una mail a <a href="mailto:{NL_NO}">{NL_NO}</a>, indirizzo che si trova in fondo a ogni numero, e una risposta alla richiesta di conferma. La cancellazione ha effetto al più tardi entro 48 ore. Per sapere quali dati sono conservati, per correggerli o per farli eliminare si scrive a <a href="mailto:info@riccardobenotti.it">info@riccardobenotti.it</a>. Resta il diritto di presentare un reclamo al <a href="https://www.garanteprivacy.it/">Garante per la protezione dei dati personali</a>.</p>
    '''


def newsletter_privacy(body):
    """Informativa nella pagina Crediti e privacy, solo quando la newsletter è in linea."""
    if not NL_ON:
        return body
    for a, b in (('Questo sito non usa cookie, non ha moduli da compilare e non chiede dati personali.</p>', 'Questo sito non usa cookie e non ha moduli da compilare. L’unico dato personale raccolto è l’indirizzo di chi si iscrive per mail alla <a href="#newsletter">newsletter</a>.</p>'),
                 ('this site uses no cookies, has no forms and asks for no personal data.', 'this site uses no cookies and has no forms. The only personal data collected is the address of those who subscribe by email to the newsletter (in Italian), kept in this site’s Aruba mail service and used for nothing else.'),
                 ('    <p>Per qualsiasi domanda: <a', '    ' + NL_PRIVACY + '<h2>Contatti</h2>\n    <p>Per qualsiasi domanda: <a')):
        assert body.count(a) == 1, a
        body = body.replace(a, b)
    return body


def newsletter():
    if not NL_ON:
        return []
    path = '/newsletter/'
    title = 'Newsletter su papa Leone XIV: Leone, il filo della settimana'
    desc = 'La lettera della domenica di Riccardo Benotti sulla settimana di papa Leone XIV, con il podcast, le date da segnare e le puntate da rileggere. Gratuita.'
    voci = (('La lettera', 'Un momento della settimana del Papa, letto con calma. Alla fine c’è una domanda, e chi vuole risponde.'),
            ('Il podcast', 'La puntata della settimana, da ascoltare o da leggere.'),
            ('Da segnare', 'Gli appuntamenti del Papa nei giorni che arrivano.'),
            ('Da rileggere', 'Una foto e le puntate del Filo del giorno che meritano una seconda lettura.'))
    bric, bld = _briciole([('Home', '/'), ('Newsletter', path)])
    body = f'''<div class="wrap">
  <main id="contenuto" class="pagina pagina-nl">
    {bric}
    <header class="nl-testata">
      <p class="nl-autore">Riccardo Benotti</p>
      <h1>{NL_NOME}</h1>
      <div class="nl-filo">{NL_NODO}</div>
      <p class="nl-sotto"><span>La lettera della domenica</span><span>Newsletter gratuita</span></p>
    </header>
    <p class="intro">La domenica vi scrivo. È una lettera su papa Leone XIV, su quello che ha detto in settimana e su quello che, scrivendone ogni giorno, mi era passato davanti troppo in fretta.</p>
    <div class="nl-box nl-solo" id="iscrizione">{newsletter_iscriviti()}</div>
    <section><h2>Che cosa trovate</h2>
    <dl class="nl-voci">{''.join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in voci)}</dl></section>
    <section class="nl-firma"><h2>Il vostro indirizzo</h2>
    <p>Mi serve solo per scrivervi la domenica. Non lo passo ad altri e non registro chi apre la lettera. Per cancellarvi c’è un link in fondo a ogni numero. <a href="/crediti/#newsletter">L’informativa completa</a></p>
    <p class="nl-riccardo"><img src="/img/ritratto-2026b-180.webp" width="180" height="180" alt=""><span>Riccardo</span></p></section>
  </main>
</div>
'''
    graph = [{"@type": "WebPage", "@id": SITE + path, "url": SITE + path, "name": title, "description": desc, "inLanguage": "it", "dateModified": NL['aggiornata'],
              "author": {"@id": SITE + "/#riccardo-benotti"}, "publisher": {"@id": SITE + "/#riccardo-benotti"}, "about": LEONE_LD}, bld]
    _pagina(title, desc, path, body + NL_JS, graph)
    return [(path, NL['aggiornata'])]
