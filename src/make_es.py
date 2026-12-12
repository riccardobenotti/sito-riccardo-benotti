#!/usr/bin/env python3
"""Ricava src/body_es.html e src/footer_es.html dalla versione italiana.
Le frasi italiane da sostituire sono quelle delle coppie di make_en.py (stesso ordine);
le versioni spagnole stanno in src/es_testi.py (liste ES e FOOT, una voce per coppia).
Se una frase italiana cambia, make_en.py si ferma: aggiornata la coppia inglese, aggiorna anche la voce spagnola."""
import pathlib, sys
SRC = pathlib.Path(__file__).resolve().parent
s = (SRC / 'make_en.py').read_text()
ns = {}
exec(s[s.index('PAIRS = ['):s.index('bad = []')], ns)
es_ns = {}
exec((SRC / 'es_testi.py').read_text(), es_ns)
PAIRS, FOOT_EN = ns['PAIRS'], ns['FOOT']
ES, FOOT_ES = es_ns['ES'], es_ns['FOOT']
if len(ES) != len(PAIRS) or len(FOOT_ES) != len(FOOT_EN):
    print(f'Numero di voci diverso: {len(ES)}/{len(PAIRS)} testo, {len(FOOT_ES)}/{len(FOOT_EN)} piede'); sys.exit(1)

it = (SRC / 'body_it.html').read_text()
foot = (SRC / 'footer_it.html').read_text()
a = it.index('  <section id="filo"'); b = it.index('</section>', a) + len('</section>\n')
FILO_ES = '''  <section id="filo" class="filo-sec">
    <h2 class="filo-title"><svg class="filo-nodo" viewBox="0 0 56 16" aria-hidden="true"><path d="M1 9.5 H19 C 23 9.5 25.5 7.6 26.6 5.2 C 27.8 2.6 31.4 2.8 31.6 5.6 C 31.8 8.4 28.2 9.9 25.2 9.2 C 23 8.7 22.5 10.4 24.6 10.7 C 29 11.3 34 9.5 37 9.5 H55"/></svg><a class="filo-tit-link" href="/es/filo/">León, <em>el hilo del día</em></a></h2>
    <p class="filo-nota">La columna nace en italiano, como <i lang="it">Leone, il filo del giorno</i>, y se publica aquí en una adaptación al español. <a href="/filo/" hreflang="it" lang="it">Archivio italiano: {{N_PUNTATE}} puntate</a></p>{{FILO_ES}}</section>
'''
es = it[:a] + FILO_ES + it[b:]
bad = []
for (o, _), n in zip(PAIRS, ES):
    o = o.replace('href="#research"', 'href="#investigacion"')  # chiave scritta dopo la sostituzione inglese di href="#ricerca"
    if o not in es:
        bad.append(o[:80])
    es = es.replace(o, n)
for (o, _), n in zip(FOOT_EN, FOOT_ES):
    if o not in foot:
        bad.append(o[:80])
    foot = foot.replace(o, n)
if bad:
    print('Frasi italiane non trovate:\n - ' + '\n - '.join(bad)); sys.exit(1)
(SRC / 'body_es.html').write_text(es)
(SRC / 'footer_es.html').write_text(foot)
print('OK body_es.html')
