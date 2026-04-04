# 1) Use Case Diagram

Attach your use case diagram as an image under `../data/img/` and link it here:

- `![](../data/img/use-case-diagram.png)`

Also, make sure to include the JSON source file downloaded from the UML Modeler used to draw the diagram in the `../data/` folder.

# 2) Use Case Narratives

Add one narrative for each use case shown in the diagram.

| Use Case                | Accesso da visitatore |
|:------------------------|:----------------------------|
| ID | UC-01 |
| Scope | Piattaforma Web |
| Level | User goal |
| Intention in Context | Accedere alla piattaforma web come visitatore, evitando la creazione di un account |
| Primary Actor | Utente |
| Supporting actors | // |
| Stakeholders' interests | Visitatore: utilizzare la piattaforma senza fornire dati personali richiesti durante la creazione di un account |
| Precondition | L'utente non ha effettuato il login |
| Minimum guarantees | In caso di malfunzionamento della piattaforma o del sistema di autenticazione, il visitatore viene reindirizzato alla landing page della piattaforma e non è in grado di proseguire oltre |
| Success guarantees | Il visitatore viene identificato come utente anonimo ed accede alla piattaforma, potendo visualizzare le informazioni che riguardano questo ruolo |
| Main success scenario | 1. Il visitatore accede alla piattaforma<br>3. Il sistema mostra al visitatore una landing page<br>4. Il visitatore sceglie di non effettuare il login<br>5. Il sistema identifica l'utente come visitatore e lo reindirizza alla homepage della piattaforma
| Extensions | 1a. Il visitatore chiude la pagina ed il tentativo di accesso alla piattaforma fallisce

| Use Case                | Registrazione |
|:------------------------|:----------------------------|
| ID | UC-02 |
| Scope | Piattaforma Web |
| Level | User goal |
| Intention in Context | Creare un account sulla piattaforma |
| Primary Actor | Utente |
| Supporting actors | // |
| Stakeholders' interests | Comune: permettere ai cittadini di registrarsi alla piattaforma per garantire migliore tracciabilità delle segnalazioni<br>Utente: creare un account per poter registrare segnalazioni e ricevere notifiche su segnalazioni seguite |
| Precondition | L'utente che accede alla piattaforma non ha già effettuato il login |
| Minimum guarantees | L'utente non riesce a creare l'account e viene reindirizzato alla landing page della piattaforma |
| Success guarantees | L'utente crea un account ed effettua il login alla piattaforma |
| Main success scenario | 1. L'utente sceglie di registrarsi<br>2. La piattaforma mostra un form di registrazione in cui viene richiesto all'utente di inserire email, username, nome, cognome e password<br>3. Il sistema di autenticazione convalida i dati inseriti e crea un account non verificato<br>4. L'utente riceve un link di verifica alla email utilizzata per effettuare la registrazione (UC-03).
| Extensions | 3a. L'email inserita non è valida. La piattaforma mostra l'errore all'utente ed il caso d'uso riprende dal punto 3<br>3b L'email inserita è già associata ad un account. La piattaforma mostra l'errore all'utente e richiede di effettuare il login<br>3b.1 L'utente sceglie di navigare alla pagina di login (UC-04), il tentativo di registrazione termina<br>3c. La password inserita non è valida<br>3c.1 La piattaforma mostra l'errore all'utente ed il caso d'uso riprende dal punto 3 |

| Use Case | Verifica dell'account |
|:------------------------|:----------------------------|
| ID | UC-03 |
| Scope | Piattaforma web |
| Level | Subfunction |
| Intention in context | Verificare il proprio account attraverso un link di verifica inviato all'email con cui è stata effettuata la registrazione |
| Primary Actor | Utente |
| Supporting actors | Servizio di gestione delle email |
| Stakeholders' interests | Comune: garantire che gli account creati dalla piattaforma siano validi ed associati ad un indirizzo email esistente |
| Precondition | L'utente ha registrato un account (UC-02) |
| Trigger | L'utente effettua la registrazione o il login e l'account non è stato verificato |
| Minimum guarantees | // |
| Success guarantees | L'utente verifica il proprio account |
| Main success scenario | 1. Il sistema di gestione delle email invia il link di verifica dell'account alla email fornita dall'utente in fase di registrazione<br>2. L'utente naviga al link di verifica ricevuto<br>3. Il sistema di autenticazione verifica l'account<br>4. L'utente viene reindirizzato alla pagina di login (UC-04)
| Extensions | 2a. Il link di verifica scade prima che l'utente lo utilizzi<br>2a.1 L'utente utilizza il link di verifica scaduto<br>2a.2 La piattaforma mostra l'errore all'utente e permette all'utente di generare un nuovo link di verifica<br>2a.3 L'utente richiede l'invio del nuovo link di verifica. Il caso d'uso riprende dal punto 1<br>2b L'utente non utilizza il link di verifica<br>2b.1 Il processo di verifica dell'account termina con un fallimento 

