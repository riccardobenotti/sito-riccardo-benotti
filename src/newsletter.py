# Newsletter «Leone, il filo della settimana»: riquadro con il modulo, pagina /newsletter/, pagine di servizio e informativa.
# Il modulo spedisce direttamente a Brevo (nessuno script di Brevo nel sito, nessun cookie): dopo l'invio Brevo rimanda a
# /newsletter/controlla-la-posta/ e, dopo il clic nella mail di conferma, a /newsletter/benvenuto/ (indirizzi da impostare su Brevo).
import os

NL = json.loads((ROOT / 'data' / 'newsletter.json').read_text())
NL_PROVA = bool(os.environ.get('NL_PROVA'))
NL_ON = bool(NL['attiva'] and NL['azione']) or NL_PROVA
if NL['attiva'] and not NL_PROVA:
    assert re.fullmatch(r'https://[a-z0-9]+\.sibforms\.com/serve/[\w-]+', NL['azione']), 'newsletter.json: «azione» non è un modulo di Brevo'
NL_ORIGINE = 'https://' + NL['azione'].split('/')[2] if NL['azione'] else ''
NL_TIT = 'Per non perdere il filo'
NL_TESTO = 'La newsletter della domenica: una lettera sulla settimana del Papa, il podcast e le puntate da recuperare.'


def newsletter_modulo(dove):
    """Modulo di iscrizione: chiede solo l'indirizzo. «dove» serve a distinguere i moduli e a contare da quale pagina arrivano gli iscritti."""
    return (f'<form class="nl-form" action="{html.escape(NL["azione"]) or "#"}" method="post" accept-charset="utf-8">'
            f'<label for="nl-{dove}">Il tuo indirizzo mail</label>'
            f'<div class="nl-riga"><input id="nl-{dove}" type="email" name="EMAIL" required maxlength="254" autocomplete="email" inputmode="email" autocapitalize="off" spellcheck="false">'
            f'<button type="submit" data-umami-event="Newsletter: iscriviti" data-umami-event-dove="{dove}">Iscriviti</button></div>'
            f'<input class="nl-vuoto" type="text" name="email_address_check" value="" tabindex="-1" autocomplete="off" aria-hidden="true"><input type="hidden" name="locale" value="it">'
            f'<p class="nl-nota"><span>Una mail a settimana, gratis. Ti cancelli quando vuoi.</span> <a href="/crediti/#newsletter">Come uso il tuo indirizzo</a></p></form>')


def newsletter_box(dove, tag='h3'):
    if not NL_ON:
        return ''
    return (f'\n    <aside class="nl-box nl-{dove}" aria-labelledby="nl-t-{dove}"><div class="nl-testo"><{tag} class="nl-tit" id="nl-t-{dove}">{NL_TIT}</{tag}>{CHIUSA if dove == "home" else ""}'
            f'<p>{NL_TESTO}</p></div>{newsletter_modulo(dove)}</aside>\n    ')


NL_PRIVACY = '''<h2 id="newsletter">Newsletter</h2>
    <p>Titolare del trattamento è Riccardo Benotti, Roma, <a href="mailto:info@riccardobenotti.it">info@riccardobenotti.it</a>. A chi si iscrive viene chiesto soltanto l’indirizzo mail, che serve a spedire la newsletter «Leone, il filo della settimana» e a nient’altro. Con l’indirizzo si registrano la data e l’ora dell’iscrizione e della conferma, per poter dimostrare il consenso.</p>
    <p>La base giuridica è il consenso (articolo 6, paragrafo 1, lettera a, del Regolamento UE 2016/679), dato con l’iscrizione e confermato con un clic nella mail che arriva subito dopo. Si può revocare in qualsiasi momento con il link in fondo a ogni numero.</p>
    <p>Gli invii sono affidati a Brevo SAS, 17 rue Salneuve, 75017 Parigi, che tratta gli indirizzi per conto del titolare. I dati sono ospitati nell’Unione europea. Secondo l’<a href="https://www.brevo.com/legal/privacypolicy/">informativa di Brevo</a> alcuni possono essere trasferiti in altri Paesi, in particolare Stati Uniti e India.</p>
    <p>Le aperture e i clic sono contati solo in forma anonima, senza registrare chi ha aperto una mail. Gli indirizzi non vengono ceduti ad altri.</p>
    <p>L’indirizzo si conserva finché l’iscrizione è attiva. Dopo la cancellazione resta in una lista di esclusione, che evita nuovi invii. Per farlo eliminare del tutto, per sapere quali dati sono conservati o per correggerli basta scrivere a <a href="mailto:info@riccardobenotti.it">info@riccardobenotti.it</a>. Resta il diritto di presentare un reclamo al <a href="https://www.garanteprivacy.it/">Garante per la protezione dei dati personali</a>.</p>
    '''


