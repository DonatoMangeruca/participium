# 1) Glossary / Class Diagram

Attach your class diagram as an image under `../data/img/` and link it here:

- `![](../data/img/class-diagram.png)`

Also, make sure to include the JSON source file downloaded from the UML Modeler used to draw the diagram in the `../data/` folder (for example `class-diagram.json`).

---

# 2) Deployment Diagram

Attach your deployment diagram as an image under `../data/img/` and link it here:

![deployment-diagram](../../data/img/deployment-diagram.png)

Also, make sure to include the JSON source file downloaded from the UML Modeler used to draw the diagram in the `../data/` folder (for example `deployment-diagram.json`).

## NOTE AGGIUNTIVE: Deployment Diagram
- Nel nostro deployment diagram, abbiamo incluso i principali componenti del sistema e come questi interagiscono tra loro, specificando il protocollo di comunicazione usato, nel nostro caso solo HTTPS e TCP, e le tecnologie impiegate.
- Il nostro deployment diagram utilizza un'architettura client-server, con un server centrale, detto Application Server, che fa da tramite tra i client e il database. Il server riceve le richieste dai client e interagisce con il database per recuperare, inserire o aggiornare i dati, restituendo una risposta ai client.
- Abbiamo deciso di separare il dispositivo Utente da quello dell'Amministratore, dato che questi hanno privilegi, funzionalità e interfacce differenti, infatti l'amministratore ha accesso a funzionalità di configurazione e gestione del sistema, oltre che a un'interfaccia per la visualizzazione di Statistiche Private.<br/>Inoltre abbiamo deciso che l'amministratore per poter utilizzare l'applicazione come cittadino debba disporre di un account differenziato per poter utilizzare l'applicazione come cittadino, in modo da differenziare nettamente le funzionalità e i privilegi dei 2 ruoli, in modo tale da garantire una maggiore sicurezza e una maggior tracciabilità delle azioni svolte dall'amministratore.
- Tra i vari componenti esterni del sistema abbiamo incluso OpenStreetMap per la visualizzione delle mappe, un servizio di email e un servizio di notifiche per l'invio di email e notifiche in app agli utenti, un servizio di Content Delivery Network per garantire numerosi servizi aggiuntivi in termini di sicurezza, scalabilità, prestazioni e affidabilità e un servizio di Backup per garantire la disponibilità dei dati in caso di guasti o attacchi.
- Il servizio di Backup nello specifico è un servizio esterno che abbiamo implementato per garantire la disponibilità dei dati degli utenti grazie a backup giornalieri, effettuati ogni 24 ore, oltre che a salvataggi delle immagini caricate dagli utenti, che vengono salvate in un'area di storage dedicata e avvengono ogni volta che un utente carica una segnalazione con immagini, in modo tale da garantire l'integrità dei dati anche in caso di guasti o attacchi.
- Alcuni servizi esterni che ci siamo sentiti di scartare sono eventuali servizi di Autenticazione Esterni e lo Storage delle Analisi delle Statistiche, implementando il tutto internamente in modo da garantire una maggiore sicurezza e un maggior controllo sui dati dei cittadini.<br>Inoltre, abbiamo scelto di non utilizzare un servizio di Geocoding Esterno, gestendo il tutto internamente, garantendo un maggior controllo sui dati degli utenti e una maggiore sicurezza, evitando di condividere dati sulla geolocalizzazione degli utenti con servizi esterni, difatti prendendo le informazioni sulla posizione direttamente dai metadati delle immagini caricate dagli utenti.