| Use Case                | Login |
|:------------------------|:----------------------------|
| ID | UC-04 |
| Scope | Piattaforma Web |
| Level | User goal |
| Intention in Context | Accedere alla piattaforma web tramite le proprie credenziali |
| Primary Actor | Utente |
| Supporting actors | // |
| Stakeholders' interests | Comune: identificare gli utenti che utilizzano la piattaforma tramite le loro credenziali per fornire un comportamento personalizzato<br>Utente: accedere al proprio account per effettuare segnalazioni e per verificare lo stato delle segnalazioni seguite |
| Precondition | L'utente che accede alla piattaforma non ha effettuato il login |
| Minimum guarantees | Non è possibile effettuare il login alla piattaforma. L'utente viene reindirizzato alla landing page. |
| Success guarantees | L'utente esegue il login ed è in grado di accedere alle proprie informazioni |
| Main success scenario | 1. L'utente sceglie di effettuare il login<br>2. La piattaforma mostra all'utente un form in cui inserire email o username e password dell'account<br>3. L'utente inserisce le proprie credenziali ed accede alla piattaforma
| Extensions | 3a. L'email o l'username inseriti non sono associati ad un account<br>3a.1 La piattaforma mostra l'errore all'utente e il caso d'uso riprende dal punto 3<br>3b. La password inserita non è corretta<br>3b.1 La piattaforma mostra l'errore all'utente ed il caso d'uso riprende dal punto 3<br>3c. Le credenziali inserite dall'utente sono corrette, ma l'account non è stato verificato<br>3c.1 La piattaforma invia all'utente un link di verifica dell'account tramite l'email inserita in fase di registrazione (UC-03)

| Use Case                | Modifica delle preferenze |
|:------------------------|:----------------------------|
| ID | UC-05 |
| Scope | Piattaforma Web |
| Level | User goal |
| Intention in context | Modificare le preferenze relative all'invio di notifiche alla propria email ed alla propria foto profilo |
| Primary Actor | Utente |
| Supporting Actors | // |
| Stakeholders' interests | Comune: notificare gli utenti in maniera diretta sulle segnalazioni seguite<br>Utente: personalizzare la propria esperienza sulla piattaforma
| Precondition | L'utente ha registrato un account ed ha effettuato il login con successo |
| Minimum guarantees | // |
| Success guarantees | L'utente modifica le proprie preferenze |
| Main success scenario | 1. L'utente accede alla pagina di modifica delle preferenze<br>2. L'utente modifica le proprie preferenze attivando o disattivando la ricezione di notifiche email o inserendo o rimuovendo la propria immagine di profilo<br>3. La piattaforma convalida ed applica le preferenze selezionate |
| Extensions | 2a. L'utente inserisce un'immagine non valida<br>2a.1 La piattaforma mostra l'errore all'utente ed il caso d'uso riprende dal punto 2. |

| Use Case                | Recupero della password |
|:------------------------|:----------------------------|
| ID | UC-06 |
| Scope | Piattaforma Web |
| Level | User goal |
| Intention in context | Recuperare la password del proprio account utente |
| Primary Actor | Utente |
| Supporting Actors | Servizio di gestione delle email |
| Stakeholders' interests | Comune: evitare di gestire manualmente il recupero delle password per gli account utente<br>Utente: recuperare il proprio account velocemente
| Precondition | L'utente ha registrato un account sulla piattaforma |
| Minimum guarantees | In caso di fallito recupero della password l'account utente rimane inalterato |
| Main success scenario | 1. L'utente accede, in fase di login, al processo di recupero della password<br>2. La piattaforma chiede all'utente di inserire l'email collegata all'account<br>3. Il sistema di gestione delle email invia all'utente un link di ripristino della password<br>4. L'utente accede al link di ripristino<br>5. La piattaforma chiede all'utente di inserire la nuova password<br>6. L'utente inserisce la nuova password<br>7. Il sistema di autenticazione aggiorna la password e reindirizza l'utente alla pagina di login
| Extensions | 2a. L'email inserita non è legata a nessun account registrato<br>2a.1 La piattaforma non invia l'email di recupero, mostra l'errore all'utente e lo use case riprende dal punto 2<br>4a. L'utente accede al link di ripristino, ma questo è scaduto<br>4a.1 La piattaforma mostra l'errore all'utente e lo use case fallisce<br>6a. La password inserita non è valida<br>6a.1 La piattaforma mostra l'errore all'utente e lo use case riprende dal punto 5 |

