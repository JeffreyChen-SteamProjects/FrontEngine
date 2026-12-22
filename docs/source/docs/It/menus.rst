Preimpostazioni e impostazioni
------------------------------

Menu Funzioni

**Funzioni**, il primo menu, raccoglie tutti gli strumenti per scopo (media, scene e sfondo, widget, concentrazione e cura degli occhi, presentazioni, acquisizione, mascotte, automazione, contenuti e Workshop, controllo delle sovrapposizioni, impostazioni e aiuto), più *Cerca funzioni* (Ctrl+K), *Fissate* e *Recenti*. Le voci aprono le stesse pagine ed eseguono gli stessi comandi di prima, quindi scorciatoie, preset, regole, telecomando dal telefono e MIDI continuano a funzionare; i menu Preset, Impostazioni, Lingua e Aiuto vi compaiono così come sono. I gruppi della barra laterale si chiudono con un clic sull’intestazione e restano chiusi. Il menu dell’area di notifica offre *Apri la casa delle mascotte*. Ogni pagina ha un'icona nella barra laterale; la casella di ricerca in alto (Ctrl+K) apre i comandi. La barra dei menu ha quattro menu: Funzioni, Preimpostazioni, Impostazioni (la lingua è la prima voce) e Aiuto (con la documentazione online). Su una finestra larga le schede delle pagine di impostazione restano in una colonna centrata; la casa degli animali e l'editor di scene usano tutta la larghezza.

Menu Preimpostazioni

* Salva preimpostazione… - le impostazioni di tutte le pagine, sotto un nome.
* Carica preimpostazione… - richiamarla.
* Elimina preimpostazione…
* Esporta… / Importa… - spostarla fra macchine come file json.
* Esporta pacchetto (+contenuti) / Importa pacchetto (+contenuti) - lo stesso, ma
  con le immagini, i video e i suoni che usa, in uno zip.
* Imposta come preimpostazione di avvio… - applicarla all'avvio di FrontEngine.
* Importa contenuti Workshop… - installare le preimpostazioni a cui sei iscritto
  su Steam.

Menu Impostazioni

Ogni impostazione è anche nella pagina **Impostazioni** della barra laterale, subito sotto il Centro
di controllo: le stesse voci negli stessi gruppi - Aspetto, Avvio, Automazione, Scorciatoie e
telecomando, Privacy e dati, Avanzate -, ognuna con una riga che dice che cosa fa e se è attiva.
*Tutte le impostazioni…* la apre dal menu, e i comandi (Ctrl+K) trovano ogni impostazione per nome.
Nel menu i gruppi sono sottomenu, sotto la lingua e il tema.

* Lingua - la prima voce: sette lingue, cambiate subito; quella in uso ha il segno di spunta.
* Scorciatoie… - combinazioni globali per nascondi tutto, mostra tutto, chiudi
  tutto, disattiva l'audio, opacità su e giù, pagina successiva della dashboard,
  blocco, fermo immagine, elenco scorciatoie e riproduci/pausa, traccia
  successiva e precedente, e lo spostamento della finestra in primo piano sullo
  schermo successivo mantenendone le proporzioni.
* Tema - segui il sistema, chiaro o scuro. La finestra è fatta di vetri sovrapposti su una copia sfocata dello sfondo del desktop o, se nello stesso menu «Sfondo dal desktop» è disattivato, su un’immagine integrata; le pagine delle mascotte e le loro finestre usano una tinta calda e il carattere arrotondato jf open huninn (il cinese semplificato mantiene il carattere di sistema).
* Tema giorno/notte programmato - chiaro di giorno, scuro di notte.
* Avvia con il sistema - aprire FrontEngine all'accesso.
* Ripristina l'ultima sessione - ogni pagina conserva le impostazioni lasciate; gli overlay non vengono riavviati.
* Carica plugin (avanzato) - i plugin sono Python e girano con gli stessi
  privilegi di FrontEngine; installa solo quelli di cui ti fidi.
* Pausa intelligente… - mettere via gli overlay mentre un'applicazione è a
  schermo intero, a batteria, o quando certe applicazioni sono in primo piano.
* Mantieni lo schermo attivo - impedisce allo schermo di spegnersi finché c'è
  qualcosa a video. Viene rilasciato quando disattivi l'opzione e alla chiusura di
  FrontEngine, tornando alle normali impostazioni di risparmio energetico.
* Profili applicazione… - applicare una preimpostazione quando una data
  applicazione passa in primo piano.
