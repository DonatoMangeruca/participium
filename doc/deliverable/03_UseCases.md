# 1) Use Case Diagram

Attach your use case diagram as an image under `../data/img/` and link it here:

- ![](../../data/img/use_cases_4.png)

Also, make sure to include the JSON source file downloaded from the UML Modeler used to draw the diagram in the `../data/` folder.

# 2) Use Case Narratives

Add one narrative for each use case shown in the diagram.
  
| Use Case                | Ricevere notifiche di aggiornamento stato della segnalazione |
|:------------------------|:----------------------------|
| ID                      |             UC01            |
| Scope                   |       Piattaforma di gestione delle segnalazioni                |
| Level                   |           User Goal         |
| Intention in Context    |  Informare l'utente segnalante e l'utente follower del cambio di stato della segnalazione     |
| Primary actor           |       Utente segnalante, Utente follower                      |
| Supporting actors       |        Servizio di notifiche (External System)                     |
| Stakeholders' interests |          Cittadino: essere aggiornato sullo stato della segnalazione di interesse, Uffici Comunali: mantenere aggiornati i cittadini sul cambiamento di stato delle segnalazioni con comunicazioni tempestive, Sistema: inviare notifiche                   |
| Precondition            |  Deve esistere almeno una segnalazione nel sistema ed è stato registrato un cambiamento di stato.                          |
| Minimum guarantees      |  Qualora la notifica non venisse inviata all'utente, il cambiamento di stato della segnalazione verrebbe comunque memorizzato nel sistema                           |
| Success guarantees      | L'utente segnalante o l'utente follower ricevono la notifica relativa al cambiamento di stato della segnalazione di interesse                            |
| Trigger                 |   Il sistema registra un cambiamento di stato della segnalazione                          |
| Main success scenario   | 1. Il sistema registra un cambiamento di stato della segnalazione <br> 2. Il sistema associa la segnalazione di interesse all'utente segnalante o all'utente follower <br> 3. Il sistema prepara l'invio delle notifiche <br> 4. Il servizio di notifiche riceve la richiesta di invio <br> 5. Il sistema invia agli utenti interessati la notifica tramite il servizio di notifiche <br> 6. Il sistema registra l'esito dell'invio <br>  Il caso d'uso termina con successo.|
| Extensions              |    5a. Il servizio di notifiche non riesce a consegnare le notifiche<br> 5a.1 Il sistema registra un errore<br> 5a.2 Il caso d'uso termina con fallimento<br> 5b. Se abilitata la ricezione delle notifiche tramite email, viene utilizzato questo canale di comunicazione<br> 5b.1 Il sistema estende il caso d’uso con UC02 - Ricevere notifica via email            |



| Use Case                | Ricevere notifica via email |
|:------------------------|:----------------------------|
| ID                      |             UC02            |
| Scope                   |       Piattaforma di gestione delle segnalazioni                |
| Level                   |           Subfunction         |
| Intention in Context    |  Informare l'utente segnalante e l'utente follower del cambio di stato della segnalazione via email, se abilitata nel profilo utente     |
| Primary actor           |       Utente segnalante, Utente follower                      |
| Supporting actors       |        Servizio Email (External System)                     |
| Stakeholders' interests |          Cittadino: essere aggiornato sullo stato della segnalazione di interesse, Uffici Comunali: mantenere aggiornati i cittadini sul cambiamento di stato delle segnalazioni con comunicazioni tempestive, Sistema: inviare notifiche tramite il Servizio Email                  |
| Precondition            |  Deve esistere almeno una segnalazione nel sistema ed è stato registrato un cambiamento di stato. L'utente ha abilitato la ricezione di notifiche via email |
| Minimum guarantees      |  Qualora la notifica non venisse inviata all'utente, il cambiamento di stato della segnalazione verrebbe comunque memorizzato nel sistema                           |
| Success guarantees      | L'utente riceve correttamente l'email di notifica  |
| Trigger                 |   Nell'UC01 il sistema determina che la notifica deve essere inviata tramite email       |
| Main success scenario   | 1. Il sistema registra un cambiamento di stato della segnalazione <br> 2. Il sistema associa la segnalazione di interesse all'utente segnalante o all'utente follower <br> 3. Il sistema verifica che la ricezione via email sia abilitata nel profilo utente<br> 4. Il sistema prepara la richiesta di invio della notifica <br> 5. Il Servizio Email riceve la richiesta di invio della notifica <br> 6. Il Servizio Email invia l'email al destinatario <br> 7. Il sistema registra l'esito dell'invio <br> Il caso d'uso termina con successo.|
| Extensions              |    3a. L'utente non ha abilitato la ricezione di notifiche via email sul suo profilo <br> 3a.1 Il sistema ritorna a UC01 <br> 6a. Il Servizio Email non è disponibile e non invia l'email al destinatario <br> 6a.1 Il sistema registra un errore <br> Il caso d'uso termina con fallimento |


