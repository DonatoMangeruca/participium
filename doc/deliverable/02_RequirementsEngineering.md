# 1) Stakeholders

| ID     | Stakeholder name | Description | Role | Main concerns |
|:-------|:-----------------|:------------|:-----|:--------------|
| STK-01 |    Utente              |   Visitatori e cittadini registrati che accedono al portale pubblico per consultazione e che possono inserire segnalazioni, seguirne l’evoluzione e interagire con il Comune         |  Utenti della piattaforma       |      Transparenza, Accesibilità, Usabilità         |
| STK-02 | Uffici comunali | Sono responsabili della revisione delle nuove segnalazioni e della gestione di quelle accettate | Operatori della piattaforma | Efficienza, Gestione del workload, Reattività nella comunicazione con gli utenti, Categorizzazione delle segnalazioni |
| STK-03 | Amministratori | Gestiscono aspetti di configurazione e accedono ad analisi avanzate | Gestori del sistema | Integrità del sistema, Gestione della configurazione, Analisi e Tracking delle statistiche, Gestione della sicurezza e privacy |
| STK-04 | OpenStreetMap | Piattaforma esterna che offre il servizio di geolocalizzazione | Map data Provider | Disponibilità, Documentazione, Accuratezza dei dati |
| STK-05 | Development Team | Responsabile dello sviluppo e del mantenimento della piattaforma | Sviluppatore SW | Efficienza, Gestione dei guasti, Bug Tracking, Versioning |

---

# 2) Context Diagram

Attach your context diagram as an image under `../data/img/` and link it here:

- `![](../data/img/context-diagram.png)`

---

# 3) Interfaces

| ID    | Interface | Actor       | Physical interface | Logical interface |
|:------|:----------|:------------|:-------------------|:------------------|
| IF-XX |           |             |                    |                   |

---

# 4) Personas

| ID     | Name | Role | Background / Context | Goals | Constraints | Devices / Usage setting | Accessibility / Additional needs |
|:-------|:-----|:-----|:---------------------|:------|:------------|:------------------------|:---------------------------------|
| PER-1 | Tommaso | Visitatore (Non registrato) | Studente universitario di 20 anni. Ha familiarità con l'utilizzo di applicazioni mobile, ma non è disposto a spendere troppo tempo per la gestione delle segnalazioni. | - Effettuare una segnalazione anonima velocemente, allegando un'immagine ed una breve descrizione<br>- Ricevere aggiornamenti brevi e chiari sullo stato della segnalazione | - Mancanza di dati personali e di tracciamento<br>- Bassa affidabilità, foto e descrizioni potrebbero essere poco precise<br>- Impossibilità di comunicare con operatori comunali per ottenere ulteriori dettagli | - Dispositivo mobile, principalmente in movimento con scarsa connettività<br>- Utilizzo occasionale di laptop/PC per la verifica dello stato della segnalazione | - Reattività dell'interfaccia utente<br>- Notifiche chiare e brevi<br>- Tempo breve di sottoscrizione della segnalazione |
PER-2 | Teresa | Utente (Registrato) | Cittadina registrata. E' interessata al monitoraggio dello stato del proprio quartiere di residenza, ma non è abituata ad utilizzare applicazioni mobile o portali online. | - Visualizzare segnalazioni circoscritte al proprio quartiere<br>- Effettuare segnalazioni in maniera semplice<br>- Comunicare con operatori comunali per verificare lo stato delle proprie segnalazioni | - Scarsa conoscenza e capacità di utilizzo della piattaforma | - Dispositivo mobile, solitamente in condizioni di connettività stabili | - Intuitività dell'interfaccia utente<br>- Comunicazione chiara con operatori comunali | 
PER-3 | Pietro | Utente (Registrato) | Lavoratore di 40 anni. E' interessato a contribuire al benessere del proprio quartiere e della propria città, partecipa spesso ad assemblee cittadine ed eventi che coinvolgono la comunità. Aiuta a gestire piattaforme social relative alla vita cittadina. | - Seguire le segnalazioni del proprio quartiere per comunicarle a persone estranee alla piattaforma<br> - Possibilità di interazione diretta con gli operatori comunali con lo scopo di risolvere una particolare segnalazione<br> - Esportare le segnalazioni per condividerle su altre piattaforme | - Utilizzo della piattaforma in condizioni di scarsa connettività o in movimento<br>- Poca tolleranza per la mancata gestione di una segnalazione | Dispositivi mobile o laptop, utilizzati sia in movimento che in condizioni stabili | - Possibilità di esportare un certo numero di segnalazioni in un formato facilmente condivisibile<br>- Interazione frequente e diretta con gli operatori per verificare lo stato di una segnalazione seguita<br>- Possibilità di applicare filtri legati alla propria posizione geografica
PER-4 | Riccardo | Visitatore (Non registrato) | Turista in visita della città. Utilizza frequentemente piattaforme digitali per informarsi sulla propria meta. Intende utilizzare la piattaforma di segnalazione per verificare lo stato dei servizi pubblici di luoghi che vuole visitare e in prossimità del proprio alloggio | - Ricercare segnalazioni intorno a determinati punti di interesse<br>- Filtrare le segnalazioni che riguardano lo stato di servizi pubblici di cui potrebbe usufruire | - Scarsa conoscenza della città e dei servizi offerti<br>- Utilizzo della piattaforma durante gli spostamenti, con conseguente scarsa connettività | - Dispositivo mobile, solitamente utilizzato durante gli spostamenti<br>- Dispositivi laptop/PC, principalmente prima di visitare la città | - Chiara distinzione delle segnalazioni per categoria (Servizi urbani, trasporti pubblici, ecc...)<br> - Possibilità di ricerca di segnalazioni intorno a particolari luoghi/punti di interesse
PER-5 | Alice | Operatore | Impiegata comunale di 55 anni. Lavora attraverso piattaforme legacy. Non è abituata ad utilizzare nuove tecnologie, richiedendo più tempo per adattarsi a nuovi strumenti di lavoro. | - Utilizzare la piattaforma in maniera efficiente<br>- Ottenere automaticamente le informazioni relative ad una segnalazione per comunicare con i cittadini | - Scarsa capacità di interagire con piattaforme digitali complesse<br>- Poca volontà di imparare ad utilizzare piattaforme diverse da quelle utilizzate regolarmente | - PC da ufficio/laptop, in condizioni di connettività stabili. | - Interfaccia semplice e chiara, ogni informazione relativa alla segnalazione deve essere facilmente raggiungibile<br>- Gestione delle segnalazioni automaticamente ordinata secondo i corretti filtri
PER-6 | Francesco | Operatore | Neo-impiegato di 30 anni. Utilizza regolarmente piattaforme digitali per il suo lavoro e vuole svolgerlo nella maniera più efficiente | - Possibilità di applicare filtri complessi alle segnalazioni<br>- Necessità di un'interfaccia chiara e facilmente navigabile | - Scarsa tolleranza verso possibili rallentamenti della piattaforma<br> - Possibili imprecisioni nella gestione delle segnalazioni | - PC da ufficio/laptop, in condizioni di connettività stabili. | - Funzioni di applicazione di filtri complessi<br> - Reattività dell'interfaccia e brevo tempo di interazione con gli utenti richiesto per la chiusura della segnalazione

