"""Estrae il programma ufficiale dei viaggi apostolici dalle pagine di vatican.va e lo salva in data/programmi_viaggi.json.
Uso: python3 tools/programmi_viaggi.py <cartella con le pagine scaricate>
Le pagine si scaricano da https://www.vatican.va/content/leo-xiv/it/travels/<anno>/documents/<slug>.html.
I titoli in maiuscolo del programma diventano minuscoli con l'iniziale maiuscola; i nomi propri sono in NOMI.
Dopo l'estrazione rileggere il file: i nomi propri nuovi vanno aggiunti a NOMI."""
import html, json, re, sys, datetime
from pathlib import Path

GG = 'Lunedì|Martedì|Mercoledì|Giovedì|Venerdì|Sabato|Domenica'
MESI = ['gennaio', 'febbraio', 'marzo', 'aprile', 'maggio', 'giugno', 'luglio', 'agosto', 'settembre', 'ottobre', 'novembre', 'dicembre']
# nomi propri da ripristinare dopo il passaggio in minuscolo (grafia SIR: messa, presidente della Repubblica...)
NOMI = ['Casavalle', 'Bamenda', 'Camerun', 'Angola', 'Guinea Equatoriale', 'Perù', 'Francia', 'Spagna', 'Buenos Aires', 'Ippona', 'Bata',
        'Accueil Notre-Dame', 'Las Raíces', 'Hermanitas de los Ancianos Desamparados',
        'Monumento al generale San Martín e agli eserciti dell’Indipendenza', 'santo Toribio de Mogrovejo', 'Ordine agostiniano',
        "Vergine dell'Almudena", 'Vergine Immacolata', 'Grotta delle apparizioni di Massabielle', 'Maqam Echahid', 'Maison Bakhita',
        'Brians 1', 'Jean Pierre Olie', 'Pequeño Cottolengo Don Orione de Claypole', 'Cedia 24 Horas', 'Escuela Tecnologica Papa Francesco',
        'Ngul Zamba', 'Organizzazione delle Nazioni Unite per l’educazione, la scienza e la cultura (Unesco)', 'Piccole Sorelle dei Poveri',
        'Suore agostiniane missionarie', 'ospedale cattolico Saint Paul', 'Parlamento spagnolo', 'presidente della Repubblica',
        'presidente del Governo', 'Conferenza episcopale di Francia', 'S.A.S. il principe di Monaco', 'LL.MM. i reali di Spagna',
        'Angelus', 'Ora media', 'santo Rosario', 'Alle radici dell’Europa per la pace e l’unità',
        'Tessere reti con il mondo della cultura, dell’arte, dell’economia e dello sport', "Grande Moschea d'Algeri", 'Monumento dei Martiri',
        'Europa', 'Assemblea sinodale provinciale']
MINUSCOLE = {'de', 'del', 'la', 'de los', 'di', 'e'}


def pulisci(x):
    x = re.sub(r'<br\s*/?>', ' ', x)
    x = re.sub(r'<(?!/?(?:b|a)\b)[^>]+>', '', x)
    x = re.sub(r'<a [^>]*href="([^"]*)"[^>]*>', r'<a href="\1">', x)
    return re.sub(r'\s+', ' ', html.unescape(x)).replace('\xa0', ' ').strip()


def testo(x):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', x)).strip()


def maiuscolo(s):
    lettere = [c for c in s if c.isalpha()]
    return len(lettere) >= 4 and sum(c.isupper() for c in lettere) / len(lettere) > 0.8


def frase(s):
    """Da MAIUSCOLO a minuscolo con iniziale maiuscola, ripristinando i nomi propri."""
    t = s.lower()
    for n in sorted(NOMI, key=len, reverse=True):
        t = re.sub(re.escape(n.lower()), n, t)
    t = re.sub(r'([“"]\s*)([a-zà-ý])', lambda m: m.group(1) + m.group(2).upper(), t)
    i = next((k for k, c in enumerate(t) if c.isalpha()), 0)
    return t[:i] + t[i].upper() + t[i + 1:]


def percorso(s):
    parti = re.split(r'\s+[-–]\s+', s.strip())
    def cap(p):
        out = []
        for w in p.lower().split(' '):
            out.append(w if w in MINUSCOLE and out else '-'.join(x[:1].upper() + x[1:] for x in w.split('-')))
        return ' '.join(out)
    return ' – '.join(cap(p) for p in parti)


