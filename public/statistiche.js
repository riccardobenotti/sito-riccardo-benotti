// Misure anonime per Umami: letture, clic, condivisioni, video e newsletter.
// Nessun cookie, nessun identificativo del lettore, nessun testo o indirizzo email negli eventi.
// Il dettaglio di ogni puntata del podcast resta in podcast-statistiche.js.
(() => {
  'use strict';
  const via = location.pathname;
  const lingua = via.startsWith('/en/') ? 'en' : via.startsWith('/es/') ? 'es' : 'it';
  const resto = lingua === 'it' ? via : via.slice(3);
  const TIPI = [
    [/^\/$/, 'Home'],
    [/^\/filo\/\d{4}-\d\d-\d\d/, 'Puntata'],
    [/^\/filo\/(mese|month|mes)\/\d/, 'Editoriale del mese'],
    [/^\/filo\/(anno|year|anual)\/\d/, 'Editoriale dell’anno'],
    [/^\/filo\/(leone-xiv-in-numeri|leon-xiv-en-cifras)\//, 'Leone XIV in numeri'],
    [/^\/filo\/temi\/./, 'Tema'],
    [/^\/filo\/viaggi\/./, 'Viaggio'],
    [/^\/filo\//, 'Archivio'],
    [/^\/podcast\//, 'Podcast'],
    [/^\/newsletter\//, 'Newsletter'],
    [/^\/libri\//, 'Libro']
  ];
  const pagina = (TIPI.find(([re]) => re.test(resto)) || [, 'Altro'])[1];

  function invia(nome, dati) {
    try {
      if (typeof window.umami?.track !== 'function') return;
      // Nessun parametro di ricerca, frammento o URL di provenienza negli eventi.
      window.umami.track(base => ({
        ...base, url: location.origin + via, referrer: '', name: nome, data: { pagina, lingua, ...dati }
      }))?.catch(() => {});
    } catch {
      // Le statistiche non devono mai interferire con la pagina.
    }
  }

  // Lettura: almeno 20 secondi con la pagina in vista, un gesto del lettore e metà del testo raggiunta.
  // Lettura completa: le stesse condizioni, con la fine del testo. I filtri della posta aprono i link
  // ma di norma non fanno gesti, e così restano fuori.
  const testo = document.querySelector('main article .testo, .fm-corpo, .lp-corpo');
  const area = testo || document.querySelector('main');
  if (area) {
    const GESTI = ['pointerdown', 'pointermove', 'wheel', 'touchstart', 'keydown'];
    let secondi = 0, gesto = false, visto = 0, corso = false, orologio = 0, prima = '';
    const segna = e => {
      if (!e.isTrusted) return;
      if (e.type === 'pointermove') {
        // Se la pagina scorre da sola il browser ripete la stessa posizione: vale solo uno spostamento vero.
        const ora = e.screenX + ',' + e.screenY, fermo = !prima || ora === prima;
        prima = ora;
        if (fermo) return;
      }
      gesto = true;
      GESTI.forEach(t => removeEventListener(t, segna, true));
    };
    GESTI.forEach(t => addEventListener(t, segna, { capture: true, passive: true }));
    const guarda = () => {
      if (document.visibilityState !== 'visible') return;
      const r = area.getBoundingClientRect();
      if (r.height > 0) visto = Math.max(visto, (innerHeight - r.top) / r.height);
    };
    const valuta = () => {
      if (secondi < 20 || !gesto) return;
      // Nelle pagine senza un testo unico (home, elenchi) basta aver superato due schermate.
      const meta = visto >= 0.5 || (!testo && visto * area.getBoundingClientRect().height >= innerHeight * 2);
      if (meta && !corso) { corso = true; invia('Lettura'); }
      if (testo && visto >= 0.98) invia('Lettura completa');
      if (corso && (!testo || visto >= 0.98)) {
        clearInterval(orologio);
        removeEventListener('scroll', guarda);
      }
    };
    addEventListener('scroll', guarda, { passive: true });
    orologio = setInterval(() => {
      if (document.visibilityState !== 'visible') return;
      secondi++;
      guarda();
      valuta();
    }, 1000);
  }

  // Clic verso l'esterno, condivisioni, video.
  const sito = h => h.replace(/^www\./, '');
  const e = (host, ...domini) => domini.some(d => host === d || host.endsWith('.' + d));
  const punto = el => el.closest('footer') ? 'Piè di pagina' : el.closest('header') && !el.closest('main') ? 'Testata'
    : el.closest('.fonti') ? 'Fonti' : el.closest('.nov-striscia') ? 'Striscia in alto' : 'Pagina';
  const libro = (el, host) => {
    if (e(host, 'ildisegnodileone.it') || el.closest('.novita, .nov-striscia')) return 'Il disegno di Leone';
    if (e(host, 'governareilpatrimonio.it')) return 'Governare il patrimonio ecclesiale';
    const t = el.closest('article, li')?.querySelector('.titolo-libro') || (pagina === 'Libro' && document.querySelector('h1')?.firstChild);
    return t ? t.textContent.replace(/\s+/g, ' ').trim().slice(0, 80) : 'Altro';
  };

  function clic(ev) {
    if (!ev.isTrusted || !(ev.target instanceof Element)) return;
    const b = ev.target.closest('button');
    if (b) {
      if (b.closest('.fm-video')) invia('Video · Avvio', { video: (b.dataset.titolo || b.dataset.id || '').slice(0, 120) });
      else if (b.matches('.fm-copia')) invia('Condividi · Copia link');
      return;
    }
    const a = ev.target.closest('a[href]');
    if (!a || a.dataset.podcast) return; // i clic su Spotify li conta già lo script del podcast
    if (a.protocol === 'mailto:') {
      const m = a.pathname.toLowerCase();
      if (a.closest('.fm-share')) invia('Condividi · Email');
      else if (/^filo-subscribe@/.test(m)) invia('Newsletter · Iscriviti via mail');
      else if (/^(filo-unsubscribe|newsletter)@/.test(m)) invia('Newsletter · Cancellami via mail');
      else invia('Contatti · Email', { punto: punto(a) });
      return;
    }
    if (!/^https?:$/.test(a.protocol) || a.host === location.host) return;
    const h = sito(a.hostname), dati = { sito: h, punto: punto(a) };
    if (a.closest('.fm-share')) {
      invia('Condividi · ' + (e(h, 'linkedin.com') ? 'LinkedIn' : e(h, 'x.com') ? 'X' : e(h, 'wa.me') ? 'WhatsApp' : 'Altro'));
    } else if (a.matches('.btn-compra, .nov-s-btn') || e(h, 'amazon.it', 'amzn.eu') || (e(h, 'ildisegnodileone.it') && a.hash === '#acquista')) {
      invia('Libro · Acquista', { ...dati, libro: libro(a, h) });
    } else if (e(h, 'ildisegnodileone.it', 'governareilpatrimonio.it')) {
      invia('Libro · Sito', { ...dati, libro: libro(a, h) });
    } else if (e(h, 'youtube.com', 'youtu.be')) {
      invia('Video · YouTube', { ...dati, video: (new URL(a.href).searchParams.get('v') || a.pathname.slice(1)).slice(0, 20) });
    } else {
      invia('Link · ' + (e(h, 'linkedin.com') ? 'LinkedIn' : e(h, 'agensir.it') ? 'Sir' : e(h, 'vatican.va') ? 'Fonti vaticane'
        : e(h, 'spotify.com') ? 'Spotify' : 'Altri siti'), dati);
    }
  }
  document.addEventListener('click', clic, true);
  document.addEventListener('auxclick', ev => { if (ev.button === 1) clic(ev); }, true);

  // Newsletter: il pulsante premuto e, a parte, la richiesta accolta dal servizio. L'indirizzo non viene letto.
  document.querySelectorAll('.nl-form').forEach(f => {
    const esce = f.dataset.tipo === 'cancellazione';
    f.addEventListener('submit', () => invia(esce ? 'Newsletter · Clic Cancellami' : 'Newsletter · Clic Iscrivimi'), true);
    const esito = f.parentNode.querySelector('.nl-esito-t');
    if (esito) new MutationObserver(() => {
      if (!esito.hidden) invia(esce ? 'Newsletter · Cancellazione richiesta' : 'Newsletter · Iscrizione richiesta');
    }).observe(esito, { attributes: true, attributeFilter: ['hidden'] });
  });

  // Crediti e privacy: chi non vuole essere contato da Umami lo decide qui. Umami legge da sé questa chiave.
  const escluso = document.querySelector('[data-non-contare]');
  if (escluso) try {
    const CHIAVE = 'umami.disabled', bottone = escluso.querySelector('button'), stato = escluso.querySelector('[role=status]');
    const mostra = () => {
      const fuori = !!localStorage.getItem(CHIAVE);
      bottone.textContent = fuori ? 'Torna a contare le mie visite' : 'Non contare le mie visite';
      stato.textContent = fuori ? 'Le visite da questo browser non vengono contate.' : '';
    };
    bottone.addEventListener('click', () => {
      if (localStorage.getItem(CHIAVE)) localStorage.removeItem(CHIAVE); else localStorage.setItem(CHIAVE, '1');
      mostra();
    });
    mostra();
    escluso.hidden = false;
  } catch {
    // Senza memoria del browser il pulsante resta nascosto.
  }

  // Un solo segnale di ascolto per pagina, uguale per tutte le puntate del podcast.
  let ascolto = false;
  document.querySelectorAll('audio[data-podcast]').forEach(x => x.addEventListener('playing', () => {
    if (ascolto) return;
    ascolto = true;
    invia('Podcast · Ascolto', { puntata: x.dataset.puntata || '' });
  }));
})();
