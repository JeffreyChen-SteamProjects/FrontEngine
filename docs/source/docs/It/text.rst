Testo
-----

.. image:: ../image/text/text.png

Mette del testo sopra tutto il resto: un appunto per te, un orologio, il meteo, un conto alla rovescia.

1. In *Mostra* scegli che cosa far vedere. Con *Testo scritto da me*, scrivilo e premi ``Enter``.
2. Regola dimensione, carattere e colore. Il contorno mantiene il testo leggibile su ogni sfondo.
3. Scegli la posizione, o attiva *Fai scorrere sullo schermo*.
4. Quando hai finito premi *Chiudi*.

Il testo sullo schermo cambia mentre scrivi e regoli.

Che cosa può mostrare
=====================

* *Testo scritto da me* - esattamente ciò che scrivi.
* *Orologio* e *Data* - un formato come ``%H:%M`` o ``%d.%m.%Y``, oppure niente.
* *Conto alla rovescia* - minuti, un orario come ``18:30`` o una data completa.
* *Cronometro* - conta dal momento in cui lo avvii.
* *Stato del sistema* - per esempio ``CPU {cpu}%``. La pagina elenca i campi disponibili.
* *Meteo* - scrivi la città. La pagina elenca i campi disponibili.
* *TXT / JSON / CSV locale* - un file di questo computer, riletto con la frequenza che imposti.

Testo da un file
================

* Un file ``.txt`` viene mostrato intero.
* Per un file ``.json`` indica il campo con il suo percorso, per esempio ``/build/tasks``.
* Per un file ``.csv`` indica la colonna con la sua intestazione.

Il file viene riletto ogni 1-3600 secondi, quindi un altro programma può tenere aggiornato il testo. Può arrivare a 1 MB.
Se manca il file o il campo, la pagina dice che cosa non va e riprende da sola quando è sistemato.