| Use Case                | Inserimento di una Nuova Segnalazione                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|:------------------------|:--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| ID                      | UC-07                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| Scope                   | Piattaforma Participium                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| Level                   | User Goal                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| Intention in Context    | Permettere a un cittadino di segnalare un problema di carattere urbano al comune, fornendo una serie di informazioni aggiuntive come categoria del problema, foto, dettagli e coordinate geografiche mediante geolocalizzazione, opzionalmente in maniera anonima.                                                                                                                                                                                                                                                                                                                                                                    |
| Primary actor           | Utente Registrato                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| Supporting actors       | OpenStreetMap per la geolocalizzazione, Servizio di Backup                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| Stakeholders' interests | Operatore Comunale: capire quali sono le problematiche urbane su cui andare a intervenire. <br/>Utenti Registrati e Utenti Non Registrati: capire in quali zone delle città si potrebbero riscontrare delle problematiche.                                                                                                                                                                                                                                                                                                                                                                                                            |
| Precondition            | Il cittadino deve aver effettuato il login al sistema                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| Minimum guarantees      | L'inserimento di una segnalazione è un'operazione atomica, quindi in caso di errore il sistema viene riportato all'ultimo stato consistente                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| Success guarantees      | La segnalazione viene creata con stato iniziale di Pending Approval, in attesa che un operatore comunale decida se accettarla o meno dopo una fase di moderazione.                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| Trigger                 | L'utente tocca un punto sulla mappa per inserire una nuova segnalazione                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| Main success scenario   | 1. Il cittadino seleziona un punto sulla mappa fornita da OpenStreetMap <br/>2. Il sistema mostrerà un modulo di inserimento della segnalazione <br/>3. Il cittadino seleziona un titolo e una descrizione testuale <br/>4. Il cittadino seleziona una categoria di segnalazione tra quelle fornite dal sistema <br/>5. Il cittadino allega fino a un massimo di 3 foto <br/>6. Il cittadino sceglie se proseguire con la segnalazione in forma anonima <br/>7. Il cittadino conferma l'invio della segnalazione <br/>8. Il sistema registra la segnalazione come Pending Approval e mostra un messaggio di successo al cittadino             |
| Extensions              | 3a. Il sistema impedisce l'invio in caso di campi obbligatori mancanti <br/>4a. Il sistema impedisce l'invio in caso di campi obbligatori mancanti <br/>5a. Il sistema richiede di poter avere accesso alla galleria e alla fotocamera dell'utente <br/>5a1. se l'utente rifiuta, lo use case fallisce <br/>5a2. se l'utente accetta ma i file non corrispondono al formato corretto, sono più grandi dei 5MB prestabiliti o sono più di 3 il sistema bloccherà l'upload e mostrerà un messaggio di errore e lo use case fallirà <br/>7a. Il sistema salva i dati in locale per ritentare l'invio in caso di problemi di connettività |


| Use Case                | Modifica dello Stato di una Segnalazione                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
|:------------------------|:-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| ID                      | UC-08                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| Scope                   | Piattaforma Participium                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| Level                   | User Goal                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| Intention in Context    | Aggiornare lo stato di avanzamento di una segnalazione                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| Primary actor           | Operatore Comunale                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| Supporting actors       | -                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| Stakeholders' interests | Operatore Comunale: vuole tenere traccia dello stato di avanzamento della risoluzione di una problematica.<br/> Utente Registrato: vuole tenersi aggiornato sullo sviluppo della propria segnalazione o di una segnalazione di suo interesse (Utente Follower)                                                                                                                                                                                                                                                                                                                                                                                       |
| Precondition            | La segnalazione esiste e l'operatore comunale deve essere autenticato e disporre di determinati privilegi per poter modificare lo stato di una segnalazione                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| Minimum guarantees      | L'azione viene riportata nel sistema aziendale di log e audit per garantire la tracciabilità delle operazioni interne e il sistema viene riportato all'ultimo stato consistente                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| Success guarantees      | Lo stato della segnalazione cambia e il database si aggiorna di conseguenza.                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| Trigger                 | L'operatore comunale visualizza una segnalazione e decide di verificarla, mediante il proprio pannello interno                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| Main success scenario   | 1. L'operatore comunale seleziona quale segnalazione gestire da una lista di segnalazioni già aperte <br/>2. Il sistema apre la segnalazione <br/>3. L'operatore sceglie lo stato da assegnare alla segnalazione scegliendo da un elenco predefinito <br/>4. L'operatore può opzionalmente inserire delle note aggiuntive per il cittadino <br/>5. L'operatore comunale conferma la modifica <br/>6. Il sistema aggiorna lo stato nel database <br/> |
| Extensions              | 5a. In caso di presa in carico e modifica concorrente con un altro operatore, il sistema avviserà l'operatore che ha tentato successivamente la modifica e ricaricherà i dati correttamente aggiornati modificati dal primo.                                                                                                                                                                                                                                                                                                                                                                                                                         |


