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

![](../../data/img/context-diagram.png)

#### Note
Abbiamo deciso di affidarci ai seguenti servizi esterni per garantire scalabilità, affidabilità e sicurezza del sistema:
- un servizio di backup per garantire la sicurezza e il recupero dei dati e dei file, nel caso in cui i server del comune dovessero fallire.
- una CDN per migliorare le prestazioni nella distribuzione dei contenuti statici (es. immagini) e contribuire alla protezione del sistema da attacchi DDoS e picchi di traffico.
- un servizio email esterno per l’invio affidabile di notifiche e comunicazioni agli utenti.
- un servizio di notifiche per la gestione di notifiche push o real-time, qualora il sistema venga esteso con client mobile o funzionalità avanzate.
- un servizio di mappe (OpenStreetMap) per la gestione e visualizzazione della geolocalizzazione delle segnalazioni
---

# 3) Interfaces

| ID    | Interface | Actor       | Physical interface | Logical interface |
|:------|:----------|:------------|:-------------------|:------------------|
| IF-XX |           |             |                    |                   |

---

# 4) Personas

| ID     | Name | Role | Background / Context | Goals | Constraints | Devices / Usage setting | Accessibility / Additional needs |
|:-------|:-----|:-----|:---------------------|:------|:------------|:------------------------|:---------------------------------|
| PER-1 | Tommaso | Utente (Registrato) | Studente universitario di 20 anni. Ha familiarità con l'utilizzo di applicazioni mobile, ma non è disposto a spendere troppo tempo per la gestione delle segnalazioni. | - Effettuare una segnalazione anonima velocemente, allegando un'immagine ed una breve descrizione<br>- Ricevere aggiornamenti brevi e chiari sullo stato della segnalazione | - Mancanza di dati personali e di tracciamento<br>- Bassa affidabilità, foto e descrizioni potrebbero essere poco precise<br>- Impossibilità di comunicare con operatori comunali per ottenere ulteriori dettagli | - Dispositivo mobile, principalmente in movimento con scarsa connettività<br>- Utilizzo occasionale di laptop/PC per la verifica dello stato della segnalazione | - Reattività dell'interfaccia utente<br>- Notifiche chiare e brevi<br>- Tempo breve di sottoscrizione della segnalazione |
PER-2 | Teresa | Utente (Registrato) | Cittadina registrata. E' interessata al monitoraggio dello stato del proprio quartiere di residenza, ma non è abituata ad utilizzare applicazioni mobile o portali online. | - Visualizzare segnalazioni circoscritte al proprio quartiere<br>- Effettuare segnalazioni in maniera semplice<br>- Comunicare con operatori comunali per verificare lo stato delle proprie segnalazioni | - Scarsa conoscenza e capacità di utilizzo della piattaforma | - Dispositivo mobile, solitamente in condizioni di connettività stabili | - Intuitività dell'interfaccia utente<br>- Comunicazione chiara con operatori comunali | 
PER-3 | Pietro | Utente (Registrato) | Lavoratore di 40 anni. E' interessato a contribuire al benessere del proprio quartiere e della propria città, partecipa spesso ad assemblee cittadine ed eventi che coinvolgono la comunità. Aiuta a gestire piattaforme social relative alla vita cittadina. | - Seguire le segnalazioni del proprio quartiere per comunicarle a persone estranee alla piattaforma<br> - Possibilità di interazione diretta con gli operatori comunali con lo scopo di risolvere una particolare segnalazione<br> - Esportare le segnalazioni per condividerle su altre piattaforme | - Utilizzo della piattaforma in condizioni di scarsa connettività o in movimento<br>- Poca tolleranza per la mancata gestione di una segnalazione | Dispositivi mobile o laptop, utilizzati sia in movimento che in condizioni stabili | - Possibilità di esportare un certo numero di segnalazioni in un formato facilmente condivisibile<br>- Interazione frequente e diretta con gli operatori per verificare lo stato di una segnalazione seguita<br>- Possibilità di applicare filtri legati alla propria posizione geografica
PER-4 | Riccardo | Visitatore (Non registrato) | Turista in visita della città. Utilizza frequentemente piattaforme digitali per informarsi sulla propria meta. Intende utilizzare la piattaforma di segnalazione per verificare lo stato dei servizi pubblici di luoghi che vuole visitare e in prossimità del proprio alloggio | - Ricercare segnalazioni intorno a determinati punti di interesse<br>- Filtrare le segnalazioni che riguardano lo stato di servizi pubblici di cui potrebbe usufruire | - Scarsa conoscenza della città e dei servizi offerti<br>- Utilizzo della piattaforma durante gli spostamenti, con conseguente scarsa connettività | - Dispositivo mobile, solitamente utilizzato durante gli spostamenti<br>- Dispositivi laptop/PC, principalmente prima di visitare la città | - Chiara distinzione delle segnalazioni per categoria (Servizi urbani, trasporti pubblici, ecc...)<br> - Possibilità di ricerca di segnalazioni intorno a particolari luoghi/punti di interesse
PER-5 | Alice | Operatore | Impiegata comunale di 55 anni. Lavora attraverso piattaforme legacy. Non è abituata ad utilizzare nuove tecnologie, richiedendo più tempo per adattarsi a nuovi strumenti di lavoro. | - Utilizzare la piattaforma in maniera efficiente<br>- Ottenere automaticamente le informazioni relative ad una segnalazione per comunicare con i cittadini | - Scarsa capacità di interagire con piattaforme digitali complesse<br>- Poca volontà di imparare ad utilizzare piattaforme diverse da quelle utilizzate regolarmente | - PC da ufficio/laptop, in condizioni di connettività stabili. | - Interfaccia semplice e chiara, ogni informazione relativa alla segnalazione deve essere facilmente raggiungibile<br>- Gestione delle segnalazioni automaticamente ordinata secondo i corretti filtri
PER-6 | Francesco | Operatore | Neo-impiegato di 30 anni. Utilizza regolarmente piattaforme digitali per il suo lavoro e vuole svolgerlo nella maniera più efficiente | - Possibilità di applicare filtri complessi alle segnalazioni<br>- Necessità di un'interfaccia chiara e facilmente navigabile | - Scarsa tolleranza verso possibili rallentamenti della piattaforma<br> - Possibili imprecisioni nella gestione delle segnalazioni | - PC da ufficio/laptop, in condizioni di connettività stabili. | - Funzioni di applicazione di filtri complessi<br> - Reattività dell'interfaccia e brevo tempo di interazione con gli utenti richiesto per la chiusura della segnalazione
PER-7 | Stefano | Amministratore | Ingegnere informatico assegnato all'amministrazione della piattaforma. E' un esperto nella gestione di infrastrutture hardware e software. | - Consultare statistiche private e pubbliche delle segnalazioni<br>- Gestire la configurazione del sistema | - Impossibilità di accedere ai dati personali degli utenti (GDPR) | PC o laptop personale | - Dashboard completa con opzioni di configurazione del sistema

