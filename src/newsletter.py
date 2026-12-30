# Newsletter «Leone, il filo della settimana»: iscrizione, cancellazione, lettere pubblicate e informativa.
# L'elenco è uno solo: la mailing list della posta Aruba. Il servizio che collega il modulo alla lista (Cloudflare) non sta in questo repository.
# Una sola opzione, «modo» in data/newsletter.json, vale per tutto il sito:
# - mail: ci si iscrive con una mail a <lista>-subscribe@ e si risponde alla conferma. Nessun modulo e nessuna pagina di conferma;
# - sito: modulo in home, in fondo alle puntate e in /newsletter/, cancellazione e conferme sul sito;
# - ripristino: si torna alle mail dappertutto, ma restano aperte le pagine di conferma, per i link già spediti (valgono 24 ore).
# Le lettere stanno in data/lettere.json e data/lettere/<data>.html: sul sito escono solo quelle con «pubblicata»: true.
import os

NL = json.loads((ROOT / 'data' / 'newsletter.json').read_text())
NL_PROVA = bool(os.environ.get('NL_PROVA'))
NL_ON = bool(NL['attiva'] or NL_PROVA)
NL_SRV = NL['servizio']
NL_MODO = (os.environ.get('NL_MODO') if NL_PROVA else None) or NL['modo']
assert NL_MODO in ('mail', 'sito', 'ripristino'), 'newsletter.json: «modo» può essere mail, sito o ripristino'
assert re.fullmatch(r'https://[a-z0-9.-]+\.workers\.dev', NL_SRV), 'newsletter.json: indirizzo del servizio non valido'
NL_MODULO = NL_MODO == 'sito'
NL_CONFERME = NL_MODO != 'mail'
NL_SI = NL['lista'] + '-subscribe@riccardobenotti.it'
NL_NO = NL['lista'] + '-unsubscribe@riccardobenotti.it'
NL_USCITA_EMAIL = ('mailto:newsletter@riccardobenotti.it?subject=Cancellami%20dal%20Filo'
                   '&amp;body=Chiedo%20di%20non%20ricevere%20pi%C3%B9%20la%20newsletter.')
NL_NOME = 'Leone, il filo della settimana'
NL_TIT = 'Per non perdere il filo'
NL_NODO = '<svg class="nl-nodo" viewBox="0 0 56 16" aria-hidden="true" focusable="false"><path d="M1 9.5 H19 C 23 9.5 25.5 7.6 26.6 5.2 C 27.8 2.6 31.4 2.8 31.6 5.6 C 31.8 8.4 28.2 9.9 25.2 9.2 C 23 8.7 22.5 10.4 24.6 10.7 C 29 11.3 34 9.5 37 9.5 H55"/></svg>'


def _nl_vecchia(tipo='iscrizione'):
    """La conferma avviene rispondendo dalla stessa casella."""
    if tipo == 'iscrizione':
        ind, azione = NL_SI, 'Iscriviti con una mail'
        primo = 'Invia il messaggio, anche vuoto, dall’indirizzo a cui vuoi ricevere la lettera.'
        secondo = 'Rispondi alla mail di conferma per completare l’iscrizione.'
    else:
        ind, azione = NL_NO, 'Chiedi la cancellazione'
        primo = 'Invia il messaggio, anche vuoto, dall’indirizzo a cui ricevi la lettera.'
        secondo = 'Rispondi alla mail di conferma per completare la cancellazione.'
    return (f'<div class="nl-azione"><a class="nl-btn" href="mailto:{ind}">{azione}</a>'
            f'<ol class="nl-passi"><li>{primo}</li><li>{secondo}</li></ol>'
            f'<p class="nl-nota">Il pulsante non apre la posta? Scrivi a <a class="nl-ind" style="display:inline;white-space:normal;overflow-wrap:anywhere" href="mailto:{ind}">{ind}</a> <button class="nl-copia" type="button" data-testo="{ind}" aria-live="polite" hidden>Copia l’indirizzo</button></p></div>')


# Chi legge la posta dal browser non ha un programma che si apra con il pulsante: può copiare l'indirizzo.
NL_JS_COPIA = """<script>(function(){var b=document.querySelector('.nl-copia');if(!b||!navigator.clipboard)return;b.hidden=false;var t=b.textContent,z;b.addEventListener('click',function(){navigator.clipboard.writeText(b.dataset.testo).then(function(){b.textContent='Copiato';clearTimeout(z);z=setTimeout(function(){b.textContent=t;},2500);},function(){b.textContent='Seleziona e copia l’indirizzo';});});})();</script>
"""

# Con la via tradizionale il pulsante della home e delle puntate porta alla pagina: un collegamento diretto alla posta, senza un programma impostato, non fa nulla.
NL_VAI = '<a class="nl-btn" href="/newsletter/#iscrizione">Iscriviti</a>'


def _nl_via_mail(tipo, testa):
    """La via tradizionale come alternativa, in piccolo: se il modulo non va, se manca JavaScript, se l'indirizzo non è gestito."""
    if tipo == 'cancellazione' and NL_CONFERME:
        return (f'{testa} Scrivi a <a class="nl-ind" style="display:inline;white-space:normal;overflow-wrap:anywhere" href="{NL_USCITA_EMAIL}">newsletter@riccardobenotti.it</a> dall’indirizzo a cui ricevi la lettera. Non serve un’altra conferma.')
    ind = NL_SI if tipo == 'iscrizione' else NL_NO
    casella = 'a cui vuoi ricevere la lettera' if tipo == 'iscrizione' else 'a cui ricevi la lettera'
    return (f'{testa} Scrivi a <a class="nl-ind" style="display:inline;white-space:normal;overflow-wrap:anywhere" href="mailto:{ind}">{ind}</a> '
            f'dall’indirizzo {casella}. Puoi lasciare il messaggio vuoto. Rispondi poi alla mail di conferma.')


