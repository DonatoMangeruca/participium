# 1) Use Case Diagram

Attach your use case diagram as an image under `../data/img/` and link it here:

- `![](../data/img/use-case-diagram.png)`

Also, make sure to include the JSON source file downloaded from the UML Modeler used to draw the diagram in the `../data/` folder.

# 2) Use Case Narratives

Add one narrative for each use case shown in the diagram.
  
| Use Case                |                             |
|:------------------------|:----------------------------|
| ID                      |                             |
| Scope                   |                             |
| Level                   |                             |
| Intention in Context    |                             |
| Primary actor           |                             |
| Supporting actors       |                             |
| Stakeholders' interests |                             |
| Precondition            |                             |
| Minimum guarantees      |                             |
| Success guarantees      |                             |
| Trigger                 |                             |
| Main success scenario   |                             |
| Extensions              |                             |

| Use Case                | Accesso anonimo |
|:------------------------|:----------------------------|
| ID | UC-01 |
| Scope | Piattaforma Web |
| Level | User goal |
| Intention in Context | Accedere alla piattaforma web come visitatore, evitando la creazione di un account |
| Primary Actor | Utente (Non registrato) |
| Supporting actors | // |
| Stakeholders' interests | Comune: permettere ai visitatori di visualizzare la piattaforma prima della creazione di un account<br>>Visitatore: utilizzare la piattaforma senza fornire dati personali richiesti durante la creazione di un account |
| Precondition | // |
| Minimum guarantees | In caso di malfunzionamento della piattaforma o del sistema di autenticazione, il visitatore viene reindirizzato alla landing page della piattaforma e non è in grado di proseguire oltre |
| Success guarantees | Il visitatore viene identificato come utente anonimo ed accede alla piattaforma, potendo visualizzare le informazioni che riguardano questo ruolo |
| Main success scenario | 1. Il visitatore accede alla piattaforma e viene reindirizzato alla landing page<br>2. Il visitatore sceglie di non effettuare il login<br>3. Il visitatore viene identificato come tale dal sistema e viene reindirizzato alla piattaforma
| Extensions | 1a. Il visitatore chiude la pagina ed il tentativo di accesso alla piattaforma fallisce

| Use Case                | Registrazione |
|:------------------------|:----------------------------|
| ID | UC-02 |
| Scope | Piattaforma Web |
| Level | User goal |
| Intention in Context | Creare un account sulla piattaforma |
| Primary Actor | Utente non autenticato |
| Supporting actors | Sistema di autenticazione |
| Stakeholders' interests | Comune: permettere ai cittadini di registrarsi alla piattaforma per garantire migliore tracciabilità delle segnalazioni<br>Utente: creare un account per poter registrare segnalazioni e ricevere notifiche su segnalazioni seguite |
| Precondition | L'utente che accede alla piattaforma non ha già effettuato il login |
| Minimum guarantees | L'utente non riesce a creare l'account e viene reindirizzato alla landing page della piattaforma |
| Success guarantees | L'utente crea un account ed effettua il login alla piattaforma |
| Main success scenario | 1. L'utente non registrato accede alla piattaforma e viene reindirizzato alla landing page dell'applicazione<br>2. L'utente sceglie di registrarsi<br>3. La piattaforma mostra un form di registrazione in cui viene richiesto all'utente di inserire email, username, nome, cognome e password<br>4. Il sistema di autenticazione convalida i dati inseriti e crea un account non verificato<br>5. L'utente riceve un link di verifica alla email utilizzata per effettuare la registrazione (UC-03).
| Extensions | 3a. L'email inserita non è valida. La piattaforma mostra l'errore all'utente ed il caso d'uso riprende dal punto 3<br>3b L'email inserita è già associata ad un account. La piattaforma mostra l'errore all'utente e richiede di effettuare il login<br>3b.1 L'utente sceglie di navigare alla pagina di login (UC-04), il tentativo di registrazione termina<br>3c. La password inserita non è valida<br>3c.1 La piattaforma mostra l'errore all'utente ed il caso d'uso riprende dal punto 3 |

| Use Case | Verifica dell'account |
|:------------------------|:----------------------------|
| ID | UC-03 |
| Scope | Piattaforma web |
| Intention in context | Verificare il proprio account attraverso un link di verifica inviato all'email con cui è stata effettuata la registrazione |
| Primary Actor | Utente registrato non verificato |
| Supporting actors | Sistema di autenticazione, Servizio di gestione delle email |
| Stakeholders' interests | Comune: garantire che gli account creati dalla piattaforma siano validi ed associati ad un indirizzo email esistente |
| Precondition | L'utente ha registrato un account (UC-02) |
| Minimum guarantees | // |
| Success guarantees | L'utente verifica il proprio account |
| Main success scenario | 1. Il sistema di gestione delle email invia il link di verifica dell'account alla email fornita dall'utente in fase di registrazione<br>2. L'utente naviga al link di verifica ricevuto<br>3. Il sistema di autenticazione verifica l'account<br>4. L'utente viene reindirizzato alla pagina di login (UC-04)
| Extensions | 2a. Il link di verifica scade prima che l'utente lo utilizzi<br>2a.1 L'utente utilizza il link di verifica scaduto<br>2a.2 La piattaforma mostra l'errore all'utente e permette all'utente di generare un nuovo link di verifica<br>2a.3 L'utente richiede l'invio del nuovo link di verifica. Il caso d'uso riprende dal punto 1<br>2b.1 L'utente non utilizza il link di verifica<br>2b.2 Il processo di verifica dell'account termina con un fallimento 

| Use Case                | Login |
|:------------------------|:----------------------------|
| ID | UC-04 |
| Scope | Piattaforma Web |
| Level | User goal |
| Intention in Context | Accedere alla piattaforma web tramite le proprie credenziali |
| Primary Actor | Utente (Non autenticato) |
| Supporting actors | // |
| Stakeholders' interests | Comune: identificare gli utenti che utilizzano la piattaforma tramite le loro credenziali per fornire un comportamento personalizzato<br>Utente: accedere al proprio account per effettuare segnalazioni e per verificare lo stato delle segnalazioni seguite |
| Precondition | L'utente che accede alla piattaforma non ha effettuato il login |
| Minimum guarantees | Non è possibile effettuare il login alla piattaforma. L'utente viene reindirizzato alla landing page. |
| Success guarantees | L'utente esegue il login ed è in grado di accedere alle proprie informazioni |
| Main success scenario | 1. L'utente accede alla piattaforma e viene reindirizzato alla landing page<br>2. L'utente sceglie di effettuare il login<br>3. La piattaforma mostra all'utente un form in cui inserire email o username e password dell'account<br>4. L'utente inserisce le proprie credenziali ed accede alla piattaforma
| Extensions | 3a. L'email o l'username inseriti non sono associati ad un account<br>3a.1 La piattaforma mostra l'errore all'utente e il caso d'uso riprende dal punto 3<br>3b. La password inserita non è corretta<br><3b.1>La piattaforma mostra l'errore all'utente ed il caso d'uso riprende dal punto 3<br>3c. Le credenziali inserite dall'utente sono corrette, ma l'account non è stato verificato<br>3c.1 La piattaforma invia all'utente un link di verifica dell'account tramite l'email inserita in fase di registrazione (UC-03)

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

# 3) Traceability Table

| UC ID | REQ ID |
| :---- | :----- |
| UC-XX | FR-XX  |
