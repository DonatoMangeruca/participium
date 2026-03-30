# 1) Use Case Diagram

Attach your use case diagram as an image under `../data/img/` and link it here:

- `![](../data/img/use-case-diagram.png)`

Also, make sure to include the JSON source file downloaded from the UML Modeler used to draw the diagram in the `../data/` folder.

# 2) Use Case Narratives

Add one narrative for each use case shown in the diagram.
 
| Use Case                | Inserimento di una Nuova Segnalazione |
|:------------------------|:----------------------------|
| ID                      | UC01-DM                     |
| Scope                   | Piattaforma Participium     |
| Level                   | User Level                  |
| Intention in Context    | Permettere a un cittadino di segnalare un problema di carattere urbano al comune, fornendo informazioni aggiuntive come Categoria del Problema, Foto, Dettagli e Coordinate Geografiche mediante Geolocalizzazione, eventualmente in maniera anonima. |
| Primary actor           | Utente (Cittadino) Registrato |
| Supporting actors       | OpenStreetMap per la Geolocalizzazione |
| Stakeholders' interests | Comune: capire quelle che sono le problematiche urbane su cui andare a intervenire. Utenti: capire in quali zone delle città si potrebbero riscontrare delle problematiche. |
| Precondition            | Il Cittadino deve aver effettuato il login al sistema |
| Minimum guarantees      | L'inserimento di una segnalazione è un'operazione atomica. In caso di errore il sistema viene riportato all'ultimo stato consistente |
| Success guarantees      | La segnalazione viene creata con stato iniziale di "Pending Approval", in attesa che l'ufficio comunale decida se accettarla o meno dopo una fase di moderazione. |
| Trigger                 | L'utente tocca un punto sulla mappa per inserire una nuova segnalazione |
| Main success scenario   | 1. Il Cittadino seleziona un punto sulla mappa fornita da OpenStreetMap 2. Il Sistema mostrerà un modulo di inserimento della Segnalazione 3. Il Cittadino seleziona un Titolo e una Descrizione Testuale 4. Il Cittadino seleziona una Categoria di Segnalazione tra quelle fornite dal Sistema 5. Il Cittadino allega fino a un massimo di 3 foto 6. Il Cittadino sceglie se proseguire con la segnalazione in forma anonima 7. Il Cittadino conferma l'invio della Segnalazione 8. Il Sistema registra la Segnalazione come pendente e mostra un messaggio di Successo al Cittadino |
| Extensions              | 3a. Il Sistema impedisce l'invio in caso di Campi Obbligatori Mancanti 4a. Il Sistema impedisce l'invio in caso di Campi Obbligatori Mancanti 5a. Il sistema richiede di poter avere accesso a galleria e fotocamera dell'utente 5a1. se l'utente rifiuta, lo use case fallisce 5a2. se l'utente accetta ma i file non corrispondono al formato corretto, sono più grandi dei 5MB prestabiliti o sono più di 3 il Sistema bloccherà l'Upload e mostrerà un messaggio di errore e lo use case fallisce 7a. Il Sistema salva i dati in Locale per ritentare l'invio in caso di problemi di connettività |