def newsletter_modulo(tipo='iscrizione'):
    """Il codice vale solo nella scheda della richiesta. Senza JS resta la via per email."""
    si = tipo == 'iscrizione'
    cosa = 'l’iscrizione' if si else 'la cancellazione'
    nota = 'La lettera è gratuita. Puoi <a href="/newsletter/cancellazione/">cancellarti</a> in ogni momento. ' if si else ''
    alternativa = ('<a href="/newsletter/#via-mail">Iscriviti via mail</a>' if si
                   else '<a href="/newsletter/cancellazione/#via-mail">Cancellati via mail</a>')
    return (f'<div class="nl-modulo"><form class="nl-form" action="{NL_SRV}/{tipo}" method="post" data-tipo="{tipo}" hidden>'
            f'<label for="nl-email">Il tuo indirizzo email</label>'
            f'<div class="nl-riga"><input id="nl-email" name="email" type="email" required autocomplete="email" inputmode="email" autocapitalize="off" spellcheck="false" aria-describedby="nl-errore nl-come">'
            f'<button class="nl-btn" type="submit" style="max-width:100%;overflow-wrap:anywhere">{"Iscrivimi" if si else "Chiedi la cancellazione"}</button></div>'
            f'<p class="nl-errore" id="nl-errore" role="alert" aria-live="assertive"></p>'
            f'<div class="nl-vuoto" aria-hidden="true"><label for="nl-sito">Lascia vuoto questo campo</label><input id="nl-sito" name="sito" type="text" tabindex="-1" autocomplete="off"></div>'
            f'<p class="nl-prima" id="nl-come">Ti mando un codice via mail. Inseriscilo qui per confermare {cosa}.</p>'
            f'<p class="nl-nota">{nota}<a href="/crediti/#newsletter">Informativa sulla privacy</a></p></form>'
            f'<div class="nl-esito-t" hidden><div id="nl-codice"><label for="nl-pin" style="display:block;font-weight:700;margin-bottom:.4rem">Codice di 8 cifre</label>'
            f'<div class="nl-riga" style="flex-wrap:wrap"><input id="nl-pin" type="text" inputmode="numeric" autocomplete="one-time-code" pattern="[0-9]{{8}}" enterkeyhint="done" spellcheck="false" aria-describedby="nl-guida nl-avviso" style="min-width:min(9em,100%);max-width:100%">'
            f'<button class="nl-btn" type="button" id="nl-confermo" style="max-width:100%;overflow-wrap:anywhere">Confermo {cosa}</button></div>'
            f'<p id="nl-guida" style="margin:.7rem 0 0;line-height:1.5">Lascia aperta questa pagina. Copia qui il codice dalla mail entro 15 minuti. Se non trovi la mail, controlla anche lo spam.</p></div></div>'
            f'<div class="nl-esito"><p id="nl-avviso" role="status" aria-live="polite" tabindex="-1"></p>'
            f'<button class="nl-ancora" type="button" id="nl-verifica" hidden>Controlla l’esito</button>'
            f'<button class="nl-ancora" type="button" id="nl-riparti" hidden>Richiedi un altro codice</button></div>'
            f'<p class="nl-nota" id="nl-alternativa" style="margin:.6rem 0 0">{alternativa}</p></div>')


# Una richiesta alla volta, senza reinvii. Il limite include l’eventuale lettura della risposta.
_NL_POST = """function post(url,body,stato){
  var controller=window.AbortController?new window.AbortController():null, timer;
  var opt={method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body),credentials:'omit',cache:'no-store',redirect:'error',referrerPolicy:'strict-origin'};
  if(controller)opt.signal=controller.signal;
  var scadenza=new Promise(function(_,fail){
    timer=setTimeout(function(){fail({timeout:true});if(controller)controller.abort();},20000);
  });
  var risposta=fetch(url,opt).then(function(r){
    if(!stato)return r.status;
    if(r.status!==200)throw {risposta:r.status};
    return r.json();
  });
  return Promise.race([risposta,scadenza]).then(function(d){clearTimeout(timer);return d;},function(x){clearTimeout(timer);throw x;});
}
"""

