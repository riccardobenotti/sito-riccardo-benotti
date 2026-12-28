// Un solo evento per soglia e lettore finché la pagina rimane aperta.
// Nessun identificativo del lettore, cookie o stato persistente.
(() => {
  const pagina = location.pathname;
  const posizione = pagina === '/' ? 'Home' : pagina === '/podcast/' ? 'Elenco' : 'Puntata';

  function registra(elemento, azione) {
    const codice = elemento.dataset.podcast;
    const nome = 'Podcast ' + codice + ' · ' + azione;
    const dati = { puntata: elemento.dataset.puntata, posizione, azione };
    // Lascia a Umami le preferenze di esclusione e la consegna durante la navigazione.
    // Nessun parametro di ricerca, frammento o URL di provenienza negli eventi.
    try {
      if (typeof window.umami?.track !== 'function') return;
      const invio = window.umami.track(base => ({
        ...base, url: location.origin + pagina, referrer: '', name: nome, data: dati
      }));
      invio?.catch(() => {});
    } catch {
      // Un blocco delle statistiche non deve mai interrompere la riproduzione.
    }
  }

  document.querySelectorAll('audio[data-podcast]').forEach(audio => {
    const inviati = new Set();
    function unaVolta(azione) {
      if (inviati.has(azione)) return;
      inviati.add(azione);
      registra(audio, azione);
    }

    // played è l'unione degli intervalli riprodotti. I salti non riempiono
    // i vuoti e una porzione riascoltata non contribuisce due volte.
    function misura() {
      const tratti = audio.played;
      let secondi = 0;
      for (let i = 0; i < tratti.length; i++) {
        secondi += tratti.end(i) - tratti.start(i);
      }
      if (!(secondi > 0)) return;
      unaVolta('Avvio');
      if (secondi >= 30) unaVolta('30 s');
      if (secondi >= 60) unaVolta('60 s');
      const durata = audio.duration;
      if (!Number.isFinite(durata) || durata <= 0) return;
      for (const soglia of [50, 75, 90]) {
        if (secondi >= durata * soglia / 100) unaVolta(soglia + '%');
      }
      // Piccola tolleranza per arrotondamenti e campioni finali del decoder MP3.
      if (audio.ended && durata - secondi <= 0.5) unaVolta('100%');
    }
    audio.addEventListener('playing', () => unaVolta('Avvio'), { once: true });
    for (const evento of ['timeupdate', 'pause', 'ended']) audio.addEventListener(evento, misura);
    window.addEventListener('pagehide', misura);
  });

  // Il collegamento alla serie resta distinto da quelli alle singole puntate.
  document.querySelectorAll('a.pod-spotify[data-podcast]').forEach(link => {
    link.addEventListener('click', () => registra(link, 'Clic Spotify'));
    link.addEventListener('auxclick', e => {
      if (e.button === 1) registra(link, 'Clic Spotify');
    });
  });
})();
