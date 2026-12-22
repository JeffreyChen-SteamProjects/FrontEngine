Come si usa
-----------

.. image:: ../image/main/FrontEngine.png

.. note::

    Sono supportate le versioni di Python dalla 3.11 in poi, escluse quelle dalla 3.14.0 alla 3.14.4. Per Python 3.14, usare la 3.14.5 o successiva.

    Un arresto anomalo nel codice nativo Qt è stato riprodotto su Windows con Python 3.14.4; le patch precedenti della 3.14 sono escluse per precauzione. Ricreare gli ambienti virtuali esistenti con un interprete compatibile e usarlo anche per eseguire il codice sorgente. Gli EXE che incorporano una versione esclusa devono essere ricompilati con un interprete compatibile. Aggiornare il pacchetto FrontEngine non aggiorna Python.

FrontEngine mette cose sopra il tuo schermo - un video, un'immagine, una pagina
web, del testo, una mascotte - e ce le lascia mentre tu continui a lavorare.
Ognuna di queste si chiama overlay. Puoi tenerne quanti vuoi insieme, da schede
diverse e su schermi diversi.

Il tuo primo overlay
====================

1. Nell'elenco a sinistra scegli la pagina corrispondente: Video, Immagine,
   Web, Testo e così via.
2. Scegli il file o digita l'indirizzo.
3. Premi il pulsante di avvio di quella pagina.

Più breve ancora: trascina il file sulla pagina :doc:`start`.

Comparirà sopra a tutto il resto e resterà lì finché non lo chiudi. Nient'altro
di ciò che fai lo rimuove per sbaglio.

Le impostazioni comuni a tutte le pagine
========================================

Scegli un file ed è già sullo schermo. Trascinarlo sulla pagina fa la stessa cosa, e così sceglierlo da
*Recenti*. Il pulsante di avvio mostra lo stesso file un'altra volta e, se non c'è ancora un file, apre la scelta.

Quasi tutte le pagine hanno queste impostazioni, che significano ovunque la stessa cosa:

* *Opacità* - quanto traspare il desktop. Gli overlay partono piuttosto trasparenti: stanno sopra al tuo lavoro senza
  nasconderlo.
* *Mostra su* - quale schermo. *Questo schermo (dove si trova FrontEngine)* è già scelto, quindi l'avvio non chiede mai nulla.
  Con più schermi ci sono anche *Ogni schermo, una copia su ciascuno* e *Un'unica immagine su tutti gli schermi*.
* *Riempi lo schermo* - se la disattivi, l'overlay resta alla sua dimensione.
* *Dietro le altre finestre* - l'overlay diventa uno sfondo invece di stare davanti.

Opacità, volume, velocità, dimensione e colore cambiano subito ciò che è già sullo schermo: l'ultimo overlay avviato da
quella pagina. La posizione vale dal prossimo avvio.

Accanto al pulsante di avvio, *Chiudi* chiude ciò che questa pagina ha messo sullo schermo e dice quanti sono.

Gli overlay non danno fastidio
==============================

I clic passano attraverso l'overlay fino a ciò che sta sotto, quindi la finestra
sottostante continua a funzionare normalmente. Due cose hanno bisogno del mouse
e fanno eccezione: la mascotte e il livello di disegno della pagina
Presentazione, finché il disegno è attivo.

Gestirne diversi insieme
========================

La pagina **Centro di controllo** raggiunge ogni overlay, da qualunque pagina
sia stato aperto. Può nasconderli tutti per un momento, silenziarli, bloccarli,
rimettere a posto le loro posizioni, o abbassare la qualità quando conta la
batteria. Per spostarne uno sbloccalo prima: si ricorda dove lo hai lasciato.

Liberare lo schermo
===================

«Chiudi tutto» nel Centro di controllo chiude ogni cosa in una volta, e in
Impostazioni, Scorciatoie gli si può assegnare una combinazione globale. Se
qualcosa smette di rispondere, **F12** chiude subito FrontEngine.

La barra dei menu
=================

* **Funzioni** - tutti gli strumenti per scopo, con una ricerca. Si veda :doc:`menus`.
* **Preimpostazioni** - salvare sotto un nome com'è configurata ogni pagina e
  richiamarla in seguito. Si veda :doc:`menus`.