NL_JS = """<script>(function(){
var f=document.querySelector('.nl-form');
if(!f||!window.fetch)return;
var tipo=f.dataset.tipo,base=f.action.slice(0,-tipo.length),m=f.email,b=f.querySelector('button'),label=b.textContent;
var r=f.parentNode.querySelector('.nl-esito-t'),prefisso='',codice='',invio=false,n=0,giro=0,z;
function el(id){return document.getElementById('nl-'+id);}
var riga=el('codice'),pin=el('pin'),ok=el('confermo'),alt=el('alternativa'),avviso=el('avviso'),riparti=el('riparti'),verifica=el('verifica'),e=el('errore');
f.noValidate=true;
""" + _NL_POST + r"""function blocca(v){
  invio=v;m.readOnly=v;pin.readOnly=v;
  b.disabled=ok.disabled=riparti.disabled=verifica.disabled=v;
  b.textContent=v&&!f.hidden?'Invio in corso…':label;
}
function pronto(){
  clearTimeout(z);giro++;n=0;prefisso=codice=pin.value='';
  r.hidden=riparti.hidden=verifica.hidden=true;f.hidden=alt.hidden=riga.hidden=false;
  avviso.textContent=e.textContent='';pin.removeAttribute('aria-invalid');m.removeAttribute('aria-invalid');blocca(false);
}
function esito(t){avviso.textContent=t;avviso.focus();}
function fermo(t){
  blocca(false);verifica.hidden=!codice;esito(t);
}
function limite(){
  return 'Ci sono stati troppi tentativi. Riprova più tardi o usa la procedura via mail.';
}
function leggi(d){
  var s=d&&d.stato;
  if(s==='in_corso'){
    if(n>=30)return fermo('La verifica richiede più tempo. Puoi controllare qui tra poco.');
    avviso.textContent='Sto verificando la richiesta…';
    z=setTimeout(controlla,n++<10?2000:5000);
  }else if(s==='fatto'){
    prefisso=codice='';alt.hidden=true;
    esito(tipo==='iscrizione'?'Iscrizione confermata. Ci leggiamo domenica.':'Cancellazione confermata. Non riceverai più la lettera.');
  }else if(s==='scaduto'||s==='valido'){
    codice='';blocca(false);riga.hidden=riparti.hidden=false;
    if(s==='scaduto')pin.setAttribute('aria-invalid','true');
    avviso.textContent=s==='scaduto'?'Codice non valido o scaduto. Controlla le 8 cifre o chiedi un nuovo codice.':'La richiesta non è ancora confermata. Inserisci di nuovo il codice e conferma.';
    pin.focus();
  }else if(s==='errore'){
    prefisso=codice='';fermo('Non ho potuto completare la richiesta. Usa la procedura via mail.');
  }else fermo('Non riesco a verificare la richiesta. Controlla l’esito tra poco.');
}
function chiedi(percorso){
  var g=giro;
  post(base+percorso,{tipo:tipo,codice:codice},true).then(function(d){
    if(g===giro)leggi(d);
  },function(x){
    if(g!==giro)return;
    if(percorso==='conferma'&&!(x&&x.risposta))z=setTimeout(controlla,2000);
    else fermo(x&&x.risposta===429?limite():'Non riesco a verificare la richiesta. Controlla l’esito o usa la procedura via mail.');
  });
}
function controlla(){
  if(!codice)return;
  blocca(true);verifica.hidden=true;avviso.textContent='Sto verificando la richiesta…';chiedi('stato');
}
function err(t,campo){
  e.textContent=t;
  if(campo){m.setAttribute('aria-invalid','true');m.focus();}else m.removeAttribute('aria-invalid');
}
m.addEventListener('input',function(){err('');});
f.addEventListener('submit',function(v){
  v.preventDefault();
  if(invio||f.hidden)return;
  var a=m.value.trim(),g=giro;
  if(!a)return err('Scrivi il tuo indirizzo email.',true);
  if(!/^[^\s@]+@[^\s@]+$/.test(a))return err('Controlla l’indirizzo email. Sembra incompleto.',true);
  err('');blocca(true);
  function errore(x){
    if(g!==giro)return;
    blocca(false);
    var s=x&&x.risposta;
    if(s===400)return err('Controlla l’indirizzo email o usa la procedura via mail.',true);
    err(s===429?limite():'Non ho potuto verificare l’invio del codice. Puoi usare la procedura via mail.');
  }
  post(base+'codice/'+tipo,{email:a,sito:f.sito.value},true).then(function(d){
    if(g!==giro)return;
    if(!d||typeof d.stato!=='string'||!/^[A-Za-z0-9_-]{35}$/.test(d.stato))return errore();
    prefisso=d.stato;blocca(false);m.value='';f.hidden=true;r.hidden=riparti.hidden=false;pin.focus();
  },errore);
});
pin.addEventListener('input',function(){
  pin.value=pin.value.replace(/[\s-]/g,'');pin.removeAttribute('aria-invalid');avviso.textContent='';
});
pin.addEventListener('keydown',function(v){
  if(v.key==='Enter'&&!v.repeat&&!v.isComposing){v.preventDefault();ok.click();}
});
ok.addEventListener('click',function(){
  if(invio||r.hidden||riga.hidden||!prefisso)return;
  if(!/^[0-9]{8}$/.test(pin.value)){
    pin.setAttribute('aria-invalid','true');avviso.textContent='Inserisci le 8 cifre del codice ricevuto via mail.';pin.focus();return;
  }
  codice=prefisso+pin.value;pin.value='';n=0;blocca(true);riga.hidden=riparti.hidden=true;
  esito('Sto verificando la richiesta…');chiedi('conferma');
});
riparti.addEventListener('click',function(){if(!invio){pronto();m.focus();}});
verifica.addEventListener('click',function(){if(!invio){n=0;controlla();}});
window.addEventListener('pagehide',pronto);
pronto();
})();</script>
"""

# Il link conserva il codice dopo il cancelletto. All’apertura lo togliamo dalla
# barra. Solo il pulsante può modificare la lista. Dopo un guasto si legge lo stato.
NL_JS_CONFERMA = """<script>(function(){
var q=document.querySelector('.nl-conferma');if(!q)return;
var S=q.dataset.servizio,T=location.pathname.indexOf('/cancellazione/')>0?'cancellazione':'iscrizione',h=document.querySelector('h1'),H=h.textContent,D=document.title,b=q.querySelector('.nl-si'),k='',n=0,z=0,giro=0,ora='';
""" + _NL_POST + """function vista(x){
  if(x===ora)return;
  ora=x;var t='';
  q.querySelectorAll('[data-stato]').forEach(function(p){
    var si=p.dataset.stato.split(' ').indexOf(x)>=0;
    p.hidden=!si;
    if(si&&p.dataset.titolo)t=p.dataset.titolo;
  });
  h.textContent=t||H;document.title=t?t+' | Riccardo Benotti':D;
  if(x!=='attesa'&&x!=='pronto')q.querySelector('.nl-stato').focus();
}
function chiedi(u){return post(S+u,{codice:k,tipo:T},true);}
function vale(g,x){return function(d){if(g===giro)x(d);};}
function guasto(x){clearTimeout(z);vista(x&&x.risposta===429?'limite':'guasto');}
function stato(){
  if(!window.fetch)return guasto();
  chiedi('/stato').then(vale(giro,leggi),vale(giro,guasto));
}
function leggi(d){
  var s=d&&d.stato;
  if(s==='valido'){b.disabled=false;vista('pronto');}
  else if(s==='in_corso'){
    if(n<30){vista('in_corso');z=setTimeout(vale(giro,stato),n++<10?2000:5000);}
    else vista('fermo');
  }else if(s==='fatto'||s==='scaduto'||s==='errore'){if(s!=='errore')k='';vista(s);}
  else guasto();
}
function apri(){
  var c=location.hash.slice(1);
  clearTimeout(z);giro++;n=0;k='';b.disabled=true;
  if(!c)return vista('senza');
  try{history.replaceState(null,'',location.pathname);}catch(e){return guasto();}
  if(!/^[A-Za-z0-9_-]{43}$/.test(c))return vista('scaduto');
  k=c;vista('attesa');stato();
}
b.addEventListener('click',function(){
  if(ora!=='pronto'||b.disabled||!k)return;
  b.disabled=true;n=0;vista('in_corso');
  chiedi('/conferma').then(vale(giro,leggi),vale(giro,function(x){
    if(x&&x.risposta)guasto(x);else z=setTimeout(vale(giro,stato),2000);
  }));
});
q.querySelector('.nl-riprova').addEventListener('click',function(){
  if(!k||['fermo','guasto','errore','limite'].indexOf(ora)<0)return;
  n=0;vista('attesa');stato();
});
window.addEventListener('hashchange',function(){if(location.hash.length>1)apri();});
window.addEventListener('pagehide',function(){clearTimeout(z);giro++;});
window.addEventListener('pageshow',function(v){if(v.persisted&&k){b.disabled=true;vista('attesa');stato();}});
apri();
})();</script>
"""


