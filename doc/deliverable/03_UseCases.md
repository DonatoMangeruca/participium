# 1) Use Case Diagram

Attach your use case diagram as an image under `../data/img/` and link it here:

![](../../data/img/uc.png)

Also, make sure to include the JSON source file downloaded from the UML Modeler used to draw the diagram in the `../data/` folder.

# 2) Use Case Narratives

Add one narrative for each use case shown in the diagram.
  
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
| UC-5.1 | FR-25  |
| UC-5.2 | FR-26  |