| Use Case                | Scambiare messaggi con gli operatori comunali |
|:------------------------|:----------------------------|
| ID                      |             UC03            |
| Scope                   |       Piattaforma di gestione delle segnalazioni                |
| Level                   |           User Goal         |
| Intention in Context    |  Permettere ai cittadini di comunicare con gli Uffici Comunali |
| Primary actor           |       Cittadino                     |
| Supporting actors       |        -                     |
| Stakeholders' interests |          Cittadino: inviare messaggi agli Uffici Comunali, Uffici Comunali: rispondere in maniera tempestiva alle richieste dei cittadini e fornire aggiornamenti, Sistema: gestire la comunicazione tra cittadini e Uffici Comunali              |
| Precondition            |  L’utente è autenticato ed esiste una segnalazione accessibile al cittadino |
| Minimum guarantees      |  Qualora il messaggio non venga consegnato, viene comunque memorizzato nel sistema                           |
| Success guarantees      | Il messaggio viene correttamente inviato al destinatario |
| Trigger                 |   Il cittadino decide di inviare un messaggio in merito ad una segnalazione  |
| Main success scenario   | 1. Il cittadino seleziona la segnalazione su cui vuole ricevere chiarimenti o aggiornamenti <br> 2. Il cittadino accede alla sezione di messaggistica <br> 3. Il cittadino scrive e invia un messaggio <br> 4. Il sistema memorizza il messaggio inviato <br> 5. Il sistema rende il messaggio disponibile per gli Uffici Comunali <br>  Il caso d'uso termina con successo.|
| Extensions              |    5a. Il messaggio non arriva al destinatario <br> Il caso d'uso termina con fallimento |



| Use Case                | Fornire aggiornamenti |
|:------------------------|:----------------------------|
| ID                      |             UC04            |
| Scope                   |       Piattaforma di gestione delle segnalazioni                |
| Level                   |           User Goal         |
| Intention in Context    |  Permettere agli operatori comunali di fornire aggiornamenti ai cittadini in merito all'evoluzione delle segnalazioni |
| Primary actor           |       Uffici Comunali                     |
| Supporting actors       |        -                     |
| Stakeholders' interests |          Cittadino: ricevere aggiornamenti, Uffici Comunali: fornire aggiornamenti, Sistema: registrare eventuali aggiornamenti sullo stato della segnalazione              |
| Precondition            |  Il sistema deve tenere traccia dello stato della segnalazione.  |
| Minimum guarantees      |  Qualora il messaggio non venisse consegnato, verrebbe comunque memorizzato nel sistema                           |
| Success guarantees      | Il messaggio viene correttamente inviato al destinatario |
| Trigger                 |   Gli Uffici Comunali rilevano un aggiornamento sullo stato della segnalazione e l'operatore comunale decide di inserire un aggiornamento  |
| Main success scenario   | 1. Gli Uffici Comunali selezionano una segnalazione <br> 2. Gli Uffici Comunali inseriscono un aggiornamento <br> 3. Gli Uffici Comunali inviano l'aggiornamento <br> 4. Il sistema memorizza l'aggiornamento <br> 5. Il sistema rende l'aggiornamento disponibile ai cittadini associati alla segnalazione <br>  Il caso d'uso termina con successo.|
| Extensions              |    5a. L'aggiornamento non arriva al destinatario <br> Il caso d'uso termina con fallimento |




| Use Case                | Richiedere chiarimenti |
|:------------------------|:----------------------------|
| ID                      |             UC05            |
| Scope                   |       Piattaforma di gestione delle segnalazioni                |
| Level                   |           User Goal         |
| Intention in Context    |  Permettere agli operatori comunali di richiedere chiarimenti ai cittadini in merito ad una segnalazione |
| Primary actor           |       Uffici Comunali                     |
| Supporting actors       |        -                     |
| Stakeholders' interests |          Cittadino: fornire chiarimenti, Uffici Comunali: richiedere informazioni aggiuntive, Sistema: gestire lo scambio di messaggi tra cittadino e operatore comunale |
| Precondition            |  Esiste una segnalazione su cui gli Uffici Comunali possono lavorare  |
| Minimum guarantees      |  Qualora la richiesta di chiarimento non venisse consegnata, verrebbe comunque memorizzata nel sistema                           |
| Success guarantees      | La richiesta di chiarimento viene correttamente inviata al destinatario |
| Trigger                 |   Gli Uffici Comunali necessitano di ulteriori informazioni in merito ad una segnalazione |
| Main success scenario   | 1. Gli Uffici Comunali selezionano una segnalazione <br> 2. Gli Uffici Comunali accedono alla sezione di messaggistica <br> 3. Gli Uffici Comunali inviano la richiesta di chiarimento <br> 4. Il sistema memorizza la richiesta <br> 5. Il sistema rende la richiesta disponibile ai cittadini associati alla segnalazione <br>  Il caso d'uso termina con successo.|
| Extensions              |    5a. La richiesta non arriva al destinatario <br> Il caso d'uso termina con fallimento |



# 3) Traceability Table

| UC ID | REQ ID |
| :---- | :----- |
| UC-01 |FR-08, FR-10, FR-10.2, FR-22, FR-22.1, FR-23 |
| UC-02 | FR-06 |
| UC-03 | FR-24, FR-24.3 |
| UC-04 | FR-24.2 |
| UC-05 | FR-24.1 |