def newsletter_iscriviti():
    if NL_MODO == 'ripristino':
        return '<div id="via-mail">' + _nl_vecchia() + '</div>'
    return newsletter_modulo() if NL_MODULO else _nl_vecchia()


def newsletter_box(dove, tag='h3'):
    if not NL_ON:
        return ''
    azione = newsletter_modulo() if NL_MODULO else f'<div class="nl-azione">{NL_VAI}<p class="nl-nota">Bastano due mail: ti spiego come.</p></div>'
    return (f'\n    <aside class="nl-box nl-{dove}" aria-labelledby="nl-t-{dove}"><div class="nl-testo"><{tag} class="nl-tit" id="nl-t-{dove}">{NL_TIT}</{tag}>{CHIUSA if dove == "home" else ""}'
            f'<p>La domenica ti scrivo una lettera sulla settimana del Papa. Dentro ci sono anche il podcast, le date da segnare e le puntate da rileggere.</p>'
            f'<p class="nl-piu"><a href="/newsletter/">Com’è fatta la newsletter</a></p></div>{azione}</aside>\n    ')


def newsletter_home():
    """In home, accanto al podcast: senza riquadro."""
    if not NL_ON:
        return ''
    azione = newsletter_modulo() if NL_MODULO else f'{NL_VAI}<p class="nl-nota">Bastano due mail: ti spiego come.</p>'
    return (f'<div class="nl-home"><h3><a href="/newsletter/">{NL_TIT}</a></h3>'
            f'<p>La domenica ti scrivo una lettera sulla settimana del Papa, con le date da segnare e le puntate da rileggere.</p>{azione}</div>')


def newsletter_js():
    """Lo script del modulo, per le pagine che lo contengono."""
    return NL_JS if NL_ON and NL_MODULO else ''


# ---------------------------------------------------------------- le lettere
def lettere():
    """Le lettere da mostrare, dalla più recente. Prove e numeri futuri restano fuori (in locale si vedono con NL_LETTERE=1)."""
    f = ROOT / 'data' / 'lettere.json'
    voci = json.loads(f.read_text()) if f.exists() else []
    oggi = datetime.date.today().isoformat()
    voci = [v for v in voci if os.environ.get('NL_LETTERE') or (v['pubblicata'] and v['data'] <= oggi)]
    return sorted(voci, key=lambda v: v['data'], reverse=True)


def _nl_testata(h1, sinistra, destra):
    t = 'h1' if h1 else 'p'
    return f'''<header class="nl-testata">
      <p class="nl-autore"><a href="/" rel="author">Riccardo Benotti</a></p>
      <{t} class="nl-serie">{NL_NOME if h1 else f'<a href="/newsletter/">{NL_NOME}</a>'}</{t}>
      <div class="nl-filo">{NL_NODO}</div>
      <p class="nl-sotto"><span>{sinistra}</span><span>{destra}</span></p>
    </header>'''


def _nl_ultima():
    """Sotto il modulo: l'ultima lettera pubblicata e, dalla seconda in poi, l'archivio."""
    ll = lettere()
    if not ll:
        return ''
    v = ll[0]
    tit = 'Leggi la prima lettera' if len(ll) == 1 else 'Leggi l’ultima lettera'
    out = (f'<section class="nl-ultima"><h2>{tit}</h2><article><p class="lt-data"><time datetime="{v["data"]}">{data_it(v["data"])}</time></p>'
           f'<h3><a href="/newsletter/{v["data"]}/">{html.escape(v["titolo"], quote=False)}</a></h3><p class="nl-frase">«{html.escape(v["frase"], quote=False)}»</p></article></section>')
    if len(ll) > 1:
        li = ''.join(f'<li><time datetime="{x["data"]}">{data_it(x["data"])}</time> <a href="/newsletter/{x["data"]}/">{html.escape(x["titolo"], quote=False)}</a></li>' for x in ll[1:])
        out += f'\n    <section class="nl-archivio"><h2>Le lettere precedenti</h2><ul>{li}</ul></section>'
    return out