* Promemoria… - un messaggio ogni tot minuti, o a un'ora precisa.
* Regole… - «quando valgono queste condizioni, fai questo». Giorno della
  settimana, fascia oraria e applicazione in primo piano si combinano; l'azione
  applica un preset, nasconde, mostra o chiude gli overlay, oppure imposta la
  qualità. Una condizione vuota significa «qualsiasi», e una regola parte una
  volta quando le condizioni iniziano a valere, non di continuo.
* Salvaschermo… - dopo tot minuti senza mouse né tastiera, mette a schermo
  l'overlay di una pagina scelta; muovere il mouse lo toglie. Usa quella pagina
  così come l'hai impostata e chiude solo ciò che ha aperto: quello che avevi
  lasciato attivo è ancora lì al ritorno.
* Preimpostazione pianificata… - applicare una preimpostazione a un orario, nei
  giorni scelti. Senza giorni selezionati, tutti i giorni. Scatta al superamento
  dell'ora: avviare più tardi non la recupera.
* Modalità vetrina… - ruotare una lista di preimpostazioni a tempo, per una
  macchina lasciata accesa come display. La finestra principale può intanto
  andare nell'area di notifica - ma solo se ce n'è una da cui richiamarla.
* Controllo dal telefono: Impostazioni → Controllo remoto usa solo HTTPS, un token nuovo a ogni avvio e un elenco fisso di azioni. Il telefono non considera automaticamente attendibile il certificato autofirmato. Esporta il certificato pubblico e confronta l’impronta SHA-256 visualizzata prima di importarlo o approvarlo nelle impostazioni del telefono/browser. La chiave privata resta nella cartella dati dell’utente. Cambi IP, scadenza o rigenerazione possono richiedere una nuova approvazione. Se TLS non parte, non si torna a HTTP.
* Privacy nella condivisione schermo… - nascondere gli overlay da una cattura
  mentre è aperta un'applicazione per riunioni. Il confronto è sui titoli delle
  finestre, così viene individuata anche una riunione in una scheda del browser.
  Solo su Windows.
* Tempo di utilizzo… - quanto tempo passi in ogni applicazione. Resta su questa
  macchina e non viene inviato altrove.
* Cronologia degli appunti… - ciò che hai copiato di recente, con ricerca e
  fissaggio. Tenuta solo in memoria salvo richiesta contraria, perché negli
  appunti finiscono spesso delle password.
* Esporta impostazioni… / Importa impostazioni…

Menu Aiuto

* **Come si usa…** - una guida breve dentro l'applicazione: il primo overlay,
  le impostazioni comuni a tutte le pagine, e come liberare di nuovo lo schermo.
* **Elenco scorciatoie…** - le scorciatoie globali come sono realmente assegnate,
  mostrate sopra lo schermo. Riassegnarle aggiorna anche questo elenco. Premi di
  nuovo la scorciatoia, o Esc, per toglierlo.
* **Documentazione online** - apre queste pagine nel browser.
* La segnalazione problemi, e il promemoria che F12 chiude subito FrontEngine.

Plugin: abilitare il caricamento non autorizza un plugin. plugin.json o un sidecar per un singolo file dichiara versione, identità, punto d’ingresso e capacità; il consenso viene controllato prima dell’import Python e legato all’impronta del contenuto. Cambi a codice o dichiarazione richiedono nuovo consenso; i plugin vecchi richiedono fiducia completa esplicita. Impostazioni → Revoca autorizzazioni dei plugin elimina le approvazioni salvate; riavvia per scaricare il codice attivo. I plugin Python conservano tutti i privilegi dell’applicazione: dichiarazione e consenso non sono una sandbox del sistema operativo.