def newsletter_privacy(body):
    """Informativa nella pagina Crediti e privacy, solo quando il modulo è in linea."""
    if not NL_ON:
        return body
    for a, b in ((' non ha moduli da compilare e non chiede dati personali.</p>', ' L’unico dato personale che chiede è l’indirizzo mail di chi si iscrive alla <a href="#newsletter">newsletter</a>.</p>'),
                 ('this site uses no cookies, has no forms and asks for no personal data.', 'this site uses no cookies. The only personal data it asks for is the email address of those who subscribe to the newsletter (in Italian), sent through Brevo and used for nothing else.'),
                 ('    <p>Per qualsiasi domanda: <a', '    ' + NL_PRIVACY + '<h2>Contatti</h2>\n    <p>Per qualsiasi domanda: <a')):
        assert body.count(a) == 1, a
        body = body.replace(a, b)
    return body.replace('Questo sito non usa cookie, L’unico', 'Questo sito non usa cookie. L’unico')


def newsletter():
    """Pagina della newsletter e le due pagine di servizio (fuori dai motori di ricerca)."""
    if not NL_ON:
        return []
    path = '/newsletter/'
    title = 'Newsletter su papa Leone XIV: Leone, il filo della settimana'
    desc = 'Ogni domenica una lettera di Riccardo Benotti sulla settimana di papa Leone XIV, con il podcast, le puntate e le date da segnare. L’iscrizione è gratuita.'
    voci = (('La lettera', 'Un pensiero sulla settimana del Papa, che parte da una parola, da un gesto o da un dettaglio.'),
            ('Una domanda', 'Da portare con sé nei giorni dopo. Chi vuole risponde alla mail.'),
            ('Il podcast', 'La puntata della settimana, in cinque minuti.'),
            ('Le date', 'Gli appuntamenti del Papa nei giorni che arrivano.'),
            ('Il filo del giorno', 'Le puntate della settimana, per chi ne ha persa qualcuna.'))
    bric, bld = _briciole([('Home', '/'), ('Newsletter', path)])
    body = f'''<div class="wrap">
  <main id="contenuto" class="pagina pagina-nl">
    {bric}
    <header class="nl-testata">
      <img src="/img/ritratto-2026b-360.webp" width="360" height="360" alt="Riccardo Benotti">
      <div><span class="label gold">Newsletter</span>
      <h1>{NL_TIT}</h1>
      <p class="intro">La domenica ti scrivo. «Leone, il filo della settimana» è una lettera su papa Leone XIV, con il podcast e le puntate da recuperare.</p></div>
    </header>
    <div class="nl-box nl-solo">{newsletter_modulo('pagina')}</div>
    <p class="nl-parte">Il primo numero esce domenica {data_it(NL['partenza'])}.</p>
    <section><h2>Che cosa trovi</h2>
    <dl class="nl-voci">{''.join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in voci)}</dl></section>
    <section><h2>Il tuo indirizzo</h2>
    <p>Lo uso solo per spedirti la newsletter e non lo passo ad altri. Gli invii li fa Brevo, una società francese che lavora per conto mio. Non registro chi apre le mail. In fondo a ogni numero c’è il link per cancellarti. <a href="/crediti/#newsletter">L’informativa completa</a></p></section>
  </main>
</div>
'''
    graph = [{"@type": "WebPage", "@id": SITE + path, "url": SITE + path, "name": title, "description": desc, "inLanguage": "it", "dateModified": NL['aggiornata'],
              "author": {"@id": SITE + "/#riccardo-benotti"}, "publisher": {"@id": SITE + "/#riccardo-benotti"}, "about": LEONE_LD,
              "potentialAction": {"@type": "SubscribeAction", "target": SITE + path, "name": "Iscriviti alla newsletter"}}, bld]
    _pagina(title, desc, path, body, graph)
    for slug, t, testo in (
            ('controlla-la-posta', 'Controlla la posta', '<p class="intro">Ti ho mandato una mail. Dentro c’è un link: aprilo e l’iscrizione è fatta.</p>\n    <p>Se entro qualche minuto non la vedi, guarda nella posta indesiderata. Se manca anche lì, scrivimi a <a href="mailto:info@riccardobenotti.it">info@riccardobenotti.it</a>.</p>'),
            ('benvenuto', 'Iscrizione confermata', '<p class="intro">Ci sei. Ci leggiamo domenica.</p>\n    <p>Intanto puoi ascoltare <a href="/podcast/">il podcast</a> o leggere <a href="/filo/">il filo del giorno</a>.</p>')):
        pag = head('it', f'{t} | Riccardo Benotti', t + '.', f'{path}{slug}/').replace(ROBOTS, '<meta name="robots" content="noindex">')
        write(f'{path}{slug}/', pag + nav('it', False, '/en/') + f'<div class="wrap"><main id="contenuto" class="pagina"><span class="label gold"><a href="{path}">Newsletter</a></span>\n    <h1>{t}</h1>\n    {testo}</main></div>\n' + footer('it') + '</body>\n</html>\n')
    return [(path, NL['aggiornata'])]
