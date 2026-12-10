# riccardobenotti.it

Sito personale di Riccardo Benotti. È un sito statico: gli script Python in `src/` generano le pagine in `public/`, che GitHub Pages pubblica a ogni push sul ramo `main` (workflow `.github/workflows/pages.yml`). Non ci sono database, moduli o servizi da amministrare.

## Che cosa serve

- Python 3 con Pillow (`pip install pillow`), provato con Python 3.13. Nessun'altra dipendenza.

## Dove sta il contenuto

| File | Contenuto |
| --- | --- |
| `data/filo.json`, `data/filo_en.json` | Le puntate di «Leone, il filo del giorno» in italiano e in inglese, la più recente in cima |
| `data/temi.json`, `data/viaggi.json` | Temi, persone e luoghi collegati alle puntate; viaggi apostolici |
| `data/libri.json` | Schede dei libri |
| `data/config.json` | Indirizzo del sito, email pubblica, profili esterni |
| `src/body_it.html`, `src/footer_it.html` | Testi della home italiana |
| `src/make_en.py` | Ricava la home inglese dall'italiana, frase per frase: se una frase italiana cambia e manca la traduzione, si ferma |
| `src/build.py` e gli altri `src/*.py` | Generano home, archivio, pagine delle puntate, temi, viaggi, libri, feed, sitemap, robots.txt, llms.txt |
| `src/style.css` | Foglio di stile (pubblicato in forma compatta) |
| `public/` | Sito generato: si committa, non si modifica a mano |

## Aggiornare il sito

```
python3 src/make_en.py      # solo se è cambiata la home
python3 src/build.py        # rigenera tutto public/
python3 tools/verifica.py   # controlla link interni, marcatura, dati strutturati, sitemap
```

Poi commit e push su `main`. Il workflow ripete la verifica, pubblica e segnala le pagine nuove a IndexNow. Se la verifica fallisce la pubblicazione si ferma e resta online la versione precedente.

Per le prove si lavora su un altro ramo: solo `main` pubblica. Anteprima in locale: `cd public && python3 -m http.server 8765`.

## Tornare a una versione precedente

`git revert <commit>` e push su `main`: il sito torna allo stato precedente in un paio di minuti. Tutta la storia è nel repository.

## Sicurezza dei contenuti

Ogni pagina dichiara una Content-Security-Policy (funzione `csp()` in `src/build.py`) che ammette solo i file del sito, gli script scritti nelle pagine, le statistiche di Cloudflare e le anteprime dei video da YouTube. Chi aggiunge una risorsa esterna nuova (uno script, un video incorporato, immagini da un altro dominio) deve aggiungerla anche lì, altrimenti il browser la blocca.

## Aggiungere una puntata del Filo

1. Aggiungere in cima a `data/filo.json` una voce con `data`, `slug`, `urn` (numero dell'attività LinkedIn), `titolo` e `testo` identici al post, `sintesi`, `foto`, `fonti` (lista di [titolo, url]) e `credito`. La versione inglese va in `data/filo_en.json`.
2. Salvare la foto in `public/img/filo/` in due misure: `<data>.webp` (640 px) e `<data>-1200.webp` (1200 px).
3. Build, verifica, commit e push.
