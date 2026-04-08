# 1) Glossary / Class Diagram

![Class Diagram](../../data/img/class-diagram.png)

## NOTE AGGIUNTIVE: Class Diagram
- È stata valutata l'idea di inserire esplicitamente i campi statoStatistica e categoriaStatistica per riflettere le diverse analisi richieste dal Comune (es. segnalazioni per tipologia o stato). Tuttavia, si è scelto di mantenere la classe Statistiche snella per non complicare eccessivamente la visualizzazione del diagramma, assumendo che tali parametri siano gestiti a livello logico o di query
    - La distinzione tramite ereditarietà tra Statistiche (pubbliche) e StatistichePrivate (per amministratori) riflette la necessità di analisi avanzate riservate
- Abbiamo ritenuto non necessario inserire classi aggiuntive (come "Mittente" o "Destinatario") tra Utente, Messaggio e OperatoreComunale, l'uso di relazioni dirette invia/riceve evita ridondanze strutturali, garantendo comunque la comunicazione bidirezionale richiesta per chiarimenti e aggiornamenti
- La classe AggiornamentoStato è stata modellata per includere l'attributo motivazione, questo per gestire i casi di segnalazioni "Respinte" (Rejected), dove il sistema deve comunicare al cittadino la ragione specifica del rifiuto

---

# 2) Deployment Diagram

![deployment-diagram](../../data/img/deployment-diagram.png)

## NOTE AGGIUNTIVE: Deployment Diagram
- Nel nostro deployment diagram, abbiamo incluso i principali componenti del sistema e come questi interagiscono tra loro, specificando il protocollo di comunicazione usato, nel nostro caso solo HTTPS e TCP, e le tecnologie impiegate.
- Il nostro deployment diagram utilizza un'architettura client-server, con un server centrale, detto Application Server, che fa da tramite tra i client e il database. Il server riceve le richieste dai client e interagisce con il database per recuperare, inserire o aggiornare i dati, restituendo una risposta ai client.
- Abbiamo deciso di separare il dispositivo Utente da quello dell'Amministratore, dato che questi hanno privilegi, funzionalità e interfacce differenti, infatti l'amministratore ha accesso a funzionalità di configurazione e gestione del sistema, oltre che a un'interfaccia per la visualizzazione di Statistiche Private.<br/>Inoltre abbiamo deciso che l'amministratore per poter utilizzare l'applicazione come cittadino debba disporre di un account differenziato per poter utilizzare l'applicazione come cittadino, in modo da differenziare nettamente le funzionalità e i privilegi dei 2 ruoli, in modo tale da garantire una maggiore sicurezza e una maggior tracciabilità delle azioni svolte dall'amministratore.
- Tra i vari componenti esterni del sistema abbiamo incluso OpenStreetMap per la visualizzione delle mappe, un servizio di email e un servizio di notifiche per l'invio di email e notifiche in app agli utenti, un servizio di Content Delivery Network per garantire numerosi servizi aggiuntivi in termini di sicurezza, scalabilità, prestazioni e affidabilità e un servizio Cloud per garantire la disponibilità dei dati in caso di guasti o attacchi.
- Il servizio Cloud nello specifico è un servizio esterno che abbiamo implementato per garantire la disponibilità dei dati degli utenti grazie a backup giornalieri, effettuati ogni 24 ore, oltre che a salvataggi delle immagini caricate dagli utenti, che vengono salvate in un'area di storage dedicata e avvengono ogni volta che un utente carica una segnalazione con immagini, in modo tale da garantire l'integrità dei dati anche in caso di guasti o attacchi.
- Alcuni servizi esterni che ci siamo sentiti di scartare sono eventuali servizi di Autenticazione Esterni e lo Storage delle Analisi delle Statistiche, implementando il tutto internamente in modo da garantire una maggiore sicurezza e un maggior controllo sui dati dei cittadini.<br>Inoltre, abbiamo scelto di non utilizzare un servizio di Geocoding Esterno, gestendo il tutto internamente, garantendo un maggior controllo sui dati degli utenti e una maggiore sicurezza, evitando di condividere dati sulla geolocalizzazione degli utenti con servizi esterni, difatti prendendo le informazioni sulla posizione direttamente dai metadati delle immagini caricate dagli utenti.