# 5) User Stories

| ID    | Persona/Role | User story (As a… I want… so that…) |
|:------|:-------------|:------------------------------------|
| US-01 | PER-1 | Da utente voglio creare una segnalazione anonima per notificare un malfunzionamento senza fornire dati personali
| US-02 | PER-1 | Da utente voglio ricevere notifiche brevi sullo stato della mia segnalazione per verificarne la gestione senza interagire direttamente con un operatore
| US-03 | PER-2 | Da utente voglio effettuare una segnalazione includendo foto e descrizioni per garantire che questa venga presa in carico dagli operatori comunali
| US-04 | PER-2 | Da utente voglio scambiare messaggi agli operatori comunali per ottenere maggiori dettagli sulle segnalazioni
| US-05 | PER-2 | Da utente voglio ricevere notifiche sullo stato delle mie segnalazioni per assicurarmi che stiano venendo gestite correttamente dal comune
| US-06 | PER-2 | Da utente voglio seguire le segnalazioni relative al mio quartiere per rimanere aggiornato sul loro stato
| US-07 | PER-3 | Da utente voglio esportare una o più segnalazioni in formati leggibili per condividerle su piattaforme social esterne
| US-08 | PER-3 | Da utente voglio creare un account sulla piattaforma per poterla utilizzare su più dispositivi mantenendo le mie preferenze
| US-09 | PER-4 | Da visitatore voglio filtrare le segnalazioni in base alla categoria di servizi che riguardano per poter verificare lo stato dei servizi pubblici cittadini
| US-10 | PER-5 | Da operatore voglio che le segnalazioni mi vengano assegnate automaticamente per poter interagire con gli utenti in maniera intituitiva e rapida
| US-11 | PER-5 | Da operatore voglio poter comunicare con gli utenti per avere un contatto diretto con i cittadini per la risoluzione della segnalazione
| US-12 | PER-6 | Da operatore voglio ottenenere informazioni esaustive su una segnalazione per gestirla nella maniera appropriata
| US-13 | PER-6 | Da operatore voglio aggiornare lo stato di una segnalazione velocemente per poter gestire un maggior numero di segnalazioni
| US-14 | PER-6 | Da operatore voglio filtrare le segnalazioni secondo un certo numero di criteri per ottimizzarne la gestione
| US-15 | PER-7 | Da amministratore voglio configurare il sistema per garantirne il corretto funzionamento
| US-16 | PER-7 | Da amministratore voglio visualizzare le statistiche delle segnalazioni per analizzare i dati relativi ad esse
| US-17 | PER-3 | Da utente voglio visualizzare le statistiche pubbliche della piattaforma per verificare l'efficacia della piattaforma e degli operatori
---