* **Impostazioni** - prima la lingua e il tema (chiaro, scuro o quello del sistema, se si vuole
  secondo un orario giorno/notte), poi scorciatoie, avvio automatico, pausa intelligente, profili
  applicazione, promemoria, modalità vetrina, telecomando, privacy nella
  condivisione schermo, tempo di utilizzo e appunti. Anche qui :doc:`menus`.

  Sette lingue: English, 繁體中文, 简体中文, Deutsch, Русский,
  Français, Italiano. L'interfaccia cambia subito; nessun riavvio, e tutto ciò
  che è aperto resta aperto.

  Al primo avvio in assoluto, se Steam è installato e impostato su una di
  queste sette, FrontEngine parte in quella lingua anziché in inglese. Accade
  una sola volta: dopo che hai scelto una lingua qui, vale la tua. Steam viene
  letto in locale - nessun account, nessuna rete, non viene inviato nulla.
* **Aiuto** - «Come si usa…» apre una guida breve dentro l'applicazione, sullo
  stesso terreno di questa pagina. Da lì si apre anche questa documentazione nel browser, e ci sono
  la segnalazione problemi e il promemoria del tasto F12.

L'estremità destra della barra dei menu dice quanti overlay sono sullo schermo, con pulsanti
per nasconderli, mostrarli o chiuderli tutti.

Le schede
=========

Mettere qualcosa sullo schermo

* :doc:`start` - trascina un file o scegli che cosa vuoi fare.
* :doc:`video`, :doc:`image`, :doc:`web`, :doc:`gif_and_webp`, :doc:`sound`,
  :doc:`text` - un tipo per pagina.
* :doc:`scene` - più di uno insieme, salvati in un file.
* :doc:`particle` - un effetto a particelle sopra la scrivania.
* :doc:`pet` - un compagno che cammina, si arrampica e reagisce.

Per lavorare più comodi

* :doc:`screen_care` - filtro schermo, righello di lettura, pause, visione dei
  colori.
* :doc:`focus` - oscurare lo sfondo o coprire una distrazione.
* :doc:`wallpaper` - uno sfondo animato sotto ogni finestra.

Quando lo schermo lo guardano altri

* :doc:`presentation` - annotazioni, evidenziazione del cursore, tasti, lente,
  lavagna.
* :doc:`tools` - misurare, catturare, leggere testo, registrare, fotocamera
  virtuale, fotocamera, fissare finestre.
* :doc:`widgets` - spettro audio, monitor di sistema, in riproduzione, foglietti.

E :doc:`control_center` per comandare tutto quanto insieme.

Il cambio della lingua aggiorna le opzioni dello schermo di destinazione e l’indicazione dei file recenti. Schermi selezionati, nomi e percorsi dei file e valori selezionati restano invariati, anche dopo aver ricaricato l’elenco dei file recenti.

I messaggi delle interazioni appaiono sopra il pulsante di esecuzione, vicino al focus della tastiera. Nelle finestre strette, i titoli delle sezioni e i pulsanti dei dettagli vanno a capo. I campi di identità e interazione mantengono una larghezza minima leggibile e, se necessario, passano sotto le etichette. Selezione, valori e comandi restano invariati.

La finestra si comprime. Il pulsante in alto nella barra laterale, o Ctrl+B, la riduce a una colonna di icone; una finestra stretta la comprime da sola e la riapre quando si allarga. Ogni sezione si comprime dal titolo e le pagine con più sezioni hanno «Comprimi tutto» / «Espandi tutto»; le scelte vengono ricordate. In una finestra bassa l’intestazione rinuncia al sottotitolo. L’estremità destra della barra dei menu dice quante sovrapposizioni sono sullo schermo e permette di nasconderle, mostrarle o chiuderle tutte; su macOS, che mostra i menu da sé, sta sotto la pagina. Le righe della barra laterale si dividono l’altezza della finestra, quindi tutte le pagine sono visibili senza scorrere, tranne in una finestra molto bassa, e FrontEngine si riapre sulla pagina in cui l’hai lasciato. L’immagine dietro la finestra è lo sfondo del desktop, letto su questo computer e sfocato; *Impostazioni → Tema → Sfondo dal desktop* lo disattiva.