def _nl_lettera(v, prima, dopo):
    path = f'/newsletter/{v["data"]}/'
    testo = (ROOT / 'data' / 'lettere' / (v['data'] + '.html')).read_text()
    bric, bld = _briciole([('Home', '/'), ('Newsletter', '/newsletter/'), (v['titolo'], path)])
    vic = ''
    if prima or dopo:
        vic = '<nav class="vicine" aria-label="Lettere vicine">' + ''.join(
            f'<a href="/newsletter/{x["data"]}/" rel="{r}"><span class="label">{e}</span>{html.escape(x["titolo"], quote=False)}</a>' if x else '<span></span>'
            for x, r, e in ((prima, 'prev', '← Lettera precedente'), (dopo, 'next', 'Lettera successiva →'))) + '</nav>'
    chiusa = '<p>Hai ricevuto questa lettera da un amico? <a href="/newsletter/#iscrizione">Iscriviti</a></p>'
    if NL_CONFERME:
        chiusa += '<p><a href="/newsletter/cancellazione/">Cancella l’iscrizione</a></p>'
    body = f'''<div class="wrap">
  <main id="contenuto" class="pagina pagina-nl pagina-lettera">
    {bric}
    <article>
    {_nl_testata(False, 'La lettera della domenica', f'<time datetime="{v["data"]}">{data_it(v["data"])}</time> · N. {v["numero"]:02d}')}
    <h1 class="lt-h1">{v['titolo_html']}</h1>
    {testo.strip()}
    <footer class="lt-fine">{chiusa}</footer>
    </article>
    {vic}
  </main>
</div>
'''
    img = v['foto'] + '-1200.webp' if v.get('foto') else None
    art = {"@type": "BlogPosting", "@id": SITE + path + '#lettera', "headline": v['titolo'], "description": v['descrizione'], "datePublished": v['data'], "dateModified": v.get('modificata', v['data']),
           "inLanguage": "it", "url": SITE + path, "mainEntityOfPage": SITE + path, "author": {"@type": "Person", "@id": SITE + "/#riccardo-benotti", "name": "Riccardo Benotti", "url": SITE + "/"},
           "publisher": {"@id": SITE + "/#riccardo-benotti"}, "isPartOf": {"@type": "Periodical", "name": NL_NOME, "url": SITE + "/newsletter/"}, "about": LEONE_LD}
    if img:
        art["image"] = {"@type": "ImageObject", "url": f'{SITE}/img/{img}', "creditText": v['credito'], "copyrightNotice": "© " + v['credito'],
                        "creator": {"@type": "Organization", "name": v['credito']}, "license": SITE + "/crediti/", "acquireLicensePage": SITE + "/crediti/"}
    _pagina(f'{v["titolo"]} | La lettera della domenica', v['descrizione'], path, body, [art, bld], og_type='article', img=img)
    return (path, v.get('modificata', v['data']), *([img] if img else []))


NL_LINK_USCITA = ' In fondo alla lettera trovi il link alla pagina <a href="/newsletter/cancellazione/">Cancella l’iscrizione</a>.' if NL_CONFERME else ''
NL_PRIVACY_MAIL = f'''<h2 id="newsletter">Newsletter</h2>
    <p>Titolare del trattamento è Riccardo Benotti, Roma, <a href="mailto:info@riccardobenotti.it">info@riccardobenotti.it</a>. Per ricevere «{NL_NOME}» invia una mail e rispondi alla richiesta di conferma. Solo dopo la conferma il tuo indirizzo entra nella lista. Lo uso per inviarti la lettera e gestire l’iscrizione. Conservo traccia della conferma per documentare il consenso.</p>
    <p>La base giuridica è il consenso (articolo 6, paragrafo 1, lettera a, del Regolamento UE 2016/679), dato con la mail di iscrizione e ripetuto rispondendo alla richiesta di conferma.</p>
    <p>L’elenco e gli invii stanno nella posta di questo sito, fornita da Aruba S.p.A., via San Clemente 53, Ponte San Pietro (Bergamo), che tratta i dati per conto del titolare. Gli indirizzi non vengono ceduti ad altri.</p>
    <p>La newsletter non contiene strumenti per registrare chi la apre. Le immagini si caricano da questo sito, ospitato su GitHub Pages.</p>
    <p>Per cancellarti, scrivi a <a style="overflow-wrap:anywhere" href="mailto:{NL_NO}">{NL_NO}</a> dall’indirizzo a cui ricevi la lettera e rispondi alla richiesta di conferma.{NL_LINK_USCITA} La cancellazione ha effetto al più tardi entro 48 ore. Per sapere quali dati sono conservati, per correggerli o per farli eliminare si scrive a <a href="mailto:info@riccardobenotti.it">info@riccardobenotti.it</a>. Resta il diritto di presentare un reclamo al <a href="https://www.garanteprivacy.it/">Garante per la protezione dei dati personali</a>.</p>
    '''