| Use Case                | Modifica dello Stato di una Segnalazione |
|:------------------------|:----------------------------|
| ID                      | UC02-DM                     |
| Scope                   | Piattaforma Participium     |
| Level                   | User Level                  |
| Intention in Context    | Approvare e Aggiornare lo stato di avanzamento di una segnalazione |
| Primary actor           | Operatore Comunale          |
| Supporting actors       | Servizio Email, Servizio Notifiche |
| Stakeholders' interests | Operatore Comunale: vuole tenere traccia dello stato di avanzamento della risoluzione di una problematica. Cittadino Registrato: vuole tenersi aggiornato sullo sviluppo della propria segnalazione |
| Precondition            | La Segnalazione esiste. L'Operatore comunale deve disporre di determinati privilegi per poter modificare lo stato di una segnalazione |
| Minimum guarantees      | L'azione viene riportata nel sistema di log e audit per garantire la tracciabilità delle operazioni interne |
| Success guarantees      | Lo stato della segnalazione cambia e il database si aggiorna di conseguenza. Partono inoltre le notifiche automatiche per avvisare il Segnalatore e gli altri utenti interessati. |
| Trigger                 | L'Operatore comunale visualizza una segnalazione e decide di verificarla, mediante il proprio pannello interno |
| Main success scenario   | 1. L'operatore seleziona la Segnalazione da gestire da una lista di segnalazioni già aperte 2. Il Sistema apre la segnalazione 3. L'operatore sceglie lo stato da assegnare alla Segnalazione scegliendo da un elenco predefinito 4. L'operatore comunale conferma la modifica 5. Il Sistema aggiorna lo stato nel Database 6. Il Sistema genera una notifica in piattaforma e via mail al cittadino che ha fatto la Segnalazione e a chiunque avesse dichiarato interesse nel rimanere informato. |
| Extensions              | 1a. In caso non ci siano segnalazioni aperte lo use case fallisce 4a. In caso di presa in carico e modifica concorrente con un altro operatore, il sistema avviserà l'operatore che ha tentato successivamente la modifica e ricaricherà i dati aggiornati. |


| Use Case                | Rifiuto di una Segnalazione |
|:------------------------|:----------------------------|
| ID                      | UC03-DM                     |
| Scope                   | Piattaforma Participium     |
| Level                   | User Level                  |
| Intention in Context    | Respingere una segnalazione non valida, spiegandone le motivazioni |
| Primary actor           | Operatore Comunale          |
| Supporting actors       | Servizio Email, Servizio Notifiche |
| Stakeholders' interests | Comune: non vuole sprecare risorse prendendo in carico segnalazioni Duplicate, non di competenza del comune oppure non veritiere. Cittadino: vuole sapere il motivo che ha spinto il Sistema a rifiutare la propria segnalazione, come ad esempio in caso di duplicati. Cittadino: vuole essere protetto da contenuti scorretti, non adatti e che impatterebbero negativamente nell'uso del Sistema. |
| Precondition            | L'Operatore Comunale è Autenticato e dispone dei privilegi necessari. Esiste una Richiesta di inserimento di una Segnalazione da parte di un Cittadino Registrato |
| Minimum guarantees      | La segnalazione rifiutata non viene cancellata dal database ma mantenuta per motivi statistici, evitandone però la visualizzazione pubblica. |
| Success guarantees      | La Segnalazione viene portata in uno stato di "Rejected". Viene salvata la motivazione del rifiuto della Segnalazione e viene notificata al Cittadino che l'ha inserita |
| Trigger                 | L'Operatore Comunale visualizza una nuova segnalazione e decide che questa non rispetta i criteri affinché possa essere considerata valida e presa in carico |
| Main success scenario   | 1. L'operatore seleziona la Segnalazione da gestire da una lista di segnalazioni "Pending" 2. Il Sistema apre la segnalazione 3. L'operatore sceglie lo stato "Rejected" da assegnare alla Segnalazione scegliendo da un elenco predefinito 4. L'operatore inserisce le motivazioni che lo hanno portato a rifiutare la segnalazione 5. L'operatore comunale conferma la modifica 6. Il Sistema aggiorna lo stato nel Database in Rejected 7. Il Sistema genera una notifica in piattaforma e via mail al cittadino che ha fatto la Segnalazione |
| Extensions              | 1a. In caso non ci siano segnalazioni aperte lo use case fallisce 4a. In caso di Motivazione Vuota, il sistema blocca l'azione evidenziando l'obbligatorietà del campo |


