# 1) Use Case Diagram

Attach your use case diagram as an image under `../data/img/` and link it here:

![](../../data/img/uc.png)

# 2) Use Case Narratives

Add one narrative for each use case shown in the diagram.

| Use Case                | Inserimento di una Nuova Segnalazione |
|:------------------------|:----------------------------|
| ID                      | UC01-DM                     |
| Scope                   | Piattaforma Participium     |
| Level                   | User Goal                  |
| Intention in Context    | Permettere a un cittadino di segnalare un problema di carattere urbano al comune, fornendo una serie di informazioni aggiuntive come categoria del problema, foto, dettagli e coordinate geografiche mediante geolocalizzazione, opzionalmente in maniera anonima. |
| Primary actor           | Utente Registrato |
| Supporting actors       | OpenStreetMap per la geolocalizzazione, Content Delivery Network e Servizio Cloud |
| Stakeholders' interests | Operatore Comunale: capire quali sono le problematiche urbane su cui andare a intervenire. <br/>Utenti Registrati e Utenti Non Registrati: capire in quali zone delle città si potrebbero riscontrare delle problematiche. |
| Precondition            | Il cittadino deve aver effettuato il login al sistema |
| Minimum guarantees      | L'inserimento di una segnalazione è un'operazione atomica, quindi in caso di errore il sistema viene riportato all'ultimo stato consistente |
| Success guarantees      | La segnalazione viene creata con stato iniziale di Pending Approval, in attesa che un operatore comunale decida se accettarla o meno dopo una fase di moderazione. |
| Trigger                 | L'utente tocca un punto sulla mappa per inserire una nuova segnalazione |
| Main success scenario   | 1. Il cittadino seleziona un punto sulla mappa fornita da OpenStreetMap <br/>2. Il sistema mostrerà un modulo di inserimento della segnalazione <br/>3. Il cittadino seleziona un titolo e una descrizione testuale <br/>4. Il cittadino seleziona una categoria di segnalazione tra quelle fornite dal sistema <br/>5. Il cittadino allega fino a un massimo di 3 foto <br/>6. Il cittadino sceglie se proseguire con la segnalazione in forma anonima <br/>7. Il cittadino conferma l'invio della segnalazione <br/>8. Il sistema registra la segnalazione come Assigned e mostra un messaggio di successo al cittadino |
| Extensions              | 3a. Il sistema impedisce l'invio in caso di campi obbligatori mancanti <br/>4a. Il sistema impedisce l'invio in caso di campi obbligatori mancanti <br/>5a. Il sistema richiede di poter avere accesso alla galleria e alla fotocamera dell'utente <br/>5a1. se l'utente rifiuta, lo use case fallisce <br/>5a2. se l'utente accetta ma i file non corrispondono al formato corretto, sono più grandi dei 5MB prestabiliti o sono più di 3 il sistema bloccherà l'upload e mostrerà un messaggio di errore e lo use case fallirà <br/>7a. Il sistema salva i dati in locale per ritentare l'invio in caso di problemi di connettività |