# ---------------------------------------------------------------- informativa
# Va riletta ogni volta che cambia il servizio: fornitori, tempi e conservazione devono coincidere con quello che il servizio fa davvero.
NL_PRIVACY_SITO = f'''<h2 id="newsletter">Newsletter</h2>
    <p>Titolare del trattamento è Riccardo Benotti, Roma, <a href="mailto:info@riccardobenotti.it">info@riccardobenotti.it</a>. Per ricevere la newsletter «{NL_NOME}» serve un solo dato, l’indirizzo email, usato soltanto per spedire la lettera e per gestire l’iscrizione.</p>
    <p>Ricevi la lettera perché hai confermato la tua iscrizione o perché il tuo indirizzo email compare in un elenco pubblico.</p>
    <p>Quando compili il modulo ricevi via mail un codice di 8 cifre valido per 15 minuti. Per completare l’iscrizione, inseriscilo nella stessa pagina e premi il pulsante di conferma. Puoi usare la stessa procedura per <a href="/newsletter/cancellazione/">cancellarti tramite il modulo</a>.</p>
    <p>Per cancellarti via email, rispondi alla lettera con «Cancellami» oppure scrivi a <a style="overflow-wrap:anywhere" href="{NL_USCITA_EMAIL}">newsletter@riccardobenotti.it</a> dall’indirizzo a cui ricevi la lettera. Non serve un’altra conferma.</p>
    <p>Per chi si iscrive la base giuridica è il consenso (articolo 6, paragrafo 1, lettera a, del Regolamento UE 2016/679). Si può revocare in qualsiasi momento, cancellandosi.</p>
    <p>L’elenco degli iscritti è uno solo e sta nella posta di questo sito, fornita da Aruba S.p.A., via San Clemente 53, Ponte San Pietro (Bergamo), da cui partono anche le lettere e le mail di conferma. Le richieste inviate tramite il modulo passano da un servizio ospitato da Cloudflare, Inc. (Stati Uniti). Entrambe le società trattano i dati per conto del titolare. Gli indirizzi non vengono ceduti ad altri.</p>
    <p>Il servizio conserva il tuo indirizzo email in forma cifrata nell’archivio attivo. Se non confermi, la richiesta viene eliminata alla scadenza del codice, dopo 15 minuti. Se confermi, il servizio rimuove l’indirizzo dall’archivio attivo al termine dell’operazione e comunque entro 15 minuti dalla conferma.</p>
    <p>Per limitare gli abusi, il servizio ricava dall’IP e dall’indirizzo email codici pseudonimi (HMAC). Il codice dell’IP serve per un’ora all’avvio della richiesta e per un minuto nelle verifiche. Quello dell’indirizzo email serve per 24 ore a limitare le richieste.</p>
    <p>Per documentare l’iscrizione confermata sul sito, il servizio registra un codice distinto ricavato dall’indirizzo email e la data e l’ora della conferma. La rimozione di questa prova è programmata 12 mesi dopo che il servizio ha riscontrato la cancellazione. Se ti cancelli via mail, la cancellazione dalla lista e il riscontro del servizio possono avvenire in momenti diversi. Se il riscontro manca, il termine non decorre.</p>
    <p>Dopo la rimozione dall’archivio attivo del servizio, i dati possono restare recuperabili nelle copie di ripristino di Cloudflare fino a 30 giorni. Questi tempi riguardano il servizio del modulo. I messaggi di gestione della lista possono restare nella casella di posta su Aruba anche dopo la cancellazione dell’iscrizione.</p>
    <p>La newsletter non contiene strumenti per registrare chi la apre. Le immagini si caricano da questo sito, ospitato su GitHub Pages. Le pagine di conferma non hanno statistiche di visita.</p>
    <p>Se il modulo non funziona, per iscriverti scrivi a <a style="overflow-wrap:anywhere" href="mailto:{NL_SI}">{NL_SI}</a> e rispondi alla richiesta di conferma. Per sapere quali dati sono conservati, per correggerli o per farli eliminare si scrive a <a href="mailto:info@riccardobenotti.it">info@riccardobenotti.it</a>. Resta il diritto di presentare un reclamo al <a href="https://www.garanteprivacy.it/">Garante per la protezione dei dati personali</a>.</p>
    '''


def newsletter_privacy(body):
    """Informativa nella pagina Crediti e privacy, solo quando la newsletter è in linea."""
    if not NL_ON:
        return body
    if NL_CONFERME:
        it = 'Questo sito non usa cookie. Per iscriverti alla <a href="#newsletter">newsletter</a> o per cancellarti ti chiedo solo l’indirizzo email.</p>'
        en = 'this site uses no cookies. To unsubscribe, reply to the newsletter with “Cancellami” or email newsletter@riccardobenotti.it from the address that receives it. No further confirmation is needed. If you use the online form to subscribe or unsubscribe, enter the eight-digit code sent by email on the same page within 15 minutes and confirm your request. The newsletter is also sent to email addresses that appear in public lists. The mailing list is held by Aruba. The form service runs on Cloudflare. It uses pseudonymous codes derived from the IP and email address to limit abuse and a separate code to document confirmed subscriptions. For retention periods, see the <a href="#newsletter">newsletter notice in Italian</a>.'
    else:
        it = 'Questo sito non usa cookie e non ha moduli da compilare. Per la <a href="#newsletter">newsletter</a> ti chiedo solo l’indirizzo email. L’iscrizione avviene via mail.</p>'
        en = 'this site uses no cookies and has no forms. To subscribe to the Italian newsletter, send an email and reply to the confirmation request. Your email address is stored in the Aruba mailing list to deliver the newsletter and manage your subscription. To unsubscribe, write to filo-unsubscribe@riccardobenotti.it from the same account and reply to the confirmation request.'
    for a, b in (('Questo sito non usa cookie, non ha moduli da compilare e non chiede dati personali.</p>', it),
                 ('this site uses no cookies, has no forms and asks for no personal data.', en),
                 ('    <p>Per qualsiasi domanda: <a', '    ' + (NL_PRIVACY_SITO if NL_CONFERME else NL_PRIVACY_MAIL) + '<h2>Contatti</h2>\n    <p>Per qualsiasi domanda: <a')):
        assert body.count(a) == 1, a
        body = body.replace(a, b)
    return body