| Use Case                | Rifiuto di una Segnalazione                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
|:------------------------|:------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| ID                      | UC-09                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| Scope                   | Piattaforma Participium                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| Level                   | User Goal                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| Intention in Context    | Respingere una segnalazione non valida, spiegandone le motivazioni                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| Primary actor           | Operatore Comunale                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| Supporting actors       | -                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| Stakeholders' interests | Operatore Comunale: non vuole sprecare risorse prendendo in carico segnalazioni Duplicate, non di competenza del comune oppure non veritiere. <br/>Utente Registrato: vuole sapere il motivo che ha spinto il sistema a rifiutare la propria segnalazione, come ad esempio in caso di duplicati. <br/>Utenti Registrati e Utenti Non Registrati: vuole essere protetto da contenuti scorretti, non adatti e che impatterebbero negativamente nell'uso del Sistema.                                                                                                                  |
| Precondition            | La segnalazione esiste e l'operatore comunale deve essere autenticato e disporre di determinati privilegi per poter modificare lo stato di una segnalazione                                                                                                                                                                                                                                                                                                                                                                                                                         |
| Minimum guarantees      | L'azione viene riportata nel sistema aziendale di log e audit per garantire la tracciabilità delle operazioni interne e il sistema viene riportato all'ultimo stato consistente                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| Success guarantees      | La segnalazione viene portata in uno stato di Rejected, viene salvata la motivazione del rifiuto della segnalazione e viene notificata al cittadino che l'ha inserita                                                                                                                                                                                                                                                                                                                                                                                                               |
| Trigger                 | L'operatore comunale visualizza una nuova segnalazione e decide che questa non rispetta i criteri affinché possa essere considerata valida e presa in carico                                                                                                                                                                                                                                                                                                                                                                                                                        |
| Main success scenario   | 1. L'operatore comunale seleziona la segnalazione da gestire da una lista di segnalazioni Pending <br/>2. Il sistema apre la segnalazione <br/>3. L'operatore sceglie lo stato Rejected da assegnare alla segnalazione scegliendo da un elenco predefinito <br/>4. L'operatore inserisce le motivazioni che lo hanno portato a rifiutare la segnalazione <br/>5. L'operatore comunale conferma la modifica <br/>6. Il sistema aggiorna lo stato nel database in Rejected |
| Extensions              | 4a. In caso di motivazione vuota, il sistema blocca l'azione evidenziando l'obbligatorietà del campo                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |


| Use Case                | Risoluzione di una Segnalazione                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
|:------------------------|:----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| ID                      | UC-10                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| Scope                   | Piattaforma Participium                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| Level                   | User Goal                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| Intention in Context    | Chiudere una segnalazione indicando che il problema è stato risolto e aggiornare di conseguenza la visualizzazione                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| Primary actor           | Operatore Comunale                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| Supporting actors       | -                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| Stakeholders' interests | Operatore Comunale: vuole mantenere la mappa cittadina pulita e aggiornata, dimostrando così di risolvere i problemi e mantenendo aggiornati i cittadini su quelli che sono gli attuali problemi. <br/>Utente Registrato: vuole una conferma visiva e consistente con le notifiche ricevute, che il problema segnalato sia realmente risolto                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| Precondition            | La segnalazione esiste ed è in stato In Progress o Assigned, inoltre l'operatore comunale deve essere autenticato e disporre di determinati privilegi per poter modificare lo stato di una segnalazione                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| Minimum guarantees      | L'azione viene riportata nel sistema aziendale di log e audit per garantire la tracciabilità delle operazioni interne e il sistema viene riportato all'ultimo stato consistente                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| Success guarantees      | La segnalazione viene portata in uno stato definitivo di Resolved e il marker geolocalizzato viene rimosso dalla vista della mappa pubblica e il cittadino registrato e i cittadini interessati ricevono la notifica di risoluzione della segnalazione.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| Trigger                 | L'intervento fisico di manutenzione è avvenuto e l'operatore comunale vuole segnare la segnalazione come Resolved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| Main success scenario   | 1. L'operatore comunale seleziona la segnalazione da gestire da una lista di segnalazioni aperte <br/>2. Il sistema apre la segnalazione <br/>3. L'operatore sceglie lo stato Resolved da assegnare alla segnalazione scegliendo da un elenco predefinito <br/>4. L'operatore può opzionalmente inserire delle note aggiuntive per il cittadino, che gli verranno inviate <br/>5. L'operatore comunale conferma la chiusura della segnalazione <br/>6. Il sistema aggiorna lo stato nel Database in Resolved <br/>7. Il sistema rimuove la segnalazione dalla mappa, lasciandola comunque consultabile nel database o tramite ricerca con filtri |
| Extensions              | 7a. Un utente può consultare uno storico delle segnalazioni risolte, nella visualizzazione tabellare, selezionando i filtri opportuni |


| Use Case                | Visualizzare segnalazioni su mappa                                                                                                                        |
|:------------------------|:----------------------------------------------------------------------------------------------------------------------------------------------------------|
| ID                       | UC-11                                                                                                                |
| Scope                    | Sistema Participium                                                                                                                                       |
| Level                    | User goal                                                                                                                                                 |
| Intention in Context     | Esplorare visivamente le problematiche urbane geolocalizzate sul territorio                                                                               |
| Primary actor            | Utente (visitatore o registrato)                                                                                                                          |
| Supporting actors 	| 	OpenStreetMap								                                                                                                                                    |
| Stakeholders' interests  | I cittadini vogliono una panoramica immediata dei problemi segnalati                                                                                      |
| Precondition             | -                                                                                                                                                         |
| Minimum guarantees     | La consultazione non altera i dati delle segnalazioni; l'integrità del database è preservata anche in caso di mancato caricamento della cartografia       |
| Success guarantees       | L'utente visualizza i pin delle segnalazioni sulla mappa di Torino                                                                                        |
| Main success scenario    | 1. L'utente accede alla sezione "Mappa"<br>2. Il sistema comunica con OpenStreetMap e mostra la mappa con i pin<br>3. L'utente naviga ed esplora la mappa |
| Extensions               | 3a. L'utente può selezionare un pin → accesso ai dettagli (UC 7)                                                                                          |


| Use Case                | Consultare segnalazioni in formato tabellare                                                                                                                          |
|:------------------------|:----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| ID                       | UC-12                                                                                                                                                                 |
| Scope                    | Sistema Participium                                                                                                                                                   |
| Level                    | User goal                                                                                                                                                             |
| Intention in Context     | Consultare l'elenco in modo strutturato e analitico                                                                                                                   |
| Primary actor            | Utente (visitatore o registrato)                                                                                                                                      |
| Supporting actors 	| 	-								                                                                                                                                                            |
| Stakeholders' interests  | Trasparenza pubblica sulle segnalazioni e stato di gestione                                                                                                           |
| Precondition             | -                                                                                                                                                                     |
| Minimum guarantees     | L'operazione di lettura non modifica lo stato o i contenuti delle segnalazioni esistenti                                                                              |
| Success guarantees       | Lista ordinabile e filtrabile visualizzata                                                                                                                            |
| Main success scenario    | 1. L'utente seleziona la vista "Tabella"<br>2. Il sistema mostra l'elenco<br>3. L'utente può applicare filtri/ordinamenti<br>4. La tabella si aggiorna dinamicamente. |


| Use Case                | Esportare segnalazioni in CSV                                                                                 |
|:------------------------|:--------------------------------------------------------------------------------------------------------------|
| ID                       | UC-13                                                                                                         |
| Scope                    | Sistema Participium                                                                                           |
| Level                    | User goal                                                                                                     |
| Intention in Context     | Scaricare dati per analisi offline                                                                            |
| Primary actor            | Utente (visitatore o registrato)                                                                              |
| Supporting actors 	| 	-								                                                                                                    |
| Stakeholders' interests  | Monitoraggio civico e analisi indipendente                                                                    |
| Precondition             | Visualizzazione tabellare attiva                                                                              |
| Minimum guarantees     | In caso di errore di generazione, non viene scaricato alcun file parziale e la sessione utente rimane stabile |
| Success guarantees       | Download file .csv con dati filtrati                                                                          |
| Main success scenario    | 1. Click "Esporta"<br>2. Elaborazione dati<br>3. Download file CSV                                            |