def voce(ora, h):
    """Una riga del programma: separa il titolo (in maiuscolo nell'originale) dal resto e tiene solo i link ai testi su vatican.va."""
    links = [(testo(t), u) for u, t in re.findall(r'<a href="([^"]*)">(.*?)</a>', h, re.S)]
    vat = [(t, u) for t, u in links if 'vatican.va' in u]
    piano = testo(h)
    # la parte in maiuscolo (titolo dell'appuntamento)
    m = re.search(r"[A-ZÀ-ÝÑ0-9“”\"'’.,()\-– ]{6,}", piano)
    titolo, prima, dopo = '', piano, ''
    for m in re.finditer(r"(?:[A-ZÀ-ÝÑ][A-ZÀ-ÝÑ0-9.'’]*|[“”\"(),\-–]|\d+)(?:[ ,“”\"()'’\-–]+(?:[A-ZÀ-ÝÑ][A-ZÀ-ÝÑ0-9.'’]*|\d+|[“”\"()]))+[”\")]?", piano):
        if maiuscolo(m.group(0)) and len(m.group(0)) > 5:
            titolo = m.group(0).strip(' ,')
            prima, dopo = piano[:m.start()].strip(), piano[m.start() + len(m.group(0)):].strip()
            break
    if not titolo:
        m = re.search(r'\b[A-ZÀ-ÝÑ]{5,}\b', piano)
        if m and maiuscolo(m.group(0)):
            titolo, prima, dopo = m.group(0), piano[:m.start()].strip(), piano[m.end():].strip()
    if titolo:
        while titolo[:1] in '”"':  # virgoletta di chiusura rimasta attaccata al titolo
            prima, titolo = prima + titolo[0], titolo[1:].strip()
        titolo = frase(titolo)
    out = {'ora': ora, 'prima': prima, 'titolo': titolo, 'dopo': dopo, 'url': '', 'altri': []}
    for t, u in vat:
        if titolo and (maiuscolo(t) or testo(t).lower() in titolo.lower() or titolo.lower().startswith(testo(t).lower()[:15])):
            out['url'] = out['url'] or u
        else:
            out['altri'].append([t, u])
    # righe senza titolo in maiuscolo, ma con un link (es. «Parole del Santo Padre ai giornalisti»)
    if not titolo and out['altri'] and out['altri'][0][0] == piano:
        out['titolo'], out['url'], out['prima'], out['altri'] = piano, out['altri'][0][1], '', out['altri'][1:]
    for a in out['altri']:  # il testo del link non si ripete nella riga
        if a[0] and a[0] in out['prima']:
            out['prima'] = out['prima'].replace(a[0], '').strip()
        if a[0] and a[0] in out['dopo']:
            out['dopo'] = out['dopo'].replace(a[0], '').strip()
    return out


CORREZIONI = [('Sagrada FamíliaInaugurazione', 'Sagrada Família. Inaugurazione'), ('“Plaza de Cibeles” Processione', '“Plaza de Cibeles”. Processione'),
               ('dell’Università Nazional', 'dell’Università Nazionale'), ('Conferenza Stampa', 'Conferenza stampa'), ('il Volo Roma-Algeri', 'il volo Roma-Algeri'),
               ('“Plaza del Cristo de La Laguna ”', '“Plaza del Cristo de La Laguna”')]
# il programma del Principato di Monaco non ha l'intestazione del giorno
GIORNO_MANCANTE = {'principato-di-monaco-28marzo2026': ('2026-03-28', 'Sabato 28 marzo 2026', 'Città del Vaticano – Monaco – Città del Vaticano')}


def corretto(x):
    for a, b in CORREZIONI:
        x = x.replace(a, b)
    return x


def iso(giorno):
    _, d, m, y = giorno.split(' ')
    return datetime.date(int(y), MESI.index(m) + 1, int(d)).isoformat()


def parse(f):
    s = Path(f).read_text(encoding='utf-8')
    a, b = s.find('<!-- TESTO -->'), s.find('<!-- /TESTO -->')
    s = s[a:b]
    k = s.find('Fuso orario')
    s = s[:k] if k > 0 else s
    giorni, cur = [], None
    for m in re.finditer(r'<p[^>]*>(.*?)</p>|<tr[^>]*>(.*?)</tr>', s, re.S):
        if m.group(1) is not None:
            t = testo(pulisci(m.group(1)))
            if not t:
                continue
            d = re.match(rf'^({GG}),? (\d+ \w+ \d{{4}})$', t)
            if d:
                cur = {'data': '', 'giorno': d.group(1) + ' ' + d.group(2), 'percorso': '', 'voci': []}
                cur['data'] = iso(cur['giorno'])
                giorni.append(cur)
            elif cur is not None and not cur['percorso'] and maiuscolo(t):
                cur['percorso'] = percorso(t)
            continue
        tds = [pulisci(t) for t in re.findall(r'<td[^>]*>(.*?)</td>', m.group(2), re.S)]
        if not any(testo(t) for t in tds):
            continue
        if cur is None:
            cur = {'data': '', 'giorno': '', 'percorso': '', 'voci': []}
            giorni.append(cur)
        o = testo(tds[0])
        if re.match(r'^\d{1,2}[:.]\d{2}$', o):
            cur['voci'].append(voce(o.replace('.', ':'), ' '.join(t for t in tds[1:] if t)))
        else:
            cur['voci'].append(voce('', ' '.join(t for t in tds if t)))
    giorni = [g for g in giorni if g['voci']]
    if Path(f).stem in GIORNO_MANCANTE and not giorni[0]['data']:
        giorni[0]['data'], giorni[0]['giorno'], giorni[0]['percorso'] = GIORNO_MANCANTE[Path(f).stem]
    for g in giorni:
        for v in g['voci']:
            for k in ('prima', 'titolo', 'dopo'):
                v[k] = corretto(v[k])
            v['altri'] = [[corretto(t), u] for t, u in v['altri']]
    return giorni


if __name__ == '__main__':
    cartella = Path(sys.argv[1])
    out = {}
    for f in sorted(cartella.glob('*2026.html')):
        out[f.stem] = parse(f)
    dest = Path(__file__).resolve().parent.parent / 'data' / 'programmi_viaggi.json'
    dest.write_text(json.dumps(out, ensure_ascii=False, indent=1) + '\n')
    print('scritto', dest, {k: len(v) for k, v in out.items()})