# ---------------------------------------------------------------- le pagine
def _nl_prova(tipo):
    """Il solo collaudo usa il modulo su una pagina priva di statistiche.
    Il frammento sceglie la vista. L'autorizzazione è verificata dal servizio
    e unicamente la casella di prova può ricevere la mail.
    """
    if NL_MODO != 'ripristino' or not NL_PROVA:
        return '', NL_JS_CONFERMA
    tpl = ('<template id="nl-prova"><p class="intro">Prova riservata. Solo la casella abilitata può ricevere il link.</p>'
           '<div class="nl-box nl-solo"><div><label for="nl-test-email">Indirizzo abilitato</label>'
           '<div class="nl-riga"><input id="nl-test-email" type="email" required autocomplete="off" spellcheck="false">'
           '<button class="nl-btn" id="nl-test-avvia" type="button">Invia il link di prova</button></div>'
           '<p id="nl-test-info" role="status" aria-live="polite"></p></div></div></template>')
    prova = """if(location.hash==='#prova-modulo'){
  history.replaceState(null,'',location.pathname);
  var title=document.querySelector('h1'),view=document.getElementById('nl-prova');
  title.textContent='Verifico la disponibilità del modulo';
  function stop(){title.textContent='Il modulo di prova è spento';}
  if(!window.fetch){stop();return;}
  var finito=false,attesa=setTimeout(function(){finito=true;stop();},8000);
  fetch(q.dataset.servizio+'/prova',{method:'POST',credentials:'omit',cache:'no-store',redirect:'error',referrerPolicy:'strict-origin'}).then(function(r){
    clearTimeout(attesa);
    if(finito||r.status!==204){stop();return;}
    title.textContent=location.pathname.indexOf('/cancellazione/')>=0?'Prova di cancellazione':'Prova di iscrizione';
    q.replaceWith(view.content.cloneNode(true));
    var email=document.getElementById('nl-test-email'),start=document.getElementById('nl-test-avvia'),info=document.getElementById('nl-test-info');
    var tipo=location.pathname.indexOf('/cancellazione/')>=0?'cancellazione':'iscrizione';
    start.addEventListener('click',function(){
      if(start.disabled||!email.reportValidity())return;
      start.disabled=true;email.readOnly=true;info.textContent='Invio in corso…';
      post(q.dataset.servizio+'/'+tipo,{email:email.value.trim(),sito:''},false).then(function(code){
        if(code===200){email.value='';info.textContent='Controlla la casella abilitata.';}
        else info.textContent='Richiesta non accolta ('+code+').';
      }).catch(function(){info.textContent='Invio non verificato. Controlla la posta.';});
    });
  }).catch(function(){clearTimeout(attesa);stop();});
  return;
}
"""
    return tpl, NL_JS_CONFERMA.replace('if(!q)return;', 'if(!q)return;'+prova,1)


def _nl_servizio(path, h1, contenuto, conferma=False):
    """Pagine di servizio: fuori dai motori di ricerca. Quelle di conferma anche senza statistiche, per tenere separati i link personali."""
    pag = head('it', f'{h1} | Riccardo Benotti', h1 + '.', path).replace(ROBOTS, '<meta name="robots" content="noindex">')
    if conferma:
        modello, script_conferma = _nl_prova('cancellazione' if '/cancellazione/' in path else 'iscrizione')
        contenuto += modello
        pag, n = re.subn(r'<script defer src="(?:https://(?:static\.cloudflareinsights\.com|cloud\.umami\.is)/|/statistiche\.js)[^>]*></script>\n?', '', pag)
        assert n == 3, 'statistiche ancora presenti nella pagina di conferma'
        pag = pag.replace('<meta name="robots"', '<meta name="referrer" content="no-referrer">\n<meta name="robots"', 1)
    write(path, pag + nav('it', False, '/en/') + f'<div class="wrap"><main id="contenuto" class="pagina pagina-nl"><span class="label gold"><a href="/newsletter/">Newsletter</a></span>\n    <h1>{h1}</h1>\n    {contenuto}</main></div>\n'
          + footer('it') + (script_conferma if conferma else NL_JS if 'class="nl-form"' in contenuto else NL_JS_COPIA if 'class="nl-copia"' in contenuto else '') + '</body>\n</html>\n')


