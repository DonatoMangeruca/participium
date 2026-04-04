# 1) Use Case Diagram

Attach your use case diagram as an image under `../data/img/` and link it here:

- `![](../data/img/use-case-diagram.png)`

Also, make sure to include the JSON source file downloaded from the UML Modeler used to draw the diagram in the `../data/` folder.

# 2) Use Case Narratives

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

| UC ID | REQ ID |
| :---- | :----- |
| UC-21 | FR-25  |
| UC-22 | FR-26  |