| Use Case                | Risoluzione di una Segnalazione |
|:------------------------|:----------------------------|
| ID                      | UC04-DM                     |
| Scope                   | Piattaforma Participium     |
| Level                   | User Level                  |
| Intention in Context    | Chiudere una Segnalazione indicando che il problema è stato risolto e aggiornare di conseguenza la visualizzazione |
| Primary actor           | Operatore Comunale          |
| Supporting actors       | Servizio Email, Servizio Notifiche |
| Stakeholders' interests | Comune: vuole mantenere la mappa cittadina pulita e aggiornata, dimostrando così di risolvere i problemi e mantenendo aggiornati i cittadini su quelli che sono gli attuali problemi. Cittadino: vuole una conferma visiva che sia consistente con le notifiche ricevute, che il problema segnalato sia realmente risolto |
| Precondition            | L'Operatore Comunale è Autenticato. Esiste una Richiesta di inserimento di una Segnalazione da parte di un Cittadino Registrato in stato Progress o Assigned |
| Minimum guarantees      | La transizione di stato viene registrata nei log di sistema per audit. I dati originali della segnalazione non vengono cancellati dal database. |
| Success guarantees      | La Segnalazione viene portata in uno stato definitivo di "Resolved". Il marker geolocalizzato viene rimosso dalla vista attiva della mappa pubblica e il cittadino riceve la notifica di chiusura. |
| Trigger                 | L'intervento fisico di manutenzione è avvenuto e l'operatore vuole segnare la segnalazione come risolta (Resolved) |
| Main success scenario   | 1. L'operatore seleziona la Segnalazione da gestire da una lista di segnalazioni aperte 2. Il Sistema apre la segnalazione 3. L'operatore sceglie lo stato "Resolved" da assegnare alla Segnalazione scegliendo da un elenco predefinito 4. L'operatore può opzionalmente inserire delle note aggiuntive per il cittadino, che gli verranno inviate 5. L'operatore comunale conferma la chiusura della Segnalazione 6. Il Sistema aggiorna lo stato nel Database in Resolved 7. Il Sistema rimuove la segnalazione dalla Mappa, lasciandola comunque consultabile nell'archivio o tramite ricerca con filtri 8. Il Sistema genera una notifica in piattaforma e via mail al cittadino che ha fatto la Segnalazione e a chiunque avesse dichiarato interesse nel rimanere informato |
| Extensions              | 1a. In caso non ci siano segnalazioni aperte lo use case fallisce 7a. Un Utente può consultare uno storico delle Segnalazioni Risolte, nella visualizzazione tabellare, selezionando il filtro opportuno |


| Use Case                | Sospensione Account Utente  |
|:------------------------|:----------------------------|
| ID                      | UC05-DM                     |
| Scope                   | Piattaforma Participium     |
| Level                   | User Level                  |
| Intention in Context    | Sospendere o Rimuovere account in caso di reiterate segnalazioni non conformi alle policy |
| Primary actor           | Amministratore              |
| Supporting actors       | Servizio Email, Servizio Notifiche |
| Stakeholders' interests | Comune: Vuole mantenere il proprio sistema pulito da comportamenti scorretti. Cittadino: vuole che il sistema non mostri contenuti non inerenti allo scopo del sistema stesso o non adeguati. |
| Precondition            | L'Amministratore è Autenticato e dispone di privilegi da Admin. Esistono una o più Richieste di inserimento di una Segnalazione da parte di un Cittadino Registrato |
| Minimum guarantees      | Nessun'altro account eccetto quello selezionato viene sospeso |
| Success guarantees      | Lo stato dell'account selezionato è aggiornato o sospeso o in caso di violazioni più gravi rimosso |
| Trigger                 | L'amministratore rileva violazioni ricorrenti delle policy |
| Main success scenario   | 1. L'Amministratore chiede di sospendere un account utente 2. Il Sistema mostra i dati dell'utente e richiede conferma dell'azione 3. L'amministratore conferma la sospensione o rimozione 4. Il Sistema aggiorna lo stato dell'account |
| Extensions              | 3a. L'amministratore annulla l'operazione e il caso d'uso termina con un fallimento 4a. L'account risulta già sospeso e il caso d'uso termina con un fallimento |


# 3) Traceability Table

| UC ID | REQ ID |
| :---- | :----- |
| UC-XX | FR-XX  |