Rendering: Impostazioni → Rendering delle sovrapposizioni offre Automatico, GPU o Software e mostra il backend effettivo. Il compositore GPU usa texture OpenGL, shader e framebuffer per ordine, trasformazioni, opacità e ritaglio; errori di inizializzazione passano al software con una motivazione. I contenuti QPainter possono ancora essere rasterizzati sulla CPU prima del caricamento; widget web/video/nativi possono usare finestre separate. Cattura e registrazione possono leggere i fotogrammi GPU sulla CPU. Non è una promessa di cattura senza copie o accelerazione misurata. La composizione GPU delle scene comprende attualmente IMAGE, GIF e TEXT; i puppet usano una propria finestra Rigora. Quando si ridisegna una sovrapposizione, il compositore viene aggiornato dopo il completamento del disegno della finestra principale, anche quando si cambia motore di rendering o monitor. Automatico disegna le sovrapposizioni trasparenti con il normale disegno Qt: il loro contenuto viene comunque rasterizzato sulla CPU, e con alcuni driver grafici l’area trasparente di una finestra composta dalla GPU diventava nera, oscurando l’intero schermo. Solo GPU, o uno sfondo chroma key opaco, usa lì il compositore GPU; la protezione degli occhi, l’oscuramento della modalità concentrazione, i livelli di presentazione (tasti, effetti del cursore, disegno) e la lavagna disegnano sempre con Qt. Le particelle e le scene 3D sul desktop verificano che la loro superficie OpenGL mantenga la trasparenza: in caso contrario le particelle si fermano e la pagina Particelle ne indica il motivo, e una scena 3D non si avvia e segnala il motivo.

:doc:`runtime_interoperability`

Impostazioni → Permessi e capacità macOS elenca ogni funzione come disponibile, non disponibile o non supportata, indicando il motivo legato a permessi o installazione.

Apri Comandi dalla casella di ricerca in cima alla barra laterale o premi Ctrl+K / Ctrl+Maiusc+P in FrontEngine. Cerca nella lingua attuale, nelle etichette inglesi o nei nomi stabili; frecce per selezionare, Invio per eseguire. Include navigazione, cattura, note, filtro, Workshop e azioni globali. Preset/qualità accettano un valore. Preferiti e ultimi 20 comandi restano dopo il riavvio; parametri e ricerche non vengono salvati.

I nomi dei plugin non sostituiscono le voci delle pagine integrate.

Anche le pagine dei plugin caricati compaiono nella ricerca dei comandi. Aprire un risultato torna alla pagina esistente e conserva i dati inseriti.

Un nome esatto nella lingua attuale precede i preferiti e i comandi recenti. Modificare la ricerca seleziona il risultato migliore; aggiornare i preferiti o la lingua senza cambiare la ricerca mantiene il comando selezionato e il suo argomento.

Le impostazioni sono raggruppate in schede: le azioni frequenti restano visibili e i comandi secondari si trovano in Altre azioni. Mostra impostazioni apre strumenti avanzati e messaggi. Nell’editor scene il canvas affianca le schede Proprietà, Anteprima e Animazione. Nelle finestre strette campi e controlli vanno a capo; l’azione inferiore resta visibile. La ricerca mostra preferiti e suggerimenti da tastiera. Un comando fallito conserva l’input per riprovare; selezionandone un altro si cancella il parametro precedente.

Preimpostazioni → Versioni delle preimpostazioni conserva fino a 50 istantanee distinte per preimpostazione anche dopo il riavvio. Il salvataggio registra la configurazione precedente e quella nuova senza duplicati. La selezione mostra le differenze dei campi rispetto alle impostazioni attuali delle pagine. L’anteprima applica quella configurazione ai controlli; Annulla, Escape o la chiusura ripristina le impostazioni iniziali. Ripristina applica e salva la versione, annullando le modifiche alle pagine in caso di errore. Le istantanee contengono i percorsi dei media, senza copiarli; l’anteprima non apre sovrapposizioni. Le preimpostazioni JSON/ZIP esistenti rimangono compatibili. La cronologia in presets/.versions resta disponibile dopo l’eliminazione se si riutilizza il nome.

Impostazioni → Regole aggiunge priorità (-1000…1000), attesa (0…86400 secondi interi), anteprima condizioni e cronologia di sessione. Le regole attivate vengono eseguite da priorità bassa ad alta, mantenendo l’ordine della tabella a parità. L’attesa usa un orologio monotono: una transizione bloccata viene consumata e la scadenza non esegue azioni mentre le condizioni restano vere. L’anteprima verifica righe non salvate senza azioni o transizioni consumate. Gli ultimi 200 eventi conservano condizioni, contesto e risultati inviato/eseguito/errore/attesa solo in memoria. Le righe nominate non valide impediscono il salvataggio. Fino a 200 regole hanno identità distinte anche con nomi uguali; le condizioni non mostrate sono preservate. Gli errori riportati dalle azioni vengono registrati senza fermare le regole successive.