| Use Case                | Visualizzare dettaglio segnalazione                                                                          |
|:------------------------|:-------------------------------------------------------------------------------------------------------------|
| ID                      | UC-14                                                                                                        |
| Scope                   | Sistema Participium                                                                                          |
| Level                   | User goal                                                                                                    |
| Intention in Context    | Approfondire una problematica specifica                                                                      |
| Primary actor           | Utente (visitatore o registrato)                                                                             |
| Supporting actors 	     | 	-								                                                                                                   |
| Stakeholders' interests | Accesso a dettagli completi per intervento                                                                   |
| Precondition            | Selezione di una segnalazione                                                                                |
| Minimum guarantees      | La visualizzazione non permette la modifica non autorizzata dei metadati o degli allegati della segnalazione |
| Success guarantees      | Visualizzazione completa (titolo, descrizione, categoria, foto, stato)                                       |
| Main success scenario   | 1. L'utente clicca su "dettagli segnalazione" <br>2. Il sistema mostra foto e testo                          |


| Use Case                 | Seguire una segnalazione                                                                                                                 |
|:-------------------------|:---------------------------------------------------------------------------------------------------------------------------------------------------|
|  ID                      | UC-15                                                                                                                                              |
| Scope                    | Sistema Participium                                                                                                                                |
| Level                    | User goal                                                                                                                                          |
| Intention in Context     | Ricevere aggiornamenti automatici                                                                                                                  |
| Primary actor            | Utente registrato                                                                                                                                  |
| Stakeholders' interests  | Aumentare fiducia tramite comunicazioni tempestive                                                                                                 |
| Precondition             | Login effettuato e pagina dettaglio aperta                                                                                                         |
| Minimum guarantees       | Il sistema impedisce la creazione di relazioni di "follow" duplicate per lo stesso binomio utente-segnalazione                                     |
| Success guarantees       | Inserimento nella lista follower                                                                                                                   |
| Main success scenario    | 1. L'utente clicca su "Segui segnalazione"<br>2. Il sistema chiede conferma <br>3. L'utente accetta e riceverà future notifiche sulla segnalazione |


| Use Case                | Notificare aggiornamento stato della segnalazione |
|:------------------------|:----------------------------|
| ID                      |             UC-16            |
| Scope                   |       Piattaforma Web                |
| Level                   |           Subfunction         |
| Intention in Context    |  Informare l'utente segnalante e l'utente follower del cambio di stato della segnalazione     |
| Primary actor           |       Operatore comunale                      |
| Supporting actors       |        Servizio di notifiche (External System)                     |
| Stakeholders' interests |          Cittadino: essere aggiornato sullo stato della segnalazione di interesse, Uffici Comunali: mantenere aggiornati i cittadini sul cambiamento di stato delle segnalazioni con comunicazioni tempestive                   |
| Precondition            |  Deve esistere la segnalazione per cui viene inviata la notifica ed è stato registrato un cambiamento di stato                          |
| Minimum guarantees      |  Qualora la notifica non venisse inviata all'utente, il cambiamento di stato della segnalazione verrebbe comunque memorizzato nel sistema                           |
| Success guarantees      | L'utente segnalante o l'utente follower ricevono la notifica relativa al cambiamento di stato della segnalazione di interesse                            |
| Trigger                 |   L'operatore comunale modifica lo stato della segnalazione                          |
| Main success scenario   | 1. Il sistema registra un cambiamento di stato della segnalazione <br> 2. Il sistema associa la segnalazione di interesse all'utente segnalante o all'utente follower <br> 3. Il sistema prepara l'invio delle notifiche <br> 4. Il servizio di notifiche riceve la richiesta di invio <br> 5. Il sistema invia agli utenti interessati la notifica tramite il servizio di notifiche <br> 6. Il sistema registra l'esito dell'invio <br>  Il caso d'uso termina con successo.|
| Extensions              |    5a. Il servizio di notifiche non riesce a consegnare le notifiche<br> 5a.1 Il sistema registra un errore<br> 5a.2 Il caso d'uso termina con fallimento.          |

