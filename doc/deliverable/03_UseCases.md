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
| Level                   |           User Goal         |
| Intention in Context    |  Informare l'utente segnalante e l'utente follower del cambio di stato della segnalazione via email, se abilitata come opzione nel profilo utente     |
| Primary actor           |       Utente segnalante, Utente follower                      |
| Supporting actors       |        Servizio Email (External System)                     |
| Stakeholders' interests |          Cittadino: essere aggiornato sullo stato della segnalazione di interesse, Uffici Comunali: mantenere aggiornati i cittadini sul cambiamento di stato delle segnalazioni con comunicazioni tempestive, Sistema: inviare notifiche con il supporto del Servizio Email                  |
| Precondition            |  Deve esistere almeno una segnalazione nel sistema ed è stato registrato un cambiamento di stato.                          |
| Minimum guarantees      |  Qualora la notifica non venisse inviata all'utente, il cambiamento di stato della segnalazione verrebbe comunque memorizzato nel sistema                           |
| Success guarantees      | L'utente segnalante o l'utente follower ricevono la notifica relativa al cambiamento di stato della segnalazione di interesse                            |
| Trigger                 |   Il sistema registra un cambiamento di stato della segnalazione                          |
| Main success scenario   | 1. Il sistema registra un cambiamento di stato della segnalazione <br> 2. Il sistema associa la segnalazione di interesse all'utente segnalante o all'utente follower <br> 3. Il sistema prepara l'invio delle notifiche <br> 4. Il servizio di notifiche riceve la richiesta di invio <br> 5. Il sistema invia agli utenti interessati la notifica tramite il servizio di notifiche <br> 6. Il sistema registra l'esito dell'invio <br>  Il caso d'uso termina con successo.|
| Extensions              |    5a. Il servizio di notifiche non riesce a consegnare le notifiche<br> 5a.1 Il sistema registra un errore<br> 5a.2 Il caso d'uso termina con fallimento<br> 5b. Se abilitata la ricezione delle notifiche tramite email, viene utilizzato questo canale di comunicazione<br> 5b.1 Il sistema estende il caso d’uso con UC02 - Ricevere notifica via email            |


# 3) Traceability Table

| UC ID | REQ ID |
| :---- | :----- |
| UC-01 |FR-06, FR-08, FR-10, FR-10.2, FR-22, FR-22.1, FR-23 |