| Use Case                | Modifica dello Stato di una Segnalazione |
|:------------------------|:----------------------------|
| ID                      | UC02-DM                     |
| Scope                   | Piattaforma Participium     |
| Level                   | User Goal                  |
| Intention in Context    | Aggiornare lo stato di avanzamento di una segnalazione |
| Primary actor           | Operatore Comunale          |
| Supporting actors       | Servizio Email, Servizio Notifiche |
| Stakeholders' interests | Operatore Comunale: vuole tenere traccia dello stato di avanzamento della risoluzione di una problematica.<br/> Utente Registrato: vuole tenersi aggiornato sullo sviluppo della propria segnalazione o di una segnalazione di suo interesse (Utente Follower) |
| Precondition            | La segnalazione esiste e l'operatore comunale deve essere autenticato e disporre di determinati privilegi per poter modificare lo stato di una segnalazione |
| Minimum guarantees      | L'azione viene riportata nel sistema aziendale di log e audit per garantire la tracciabilità delle operazioni interne |
| Success guarantees      | Lo stato della segnalazione cambia e il database si aggiorna di conseguenza. Partono inoltre le notifiche automatiche per avvisare il segnalatore e gli altri utenti interessati. |
| Trigger                 | L'operatore comunale visualizza una segnalazione e decide di verificarla, mediante il proprio pannello interno |
| Main success scenario   | 1. L'operatore comunale seleziona quale segnalazione gestire da una lista di segnalazioni già aperte <br/>2. Il sistema apre la segnalazione <br/>3. L'operatore sceglie lo stato da assegnare alla segnalazione scegliendo da un elenco predefinito <br/>4. L'operatore può opzionalmente inserire delle note aggiuntive per il cittadino, che gli verranno inviate <br/>5. L'operatore comunale conferma la modifica <br/>6. Il sistema aggiorna lo stato nel database <br/>7. Il sistema genera una notifica in piattaforma e via mail al cittadino che ha fatto la segnalazione e a chiunque avesse dichiarato interesse nel rimanere informato. |
| Extensions              | 5a. In caso di presa in carico e modifica concorrente con un altro operatore, il sistema avviserà l'operatore che ha tentato successivamente la modifica e ricaricherà i dati correttamente aggiornati modificati dal primo. |


| Use Case                | Rifiuto di una Segnalazione |
|:------------------------|:----------------------------|
| ID                      | UC03-DM                     |
| Scope                   | Piattaforma Participium     |
| Level                   | User Goal                  |
| Intention in Context    | Respingere una segnalazione non valida, spiegandone le motivazioni |
| Primary actor           | Operatore Comunale          |
| Supporting actors       | Servizio Email, Servizio Notifiche |
| Stakeholders' interests | Operatore Comunale: non vuole sprecare risorse prendendo in carico segnalazioni Duplicate, non di competenza del comune oppure non veritiere. <br/>Utente Registrato: vuole sapere il motivo che ha spinto il sistema a rifiutare la propria segnalazione, come ad esempio in caso di duplicati. <br/>Utenti Registrati e Utenti Non Registrati: vuole essere protetto da contenuti scorretti, non adatti e che impatterebbero negativamente nell'uso del Sistema. |
| Precondition            | La segnalazione esiste e l'operatore comunale deve essere autenticato e disporre di determinati privilegi per poter modificare lo stato di una segnalazione |
| Minimum guarantees      | La segnalazione rifiutata non viene cancellata dal database ma mantenuta per motivi statistici, evitandone però la visualizzazione pubblica. |
| Success guarantees      | La segnalazione viene portata in uno stato di Rejected, viene salvata la motivazione del rifiuto della segnalazione e viene notificata al cittadino che l'ha inserita |
| Trigger                 | L'operatore comunale visualizza una nuova segnalazione e decide che questa non rispetta i criteri affinché possa essere considerata valida e presa in carico |
| Main success scenario   | 1. L'operatore comunale seleziona la segnalazione da gestire da una lista di segnalazioni Pending <br/>2. Il sistema apre la segnalazione <br/>3. L'operatore sceglie lo stato Rejected da assegnare alla segnalazione scegliendo da un elenco predefinito <br/>4. L'operatore inserisce le motivazioni che lo hanno portato a rifiutare la segnalazione <br/>5. L'operatore comunale conferma la modifica <br/>6. Il sistema aggiorna lo stato nel database in Rejected <br/>7. Il sistema genera una notifica in piattaforma e via mail al cittadino che ha fatto la segnalazione |
| Extensions              | 4a. In caso di motivazione vuota, il sistema blocca l'azione evidenziando l'obbligatorietà del campo |