| Use Case                | Notificare via email |
|:------------------------|:----------------------------|
| ID                      |             UC-17            |
| Scope                   |       Piattaforma Web                |
| Level                   |           Subfunction         |
| Intention in Context    |  Informare l'utente segnalante e l'utente follower del cambio di stato della segnalazione via email, se abilitata nel profilo utente     |
| Primary actor           |       Operatore Comunale                      |
| Supporting actors       |        Servizio Email (External System)                     |
| Stakeholders' interests |          Cittadino: essere aggiornato sullo stato della segnalazione di interesse, Uffici Comunali: mantenere aggiornati i cittadini sul cambiamento di stato delle segnalazioni con comunicazioni tempestive                  |
| Precondition            |  Deve esistere la segnalazione per cui viene inviata la notifica ed è stato registrato un cambiamento di stato. L'utente ha abilitato la ricezione di notifiche via email |
| Minimum guarantees      |  Qualora la notifica non venisse inviata all'utente, il cambiamento di stato della segnalazione verrebbe comunque memorizzato nel sistema                           |
| Success guarantees      | L'utente riceve correttamente l'email di notifica  |
| Trigger                 |     L'operatore comunale modifica lo stato della segnalazione       |
| Main success scenario   | 1. Il sistema registra un cambiamento di stato della segnalazione <br> 2. Il sistema associa la segnalazione di interesse all'utente segnalante o all'utente follower <br>  3. Il sistema prepara la richiesta di invio della notifica <br> 4. Il Servizio Email riceve la richiesta di invio della notifica <br> 5. Il Servizio Email invia l'email al destinatario <br> 6. Il sistema registra l'esito dell'invio <br> Il caso d'uso termina con successo.|
| Extensions              |    5a. Il Servizio Email non è disponibile e non invia l'email al destinatario <br> 5a.1 Il sistema registra un errore <br> Il caso d'uso termina con fallimento. |

| Use Case                | Inviare un messaggio ad un operatore comunale |
|:------------------------|:----------------------------|
| ID                      |             UC-18            |
| Scope                   |       Piattaforma Web               |
| Level                   |           User Goal         |
| Intention in Context    |  Permettere ai cittadini di comunicare con gli Uffici Comunali |
| Primary actor           |       Cittadino                     |
| Supporting actors       |        -                     |
| Stakeholders' interests |          Cittadino: inviare messaggi agli Uffici Comunali, Uffici Comunali: rispondere in maniera tempestiva alle richieste dei cittadini e fornire aggiornamenti              |
| Precondition            |  L’utente è autenticato ed esiste una segnalazione accessibile al cittadino |
| Minimum guarantees      |  Qualora il messaggio non venga consegnato, viene comunque memorizzato nel sistema                           |
| Success guarantees      | Il messaggio viene correttamente inviato al destinatario |
| Trigger                 |   Il cittadino decide di inviare un messaggio in merito ad una segnalazione  |
| Main success scenario   | 1. Il cittadino seleziona la segnalazione su cui vuole ricevere chiarimenti o aggiornamenti <br> 2. Il cittadino accede alla sezione di messaggistica <br> 3. Il cittadino scrive e invia un messaggio <br> 4. Il sistema memorizza il messaggio inviato <br> 5. Il sistema rende il messaggio disponibile per gli Uffici Comunali <br>  Il caso d'uso termina con successo.|
| Extensions              |    5a. Il messaggio non arriva al destinatario <br> Il caso d'uso termina con fallimento. |

| Use Case                | Fornire aggiornamenti |
|:------------------------|:----------------------------|
| ID                      |             UC-19            |
| Scope                   |       Piattaforma Web                |
| Level                   |           User Goal         |
| Intention in Context    |  Permettere agli operatori comunali di fornire aggiornamenti ai cittadini in merito all'evoluzione delle segnalazioni |
| Primary actor           |       Operatore comunale                     |
| Supporting actors       |        -                     |
| Stakeholders' interests |          Cittadino: ricevere aggiornamenti, Operatori comunali: fornire aggiornamenti              |
| Precondition            |  Il sistema deve tenere traccia dello stato della segnalazione.  |
| Minimum guarantees      |  Qualora il messaggio non venisse consegnato, verrebbe comunque memorizzato nel sistema                           |
| Success guarantees      | Il messaggio viene correttamente inviato al destinatario |
| Trigger                 |   Gli operatore comunali rilevano un aggiornamento sullo stato della segnalazione e l'operatore comunale decide di inserire un aggiornamento  |
| Main success scenario   | 1. Gli operatori comunali selezionano una segnalazione <br> 2. Gli operatori comunali inseriscono un aggiornamento <br> 3. Gli operatori comunali inviano l'aggiornamento <br> 4. Il sistema memorizza l'aggiornamento <br> 5. Il sistema rende l'aggiornamento disponibile ai cittadini associati alla segnalazione <br>  Il caso d'uso termina con successo.|
| Extensions              |    5a. L'aggiornamento non arriva al destinatario <br> Il caso d'uso termina con fallimento. |