def _nl_conferma(tipo):
    si = tipo == 'iscrizione'
    da_capo = '/newsletter/#iscrizione' if si else '/newsletter/cancellazione/'
    alternativa = ('/newsletter/#via-mail' if NL_CONFERME else '/newsletter/#iscrizione') if si else '/newsletter/cancellazione/#via-mail'
    dopo = 'Grazie, ci leggiamo domenica.' if si else 'Non riceverai più la lettera.'
    return (f'<div class="nl-conferma" data-servizio="{NL_SRV}">'
            f'<div class="nl-stato" role="status" aria-live="polite" tabindex="-1">'
            f'<div data-stato="attesa" hidden><p class="intro">Controllo il link.</p></div>'
            f'<div data-stato="pronto" hidden><p class="intro">{"Premi il pulsante e la lettera della domenica arriverà anche a te." if si else "Premi il pulsante per non ricevere più la lettera della domenica."}</p></div>'
            f'<div data-stato="in_corso fermo" hidden><p class="intro">La verifica è in corso. Puoi riaprire il link più tardi.</p></div>'
            f'<div data-stato="fatto" data-titolo="{"Iscrizione confermata" if si else "Cancellazione confermata"}" hidden><p class="intro">{dopo}</p></div>'
            f'<div data-stato="scaduto" data-titolo="Il link non è valido o è scaduto" hidden><p class="intro"><a href="{da_capo}">Chiedine uno nuovo</a>.</p></div>'
            f'<div data-stato="senza" data-titolo="Apri il link della mail" hidden><p class="intro">Per la tua sicurezza il link personale non resta nella barra del browser. Torna alla mail e aprilo di nuovo.</p><p>Non l’hai ricevuta? <a href="{da_capo}">Chiedine un’altra</a>.</p></div>'
            f'<div data-stato="errore" data-titolo="Non ho potuto verificare la richiesta" hidden><p class="intro">Prima di inviare una nuova richiesta, controlla l’esito riaprendo il link della mail. Se il problema continua, <a href="mailto:info@riccardobenotti.it">scrivimi</a>.</p></div>'
            f'<div data-stato="guasto" hidden><p class="intro">Il servizio non è disponibile in questo momento. Se hai già confermato, riapri il link più tardi e controlla l’esito. Altrimenti puoi usare la <a href="{alternativa}">procedura via mail</a>.</p></div>'
            f'<div data-stato="limite" hidden><p class="intro">Ci sono state troppe richieste. Riapri il link più tardi per controllare l’esito. Se non hai già confermato puoi usare la <a href="{alternativa}">procedura via mail</a>.</p></div></div>'
            f'<p class="nl-azioni"><span data-stato="pronto" hidden><button class="nl-btn nl-si" type="button" style="max-width:100%;overflow-wrap:anywhere">{"Confermo l’iscrizione" if si else "Confermo la cancellazione"}</button></span>'
            f'<span data-stato="fermo guasto errore limite" hidden><button class="nl-btn nl-riprova" type="button">Controlla adesso</button></span></p>'
            f'<noscript><p>{_nl_via_mail(tipo, "Per confermare, apri il link in un browser con JavaScript attivo. In alternativa puoi procedere via mail.")}</p></noscript></div>')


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
    ultima = _nl_ultima()
    ultima = ultima and '\n    ' + ultima
    addio = 'Puoi <a href="/newsletter/cancellazione/">cancellarti</a> in ogni momento.' if NL_CONFERME else 'Per cancellarti c’è un link in fondo a ogni numero.'
    altra = f'\n    <p class="nl-altra" id="via-mail">{_nl_via_mail("iscrizione", "Il modulo non funziona? Puoi iscriverti via mail.")}</p>' if NL_MODULO else ''
    body = f'''<div class="wrap">
  <main id="contenuto" class="pagina pagina-nl">
    {bric}
    {_nl_testata(True, 'La lettera della domenica', 'Newsletter gratuita')}
    <p class="intro">La domenica ti scrivo. È una lettera su papa Leone XIV, su quello che ha detto in settimana e su quello che, scrivendone ogni giorno, mi era passato davanti troppo in fretta.</p>
    <div class="nl-box nl-solo" id="iscrizione">{newsletter_iscriviti()}</div>{altra}{ultima}
    <section><h2>Che cosa trovi</h2>
    <dl class="nl-voci">{''.join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in voci)}</dl></section>
    <section class="nl-firma"><h2>Il tuo indirizzo</h2>
    <p>Uso il tuo indirizzo per inviarti la lettera e gestire l’iscrizione. Non registro chi apre la lettera. {addio} <a class="nl-intera" href="/crediti/#newsletter">L’informativa completa</a></p>
    <p class="nl-riccardo"><img src="/img/ritratto-2026b-180.webp" width="180" height="180" alt=""><span>Riccardo</span></p></section>
  </main>
</div>
'''
    graph = [{"@type": "WebPage", "@id": SITE + path, "url": SITE + path, "name": title, "description": desc, "inLanguage": "it", "dateModified": NL['aggiornata'],
              "author": {"@id": SITE + "/#riccardo-benotti"}, "publisher": {"@id": SITE + "/#riccardo-benotti"}, "about": LEONE_LD}, bld]
    body += NL_JS if NL_MODULO else NL_JS_COPIA
    # Anteprima per WhatsApp e i social. Se si cambia l'immagine, va cambiato anche il nome del file: le app conservano quella vecchia.
    alt_img = 'Leone, il filo della settimana. La settimana del Papa, ogni domenica. Iscriviti gratis alla newsletter di Riccardo Benotti'
    _pagina(title, desc, path, body, graph, img='newsletter-iscriviti.jpg', extra='<meta property="og:image:width" content="1200">\n<meta property="og:image:type" content="image/jpeg">\n<meta property="og:image:height" content="630">\n'
            f'<meta property="og:image:alt" content="{alt_img}">\n<meta name="twitter:image:alt" content="{alt_img}">\n',
            og=(f'Iscriviti a {NL_NOME}', 'La domenica ti scrivo una lettera sulla settimana di papa Leone XIV. È gratuita, basta la tua mail.'))
    urls = [(path, max([NL['aggiornata']] + [v['data'] for v in lettere()]))]
    ll = lettere()
    for i, v in enumerate(ll):
        urls.append(_nl_lettera(v, ll[i + 1] if i + 1 < len(ll) else None, ll[i - 1] if i else None))
    if NL_CONFERME:
        _nl_servizio('/newsletter/conferma/', 'Conferma l’iscrizione', _nl_conferma('iscrizione'), conferma=True)
        _nl_servizio('/newsletter/cancellazione/conferma/', 'Conferma la cancellazione', _nl_conferma('cancellazione'), conferma=True)
        addio = ('<p class="intro" id="via-mail">Il pulsante apre un messaggio già pronto. Controlla che il mittente sia l’indirizzo a cui ricevi la lettera e premi <strong>Invia</strong>. Non serve un’altra conferma.</p>\n    '
                 f'<p class="nl-azioni"><a class="nl-btn nl-uscita" href="{NL_USCITA_EMAIL}">Cancellami via email</a></p>\n    '
                 '<p class="nl-altra">Se la posta non si apre, rispondi alla lettera con «Cancellami» oppure scrivi a <span style="overflow-wrap:anywhere">newsletter@riccardobenotti.it</span>.</p>\n    ')
        if NL_MODULO:
            addio += ('<details class="nu-d" style="margin-top:1.6rem"><summary>In alternativa, usa il modulo con conferma via email</summary>\n    '
                     f'<div class="nl-box nl-solo" id="cancellazione">{newsletter_modulo("cancellazione")}</div></details>\n    ')
        addio += '<p class="nl-altra"><a href="/crediti/#newsletter">Informativa sulla privacy</a></p>'
        _nl_servizio('/newsletter/cancellazione/', 'Cancella l’iscrizione', addio)
        _nl_servizio('/newsletter/controllate-la-posta/', 'Controlla la posta', '<p class="intro">Apri il link che riceverai e conferma sul sito. Il link vale 24 ore.</p>\n    <p>Se non trovi la mail, guarda anche nello spam.</p>\n    <noscript><p>Apri il link in un browser con JavaScript attivo. In alternativa, puoi <a href="/newsletter/#iscrizione">iscriverti</a> o <a href="/newsletter/cancellazione/#via-mail">cancellarti</a> via mail.</p></noscript>')
    return urls