Le regole caricano, riproducono o fermano scene e mostrano, nascondono, spostano o cambiano l’opacità di livelli nominati. Seleziona la riga e Scegli scena / livello per sfogliare JSON, .fescene o .puppet e scegliere schermo principale/tutti/indice e un livello dell’editor. Un percorso vuoto riproduce la scena corrente. I file sono letti in background; un candidato fallito mantiene la riproduzione esistente. L’ultima richiesta sostituisce quelle in attesa; le azioni livello successive attendono e falliscono con essa. Livelli bloccati o assenti sono rifiutati. Le modifiche sono annullabili e aggiornano la riproduzione; opacità 0–100, posizione ±100000. Ferma annulla le richieste e chiude la riproduzione; le risorse dell’editor restano fino alla sostituzione o chiusura. La cronologia registra l’esito asincrono effettivo. Tavolozza comandi: percorso o {"path":"scene.fescene","screen":"primary"}, chiave livello per mostra/nascondi, {"layer":"title","opacity":50} o {"layer":"title","x":20,"y":30}.

Impostazioni → Cronologia immagini è separatamente facoltativa e disattivata; aprire non sorveglia né legge appunti. Applica abilita registrazione e SQLite locale opzionale. 10–200 immagini, 8–128 MiB PNG; preferiti protetti ma contati nei limiti, nuove immagini rifiutate se preferiti pieni. Ogni immagine: 16 MP/otto MiB codificata. Un worker comprime, crea miniature e scrive; ultima immagine in attesa e risultati aggregati, intermedie saltate se lento. Preferiti/elimina/cancella, copia originale, fissa e tavola in memoria. Cancella include preferiti/libera pagine; disattivare salvataggio elimina database mantenendo memoria corrente. clipboard-images.sqlite3 accanto impostazioni, database fino a 132 MiB più possibili journal temporanei. Nessun invio/OCR automatico. Uscita scollega e richiede pulizia asincrona.

Impostazioni → Cronologia e ricerca catture richiede attivazione separata; aprire non salva/riconosce. Solo catture esplicite di area da Strumenti, OCR locale nel worker senza appunti/cloud. Ricerca senza distinzione maiuscole; errori OCR mantengono immagine e motivo nel tooltip. Data locale esatta YYYY-MM-DD, campi vuoti per tutto. Copia, fissa, riferimenti, preferiti ed elimina. Opzione capture-history.sqlite3 accanto impostazioni: 10–200 catture / 8–128 MiB PNG, 16 MP/otto MiB ciascuna, database massimo 132 MiB più journal. Eliminare rimuove testo, svuotare anche preferiti, disattivare salvataggio elimina database. Solo ultima cattura in attesa; chiusura scarta attese/risultati senza aspettare OCR attivo.

Impostazioni → Libreria risorse: immagini/GIF, texture .puppet e scene JSON/.fescene con anteprime statiche, tag, ricerca senza maiuscole e preferiti. Nessuna copia/eliminazione/esecuzione; dimenticare elimina catalogo. asset-library.json vicino impostazioni: 200 voci/un MiB, 32 tag da 40 caratteri; immagini 64 MiB/16 MP, archivi 256 MiB, scene 256 livelli. Scena statica con segnaposto media, Puppet prima texture. Riferimenti: scena attuale, preset locali attivi, JSON registrati (200 preset/16 MiB); percorsi mancanti conservati. Riposizionare controlla tipo e conferma riferimenti, modifica annullabile scena attuale, ripara JSON/preset scrivibili nello spazio locale e catalogo. Testo letterale, cronologia immutabile, pacchetti, scene esterne/Workshop protetti; copie importate locali possibili. Cambi concorrenti interrompono. 50 file/16 MiB con journal atomico .asset-relink.json; recupero prima del job, conflitti conservano journal. Lock OS .asset-library.lock protegge altre istanze. Worker differito decodifica/legge/scrive; chiusura annulla scritture in attesa e ripristina modifica scena non cambiata, ignora risultati tardivi. Riavviare riproduzione dopo cambio percorso.

Aiuto → Capacità piattaforma legge prerequisiti/errori senza cattura/ascolto. Linux: pulseaudio-utils (parec), PulseAudio/PipeWire-Pulse, monitor uscita predefinito per spettro/reazione, microfono per labbra. Diversamente da picco Windows legge campioni reali; prima richiesta attiva avvia worker/figlio proprio, 2048 float puliti RAM, scaduti scartati, nessun file/invio. Stop/chiudi/esci termina solo figli propri senza join GUI, errori dispositivo/server/permesso visibili. Finestre/layout/topmost/monitor via python-xlib Linux, EWMH/XRandR fisico; opacità richiede compositor. X11 pynput richiede DISPLAY/accesso; posizionamento nativo Wayland e input globale non disponibili anche Xwayland, UI spiega/rifiuta ripristino, altre app Wayland non monitorate globalmente. Verifica protocollo su X11/Wayland isolati/Pulse virtuale; hardware audio/multimonitor Linux e Mac restano da verificare.