| Use Case                | Richiedere chiarimenti |
|:------------------------|:----------------------------|
| ID                      |             UC-20            |
| Scope                   |       Piattaforma Web                |
| Level                   |           User Goal         |
| Intention in Context    |  Permettere agli operatori comunali di richiedere chiarimenti ai cittadini in merito ad una segnalazione |
| Primary actor           |       Operatore comunale                     |
| Supporting actors       |        -                     |
| Stakeholders' interests |          Cittadino: fornire chiarimenti, Operatori comunali: richiedere informazioni aggiuntive |
| Precondition            |  Esiste una segnalazione su cui gli operatori comunali possono lavorare  |
| Minimum guarantees      |  Qualora la richiesta di chiarimento non venisse consegnata, verrebbe comunque memorizzata nel sistema                           |
| Success guarantees      | La richiesta di chiarimento viene correttamente inviata al destinatario |
| Trigger                 |   Gli operatori comunali necessitano di ulteriori informazioni in merito ad una segnalazione |
| Main success scenario   | 1. Gli operatori comunali selezionano una segnalazione <br> 2. Gli operatori comunali accedono alla sezione di messaggistica <br> 3. Gli operatori comunali inviano la richiesta di chiarimento <br> 4. Il sistema memorizza la richiesta <br> 5. Il sistema rende la richiesta disponibile ai cittadini associati alla segnalazione <br>  Il caso d'uso termina con successo.|
| Extensions              |    5a. La richiesta non arriva al destinatario <br> Il caso d'uso termina con fallimento. |

| Use Case                | Visualizzare statistiche pubbliche                                                                                                                                                                                     |
|:------------------------|:------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| ID                      | UC-21                                                                                                                                              |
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

| Use Case                | Visualizzare statistiche private                                                                                                                                                              |
|:------------------------|:-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| ID                      | UC-22                                                                                                                         |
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

| UC ID | REQ ID                                                                |
|:------|:----------------------------------------------------------------------|
| UC-07 | FR-07.1, FR-07.2, FR-07.3, FR-07.4, FR-08, FR-09.1, FR-10.1, FR-11.1, |
| UC-08 | FR-08, FR-10.1, FR-10.2, FR-10.3                                      |
| UC-09 | FR-08, FR-10.1, FR-10.2, FR-10.3                                      |
| UC-10 | FR-08, FR-10.1, FR-10.2, FR-10.3                                      |
| UC-11 | FR-03, FR-11, FR-12, FR-13                                            |
| UC-12 | FR-03, FR-11, FR-15, FR-16, FR-17, FR-18, FR-19, FR-20                     |
| UC-13 | FR-21                                                                   |
| UC-14 | FR-03, FR-10.1, FR-11, FR-13, FR-14                                   |
|UC-15| FR-22, FR-22.1, FR-23 |
| UC-16 | FR-08, FR-10, FR-10.2, FR-22, FR-22.1, FR-23                          |
| UC-17 | FR-06                                                                 |
| UC-18 | FR-24, FR-24.3                                                        |
| UC-19 | FR-24.2                                                               |
| UC-20 | FR-24.1                                                               |
| UC-21 | FR-25                                                                 |
| UC-22 | FR-26                                                                 |

| FR-03   | UC 3, UC 4, UC 6 |
| FR-10.1 | UC 6             |
| FR-11   | UC 3, UC 4, UC 6 |
| FR-12   | UC 3             |
| FR-13   | UC 3, UC 6       |
| FR-14   | UC 6             |
| FR-15   | UC 4             |
| FR-16   | UC 4             |
| FR-17   | UC 4             |
| FR-18   | UC 4             |
| FR-19   | UC 4             |
| FR-20   | UC 4             |
| FR-21   | UC 5             |
| FR-22   | UC 7             |
| FR-22.1 | UC 7             |
| FR-23   | UC 7             |
