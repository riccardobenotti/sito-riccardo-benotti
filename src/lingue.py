"""Le altre lingue in vista, con bandierina, in tutte le pagine che hanno una traduzione.

Puntate del Filo ed editoriali del mese: accanto alla firma, dove c'è il segnaposto <!--lingue-->.
Archivio, mesi, temi, viaggi e altre pagine del Filo: sotto il titolo. Home: sotto il motto da telefono, nel menu da computer.
A fine build si scrivono i rimandi alle versioni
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


def _home(s, riga):
    """Home: riga sotto il motto (solo telefono) e bandierina accanto a EN ed ES nel menu (computer)."""
    s, n = re.subn(r'(<p class="motto">.*?</p>)', lambda m: f'{m[1]}\n      <p class="home-lingue">{riga}</p>', s, count=1, flags=re.S)
    s, k = re.subn(r'(<a class="lang" [^>]*hreflang="(it|en|es)"[^>]*>)',
                   lambda m: f'{m[1]}<img src="/img/bandiere/{NOMI[m[2]][1]}.svg" width="18" height="12" alt="">', s)
    assert n == 1 and k, 'home: punto di inserimento delle lingue non trovato'
    return s


def lingue_firma():
    n = 0
    for f in PUB.rglob('index.html'):
        s = f.read_text()
        if SEGNO in s:                       # puntate ed editoriali: accanto alla firma
            f.write_text(s.replace(SEGNO, _rimandi(s)))
            n += 1
            continue
        riga = _rimandi(s) if '<html lang="' in s else ''
        if not riga:
            continue
        if 'testata-home' in s:
            t = _home(s, riga)
        else:                                # archivio, mesi, temi, viaggi, numeri...: sotto il titolo e il filo
            t, k = re.subn(r'(</h1>\s*<svg class="filo-segno".*?</svg>)', lambda m: f'{m[1]}\n    <p class="pagina-lingue">{riga}</p>', s, count=1, flags=re.S)
            assert k == 1, f'{f}: punto di inserimento delle lingue non trovato'
        f.write_text(t)
        n += 1
    return n
