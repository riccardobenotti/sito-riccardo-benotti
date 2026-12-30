"""Le altre lingue accanto alla firma, nelle puntate del Filo e negli editoriali del mese.

Le pagine contengono il segnaposto <!--lingue-->. A fine build lo si sostituisce con i rimandi alle versioni
indicate dagli hreflang della stessa pagina: così i collegamenti restano sempre allineati a quelli di head.
"""
import pathlib
import re

PUB = pathlib.Path(__file__).resolve().parent.parent / 'public'
SEGNO = '<!--lingue-->'
NOMI = {'it': ('Italiano', 'it'), 'en': ('English', 'gb'), 'es': ('Español', 'es')}
ARIA = {'it': 'Questa pagina in altre lingue', 'en': 'This page in other languages', 'es': 'Esta página en otros idiomas'}


def _rimandi(s):
    lang = re.search(r'<html lang="(\w+)"', s)[1]
    alt = dict(re.findall(r'<link rel="alternate" hreflang="(it|en|es)" href="https://riccardobenotti\.it([^"]+)">', s))
    voci = ''.join(
        f'<a href="{alt[l]}" hreflang="{l}" lang="{l}"><img src="/img/bandiere/{b}.svg" width="18" height="12" alt="">{n}</a>'
        for l, (n, b) in NOMI.items() if l != lang and l in alt)
    return f'<span class="firma-lingue" role="group" aria-label="{ARIA[lang]}">{voci}</span>' if voci else ''


def lingue_firma():
    n = 0
    for f in PUB.rglob('index.html'):
        s = f.read_text()
        if SEGNO in s:
            f.write_text(s.replace(SEGNO, _rimandi(s)))
            n += 1
    return n