# 6) Functional Requirements (FR)

| ID      | Requirement statement (The system shall…)                                                                                                                                                                                                 | Priority | User story ID | Notes                                                                     |
| :------ | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------- | :------------ | :------------------------------------------------------------------------ |
| FR-01   | Il sistema deve consentire ai cittadini di registrarsi creando un account, fornendo le informazioni identificative di base (username, nome, cognome) | Alta | US-08 | Registrazione necessaria per inserire le segnalazioni |                                     
| FR-01.1 | Il sistema deve memorizzare in modo persistente le informazioni dell’utente registrato | Alta | US-08 | Persistenza dei dati |
| FR-01.2 | Il sistema deve richiedere la verifica dell'account tramite un link di conferma via email | Alta | US-08 | L'account è inattivo fintanto che non viene confermato via email |
| FR-01.3 | Il sistema deve consentire agli utenti di recuperare o reimpostare la password | Alta | US-08 | Meccanismo di recupero password |
| FR-02 | Il sistema deve consentire agli utenti registrati di autenticarsi tramite credenziali (email e password) | Alta | US-08 | Login |
| FR-03 | Il sistema deve consentire ai visitatori non autenticati di accedere al portale pubblico per consultare le segnalazioni | Alta | US-09 | Accesso senza login |
| FR-04 | Il sistema deve consentire agli utenti di aggiornare le informazioni nel profilo | Media | US-08 | Modifica dati |
| FR-05 | Il sistema deve consentire agli utenti di caricare una foto profilo opzionale | Bassa | US-08 | Upload immagine profilo|
| FR-06 | Il sistema deve consentire agli utenti di poter abilitare/disabilitare la ricezione delle notifiche via email | Media | US-08, US-02 | Attivazione/disattivazione notifiche via email |
| FR-07 | Il sistema deve consentire agli utenti registrati di creare una nuova segnalazione relativa a un problema urbano | Alta | US-01, US-03 | Creazione segnalazione |
| FR-07.1 | Il sistema deve consentire all’utente di selezionare la posizione (longitudine e latitudine) della segnalazione su una mappa interattiva basata su OpenStreetMap | Alta | US-01, US-03 | Geolocalizzazione |
| FR-07.2 | Il sistema deve richiedere l’inserimento di un titolo per la segnalazione | Alta | US-01, US-03 | Campo obbligatorio segnalazione |
| FR-07.3 | Il sistema deve consentire l’inserimento di una descrizione testuale della segnalazione | Bassa | US-03 | Campo descrittivo segnalazione|
| FR-07.4 | Il sistema deve consentire l’inserimento di una o più immagini, fino a un massimo di 3 | Media | US-03 | Limite massimo di immagini per segnalazione |
| FR-07.5 | Il sistema deve richiedere la selezione di una categoria tra quelle predefinite | Media | US-01, US-03 | Classificazione obbligatoria delle segnalazioni|
| FR-07.6 | Il sistema deve validare i dati inseriti prima della creazione della segnalazione | Alta | US-01, US-03 | Validazione input |
| FR-08 | Il sistema deve associare ogni segnalazione all’utente che l’ha creata | Alta | US-01, US-03 | Relazione utente-segnalazione |
| FR-09 | Il sistema deve consentire all’utente di contrassegnare una segnalazione come anonima | Media | US-01 | Segnalazione anonima |
| FR-09.1 | Il sistema deve garantire che, per le segnalazioni anonime, l’identità del segnalante non sia visibile agli altri utenti | Media | US-01 | Identità segnalante visibile solo al sistema |
| FR-10 | Il sistema deve tracciare lo stato corrente di ogni segnalazione durante il suo ciclo di vita | Alta | US-06 | Stato segnalazione |
| FR-10.1 | Il sistema deve supportare i seguenti stati della segnalazione: Pending Approval, Assigned, In Progress, Suspended, Rejected, Resolved | Alta | US-06 | Stati predefiniti |
| FR-10.2 | Il sistema deve consentire agli operatori comunali di aggiornare lo stato delle segnalazioni | Alta | US-13 | Aggiornamento stato segnalazione|
| FR-10.3 | Il sistema deve richiedere l’inserimento di una motivazione quando una segnalazione viene respinta | Media | US-11 | Obbligatorio se Rejected |
| FR-10.4 | Il sistema deve consentire l’assegnazione automatica di una segnalazione a un operatore comunale | Media | US-10 | Relazione segnalazione-operatore comunale |
| FR-11 | Il sistema deve classificare ogni segnalazione in una categoria | Alta | US-01, US-03 | Obbligatorio |
| FR-11.1 | Il sistema deve fornire una lista predefinita di categorie selezionabili: Waterworks-DrinkingWater, Architectural Barriers, Sewerage, Public Lighting, Waste, Road Signs and Traffic Lights, Roads and Urban Furniture, Public Green Areas and Playgrounds, Other | Media | US-01, US-03 | Lista chiusa predefinita |
| FR-12 | Il sistema deve visualizzare le segnalazioni su una mappa come elementi geolocalizzati | Media | US-03 | Posizione su mappa |
| FR-13 | Il sistema deve fornire una pagina di dettaglio che mostri tutte le informazioni della segnalazione | Media | US-12 | Informazioni esaustive sulla segnalazione |
| FR-14 | Il sistema deve fornire una visualizzazione tabellare delle segnalazioni | Bassa | US-07 | Alternativa alla mappa |
| FR-15 | Il sistema deve consentire il filtraggio delle segnalazioni per categoria | Media | US-09, US-14 | Filtro |
| FR-16 | Il sistema deve consentire il filtraggio per intervallo temporale | Media | US-09, US-14 | Filtro temporale |
| FR-17 | Il sistema deve consentire il filtraggio per stato | Media | US-09, US-14 | Filtro stato |
| FR-18 | Il sistema deve consentire l’ordinamento delle segnalazioni per campi rilevanti (es. data, stato) | Media | US-14 | Ordinamento |
| FR-19 | Il sistema deve consentire la ricerca delle segnalazioni tramite parole chiave | Media | US-09 | Ricerca testuale |
| FR-20 | Il sistema deve consentire l’esportazione dei risultati della visualizzazione tabellare in formato CSV | Bassa | US-07 | Export CSV |
| FR-21 | Il sistema deve consentire agli utenti registrati di seguire una segnalazione per ricevere aggiornamenti | Media | US-06 | Follow |
| FR-21.1 | Il sistema deve consentire agli utenti di seguire anche segnalazioni create da altri utenti | Media | US-06 | Non limitato |
| FR-22 | Il sistema deve generare notifiche in piattaforma quando lo stato di una segnalazione cambia | Media | US-02, US-05 | Trigger su cambio stato |
| FR-22.1 | Il sistema deve inviare notifiche via email se l’utente ha abilitato tale opzione | Media | US-02, US-05 | Notifiche via email |
| FR-23 | Il sistema deve supportare la messaggistica diretta tra cittadini e operatori comunali | Media | US-04, US-11 | Comunicazione utente-operatore comunale |
| FR-23.1 | Il sistema deve consentire agli operatori di richiedere chiarimenti agli utenti | Media | US-11 | Primo tipo di messaggio operatore comunale |
| FR-23.2 | Il sistema deve consentire agli operatori di fornire aggiornamenti sullo stato della segnalazione | Media | US-11 | Secondo tipo messaggio operatore comunale |
| FR-23.3 | Il sistema deve consentire agli utenti di avviare conversazioni con gli operatori | Media | US-04 | Avvio chat tra utente-operatore comunale |
| FR-24 | Il sistema deve fornire statistiche pubbliche accessibili anche agli utenti non autenticati | Bassa | US-17 | Trasparenza |
| FR-24.1 | Il sistema deve mostrare il numero di segnalazioni per categoria | Bassa | US-17 | Aggregazione per categoria |
| FR-24.2 | Il sistema deve mostrare trend temporali aggregati per giorno | Bassa | US-17 | Aggregazione temporale |
| FR-24.3 | Il sistema deve mostrare trend temporali aggregati per settimana | Bassa | US-17 | Aggregazione temporale |
| FR-24.4 | Il sistema deve mostrare trend temporali aggregati per mese | Bassa | US-17 | Aggregazione temporale |
| FR-25 | Il sistema deve consentire agli amministratori di accedere a statistiche avanzate | Media | US-16 | Accesso statistiche private |
| FR-25.1 | Il sistema deve mostrare statistiche per stato | Media | US-16 | Analisi per stato |
| FR-25.2 | Il sistema deve mostrare statistiche per tipologia | Media | US-16 | Analisi categorie |
| FR-25.3 | Il sistema deve mostrare statistiche combinate per tipologia e stato | Media | US-16 | Analisi combinata categoria-stato|
| FR-25.4 | Il sistema deve mostrare statistiche per segnalante | Media | US-16 | Analisi utenti |
| FR-25.5 | Il sistema deve mostrare statistiche per segnalante e tipologia | Media | US-16 | Analisi avanzata |
| FR-25.6 | Il sistema deve mostrare statistiche per segnalante, tipologia e stato | Media | US-16 | Analisi avanzata |
| FR-25.7 | Il sistema deve mostrare statistiche relative al top 1% dei segnalanti | Media | US-16 | Analisi avanzata |
| FR-25.8 | Il sistema deve mostrare statistiche relative al top 5% dei segnalanti | Media | US-16 | Analisi avanzata |
| FR-26 | Il sistema deve consentire agli amministratori di configurare i parametri del sistema (limiti operativi, preferenze di notifica, categorie e stati predefiniti...)| Alta | US-15 | Configurazione generale del sistema |


---

# 7) Non-Functional Requirements (NFR)

| ID     | Category | Requirement statement | Metric / Target | Verification                           | Priority | Notes |
|:-------|:---------|:----------------------|:----------------|:---------------------------------------|:---------|:------|
| NFR-XX |          |                       |                 |                                        |          |       |