| Use Case                | Risoluzione di una Segnalazione |
|:------------------------|:----------------------------|
| ID                      | UC04-DM                     |
| Scope                   | Piattaforma Participium     |
| Level                   | User Goal                  |
| Intention in Context    | Chiudere una segnalazione indicando che il problema è stato risolto e aggiornare di conseguenza la visualizzazione |
| Primary actor           | Operatore Comunale          |
| Supporting actors       | Servizio Email, Servizio Notifiche |
| Stakeholders' interests | Operatore Comunale: vuole mantenere la mappa cittadina pulita e aggiornata, dimostrando così di risolvere i problemi e mantenendo aggiornati i cittadini su quelli che sono gli attuali problemi. <br/>Utente Registrato: vuole una conferma visiva e consistente con le notifiche ricevute, che il problema segnalato sia realmente risolto |
| Precondition            | La segnalazione esiste ed è in stato In Progress o Assigned, inoltre l'operatore comunale deve essere autenticato e disporre di determinati privilegi per poter modificare lo stato di una segnalazione |
| Minimum guarantees      | La transizione di stato viene registrata nei log di sistema per audit e i dati originali della segnalazione vengono mantenuti nel database. |
| Success guarantees      | La segnalazione viene portata in uno stato definitivo di Resolved e il marker geolocalizzato viene rimosso dalla vista della mappa pubblica e il cittadino registrato e i cittadini interessati ricevono la notifica di risoluzione della segnalazione. |
| Trigger                 | L'intervento fisico di manutenzione è avvenuto e l'operatore comunale vuole segnare la segnalazione come Resolved |
| Main success scenario   | 1. L'operatore comunale seleziona la segnalazione da gestire da una lista di segnalazioni aperte <br/>2. Il sistema apre la segnalazione <br/>3. L'operatore sceglie lo stato Resolved da assegnare alla segnalazione scegliendo da un elenco predefinito <br/>4. L'operatore può opzionalmente inserire delle note aggiuntive per il cittadino, che gli verranno inviate <br/>5. L'operatore comunale conferma la chiusura della segnalazione <br/>6. Il sistema aggiorna lo stato nel Database in Resolved <br/>7. Il sistema rimuove la segnalazione dalla mappa, lasciandola comunque consultabile nel database o tramite ricerca con filtri <br/>8. Il sistema genera una notifica in piattaforma e via mail al cittadino che ha fatto la segnalazione e a chiunque avesse dichiarato interesse nel rimanere informato |
| Extensions              | 7a. Un utente può consultare uno storico delle segnalazioni risolte, nella visualizzazione tabellare, selezionando i filtri opportuni|