Il misuratore arresta la propria cattura entro 1,25 secondi dalla fine dei campioni reattivi; un nuovo campione abilitato può riavviarla.

Se le impostazioni del controllo remoto vengono chiuse durante la scelta del percorso di esportazione del certificato pubblico, la destinazione viene ignorata. Tale esportazione non crea certificati o file di output e non sovrascrive file esistenti. Annullando solo la selezione del file, è possibile riprovare nella finestra delle impostazioni ancora aperta.

In Regole, Tab passa dalla tabella agli altri controlli; le frecce spostano la selezione tra le celle. Chiudere l’editor dell’azione di scena durante la scelta del file scarta il percorso. Chiudere Regole mentre l’editor della destinazione è aperto impedisce al risultato di modificare la regola. Annullare mantiene il valore precedente; riaprire l’editor per riprovare. Confermare la destinazione modifica la bozza. Confermare Regole per salvarla.

Nell’editor del testo riconosciuto e nell’elenco delle preimpostazioni per la rotazione, Tab passa al controllo successivo e Maiusc+Tab torna indietro senza modificare il testo. Invio aggiunge ancora una nuova riga. La tastiera permette di raggiungere Copia o l’intervallo di rotazione, poi di chiudere o annullare. Annullare mantiene inalterate le impostazioni di rotazione salvate.

Se il salvataggio delle impostazioni di rotazione non riesce, la finestra mostra l’errore e conserva le modifiche. Le impostazioni precedenti restano attive. Risolvi il problema e conferma di nuovo, oppure annulla per scartare le modifiche.

L’elenco delle preimpostazioni e l’intervallo di rotazione usano le etichette visibili come nomi accessibili. I nomi seguono i cambi di lingua senza modificare le impostazioni.

Le preimpostazioni pianificate mostrano etichette separate per ora e minuto. I campi della preimpostazione, dell’ora, del minuto, dell’inattività e della sorgente del salvaschermo usano le etichette visibili come nomi accessibili. I nomi seguono la lingua senza cambiare i valori selezionati.

Se il salvataggio delle impostazioni del salvaschermo o delle preimpostazioni pianificate non riesce, la finestra mostra l’errore e mantiene le tue scelte. Le impostazioni precedenti restano attive. Risolvi il problema e conferma di nuovo per riprovare, oppure annulla per scartare le modifiche. Anche i nomi delle sorgenti del salvaschermo seguono la lingua senza cambiare la sorgente selezionata.

Un user_setting.json danneggiato non impedisce più l’avvio: FrontEngine usa i valori predefiniti e conserva il vecchio file accanto come user_setting.damaged-<ora>.json. Le impostazioni esportate non contengono la cronologia degli appunti, e note, animali e posizione della finestra importati sopravvivono al riavvio richiesto. Un preset importato non sostituisce mai uno tuo: riceve un numero. I nomi dei preset possono usare qualsiasi lingua.

I pacchetti di preset contengono solo i media che una pagina ha davvero scelto: i file video, immagine, GIF e audio, l'immagine delle particelle, l'immagine, lo script e il suono dell'animale, e una pagina web che apre un file locale. Testi, etichette e tutti gli altri campi restano esattamente come sono stati scritti, anche quando nominano un file. Un pacchetto resta entro 4.096 file e 256 MiB per poter essere importato di nuovo; un'esportazione più grande viene rifiutata e un file già presente nella destinazione resta com'era. Caricare un preset con il campo media vuoto toglie il file di quella pagina. Il salvaschermo parte anche da una pagina immagine che ha solo una cartella di presentazione con immagini. Il rilevamento delle riunioni non annulla mai un «Nascondi dalla cattura» attivato da te, e la sua notifica dice quando alcune o tutte le sovrapposizioni non si sono potute nascondere. Disattivare la registrazione degli appunti o il tempo di utilizzo interrompe subito la raccolta; se la scelta non si può salvare, una notifica avverte che al prossimo avvio potrebbe valere ancora l'impostazione precedente.