# 5) User Stories

| ID    | Persona/Role | User story (As a… I want… so that…) |
|:------|:-------------|:------------------------------------|
| US-01 | PER-1 | Da visitatore voglio creare una segnalazione anonima per notificare un malfunzionamento senza fornire dati personali
| US-02 | PER-1 | Da visitatore voglio utilizzare la piattaforma in condizioni di scarsa connettività per effettuare segnalazioni anche in movimento
| US-03 | PER-1 | Da visitatore voglio ricevere notifiche brevi sullo stato della mia segnalazione per verificarne la gestione senza interagire direttamente con un operatore
| US-04 | PER-1 | Da visitatore voglio che la mia segnalazione venga gestita automaticamente dagli operatori per limitare il numero di interazioni con la piattaforma
| US-05 | PER-2 | Da utente voglio effettuare una segnalazione includendo foto e descrizioni per garantire che questa venga presa in carico dagli operatori comunali
| US-06 | PER-2 | Da utente voglio ricevere assistenza dagli operatori comunali per fornire maggiori dettagli sulla segnalazione e per verificarne lo stato
| US-07 | PER-2 | Da utente voglio ricevere notifiche sullo stato delle mie segnalazioni per assicurarmi che stiano venendo gestite correttamente dal comune
| US-08 | PER-2 | Da utente voglio seguire le segnalazioni relative al mio quartiere per rimanere aggiornato sul loro stato
| US-09 | PER-3 | Da utente voglio filtrare le segnalazioni per aree geografiche per seguire con precisione le segnalazioni di determinate zone
| US-10 | PER-3 | Da utente voglio esportare una o più segnalazioni in formati leggibili per condividerle su piattaforme social esterne
| US-11 | PER-3 | Da utente voglio poter contattare gli operatori comunali per fornire maggiori dettagli sulla segnalazione o per verificarne con precisione lo stato
| US-12 | PER-4 | Da visitatore voglio filtrare le segnalazioni in base alla categoria di servizi che riguardano per poter verificare lo stato dei servizi pubblici cittadini
| US-13 | PER-4 | Da visitatore voglio essere aggiornato su segnalazioni ciroscritte a particolari aree geografiche per poter ottenere informazioni su possibili disservizi in zone o luoghi che si intendono frequentare
| US-14 | PER-5 | Da operatore voglio che le segnalazioni mi vengano assegnate automaticamente per poter interagire con gli utenti in maniera intituitiva e rapida
| US-15 | PER-5 | Da operatore voglio poter comunicare con gli utenti per avere un contatto diretto con i cittadini per la risoluzione della segnalazione
| US-16 | PER-6 | Da operatore voglio ottenenere informazioni esaustive su una segnalazione per gestirla nella maniera appropriata
| US-17 | PER-6 | Da operatore voglio aggiornare lo stato di una segnalazione velocemente per poter gestire un maggior numero di segnalazioni
| US-18 | PER-6 | Da operatore voglio filtrare le segnalazioni secondo un certo numero di criteri per ottimizzarne la gestione
---

# 6) Functional Requirements (FR)

| ID    | Requirement statement (The system shall…) | Priority | User story ID | Notes |
|:------|:------------------------------------------|:---------|:--------------|:------|
| FR-XX |                                           |          |               |       |


---

# 7) Non-Functional Requirements (NFR)

| ID     | Category | Requirement statement | Metric / Target | Verification                           | Priority | Notes |
|:-------|:---------|:----------------------|:----------------|:---------------------------------------|:---------|:------|
| NFR-XX |          |                       |                 |                                        |          |       |