## Note Aggiuntive:
### Use Case 01DM: Inserimento di una Nuova Segnalazione
- Abbiamo innanzitutto scelto di poter inserire anonimanente una segnalazione per incentivare i cittadini a utilizzare attivamente la piattaforma, anche nei casi in cui non vogliano condividere i propri dati personali, anche per tutelarsi da possibili ritorsioni in caso di segnalazioni riguardanti atti vandalici o criminali come graffiti e discariche abusive.<br/>
- Abbiamo inoltre imposto dei limiti nelle dimensioni delle immagini, seppur non specificato, per evitare eccessivi costi di storage, avendo scelto di adottare un servizio di cloud storage esterno per salvare le foto caricate dagli utenti. <br/>
- Infine, abbiamo scelto di salvare temporanemente i dati della segnalazione in locale, in modo da non dover obbligare gli utenti a dover reinserire i dati in caso di interruzioni di connettività durante l'inserimento di segnalazioni, come spesso può capitare in gallerie e in metropolitana. <br/>
### Use Case 02DM: Modifica dello Stato di una Segnalazione
- Abbiamo scelto di bloccare le modifiche concorrenti dello stato di una segnalazione, garantendo così l'integrità dei dati in database, in caso più operatori comunali abbiano preso in carico una stessa segnalazione.
### Use Case 03DM: Rifiuto di una Segnalazione
- Abbiamo scelto di inserire una motivazione obbligatoria per il rifiuto di una segnalazione per motivi di trasparenza nei confronti dei cittadini, che hanno il diritto di conoscere le motivazioni che hanno portato al rifiuto della loro segnalazione e anche per evitare che segnalazioni possano essere rifiutate per errore dall'operatore comunale.
- Abbiamo inoltre scelto di conservare i dati delle segnalazioni rifiutate per motivi statistici e di audit, non rendendole però accesibili pubblicamente, rendendole difatto consultabili solo dagli amministratori per la consultazione delle Statistiche Private.
### Use Case 04DM: Risoluzione di una Segnalazione
- Abbiamo scelto di rimuovere i marker dalla mappa pubblica una volta che una segnalazione viene risolta, in modo da non appesantire la visualizzazione della mappa, permettendo difatti di avere una migliore user experience, oltre che a ridurre i tempi di latenza per il caricamento della mappa stessa.
- Abbiamo inoltre scelto di mantenere i dati delle segnalazioni risolte consultabili tramite ricerca con filtri, in modo tale da dare una prova tangibile ai cittadini dell'efficacia del sistema, incentivandoli quindi ad utilizzare maggiormente la piattaforma, oltre a dar loro un indicazione più chiara di quali siano le problematiche più frequenti della città, in modo da poterle evitare o prestare maggiore attenzione quando si trovano in determinate zone. 

  
| Use Case                | 5.1                                                                                                                                                                                       |
|:------------------------|:------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| ID                      | UC 5.1: visualizzare statistiche pubbliche                                                                                                                                                |
| Scope                   | Sistema Participium                                                                                                                                                                       |
| Level                   | User goal                                                                                                                                                                                 |
| Intention in Context    | Visualizzare le statistiche pubbliche                                                                                                                                                     |
| Primary actor           | Utente (registrato e non registrato)                                                                                                                                                      |
| Supporting actors       | -                                                                                                                                                                                         |
| Stakeholders' interests | Gli utenti vogliono trasparenza sulle segnalazioni e sul loro andamento nel tempo<br/> Gli uffici comunali vogliono comunicare l’attività e l’efficacia della gestione delle segnalazioni |
| Precondition            | -                                                                                                                                                                                         |
| Minimum guarantees      | -                                                                                                                                                                                         |
| Success guarantees      | L'utente visualizza tutte le statistiche pubbliche                                                                                                                                        |
| Trigger                 | -                                                                                                                                                                                         |
| Main success scenario   | 1. L'utente clicca su "visualizza statistiche" <br/> 2. Il sistema mostra le statistiche pubbliche <br/> 3. L’utente può selezionare l’aggregazione temporale                             |
| Extensions              | 2a. Errore nel caricamento delle statistiche<br/>2a.1 Il sistema mostra un messaggio di errore                                                                                            |

| Use Case                | 5.2                                                                                                                                                              |
|:------------------------|:-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| ID                      | UC 5.2: visualizzare statistiche private                                                                                                                         |
| Scope                   | Sistema Participium                                                                                                                                              |
| Level                   | User goal                                                                                                                                                        |
| Intention in Context    | Visualizzare le statistiche private                                                                                                                              |
| Primary actor           | Amministratore                                                                                                                                                   |
| Supporting actors       | -                                                                                                                                                                |
| Stakeholders' interests | Gli amministratori vogliono monitorare lo stato e l’andamento delle segnalazioni<br/>Gli uffici comunali vogliono supportare decisioni operative basate sui dati |
| Precondition            | L'utente è un amministratore ed ha effettuato l'accesso al pannello di amministrazione                                                                           |
| Minimum guarantees      | -                                                                                                                                                                |
| Success guarantees      | L'amministratore visualizza tutte le statistiche private                                                                                                         |
| Trigger                 | -                                                                                                                                                                |
| Main success scenario   | 1. l'utente clicca su "visualizza statistiche" <br/> 2. il sistema mostra le statistiche private                                                                 |
| Extensions              | 2a. Errore nel caricamento delle statistiche<br/>2a.1 Il sistema mostra un messaggio di errore                                                                   |

# 3) Traceability Table

| UC ID  | REQ ID |
|:-------|:-------|
| UC01-DM | FR-07.1, FR-07.2, FR-07.3, FR-07.4, FR-08, FR-09.1, FR-10.1, FR-11.1,  |
| UC02-DM | FR-08, FR-10.1, FR-10.2, FR-10.3 |
| UC03-DM | FR-08, FR-10.1, FR-10.2, FR-10.3 |
| UC04-DM | FR-08, FR-10.1, FR-10.2, FR-10.3 |
| UC-5.1 | FR-25  |
| UC-5.2 | FR-26  |
