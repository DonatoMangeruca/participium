<<<<<<< HEAD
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

| ID | Category | Requirement statement | Metric / Target | Verification | Priority | Notes |
|:---|:---|:---|:---|:---|:---|:---|
| NFR-01 | Scalabilità | Il sistema deve supportare almeno 500.000 utenti registrati | >= 500.000 utenti | Volume Testing | Alta | Abbiamo scelto questo valore avendo Torino circa 900_000 abitanti, di cui circa il 60% in età adatta a usare l'app |
| NFR-02 | Scalabilità | Il sistema deve garantire l'accesso simultaneo a 50.000 utenti simultanei | >= 50.000 utenti simultanei | Load Testing | Alta | Abbiamo scelto un valore rappresentante il 10% dei residenti in età adatta |
| NFR-03 | Disponibilità | La piattaforma deve garantire una disponibilità mensile di almeno il 99.5% | Uptime >= 99.5% | Monitoraggio continuo in produzione | Alta | Il sistema deve garantire una disponibilità pressoché totale, essendo un servizio critico per i cittadini |
| NFR-04 | Sicurezza | Tutte le comunicazioni tra utenti e sistema devono essere crittografate mediante protocollo HTTPS (Cifratura in Transit) utilizzando lo standard TLS1.2 o successivi | HTTPS, TLS >= 1.2 | Security Audit | Alta | Viaggiando, all'interno delle segnalazioni, dati sensibili quali i metadati delle foto che possono contenere informazioni quali la posizione, è necessario garantire la sicurezza delle comunicazioni da attaccanti malintenzionati (Man-in-the-Middle) |
| NFR-05 | Sicurezza | Tutte le password degli utenti devono essere opportunamente crittografate per garantire la sicurezza delle credenziali degli utenti, seguendo il principio di Cifratura at Rest | Utilizzo di Hash + Salt | Code Inspection e Security Audit | Alta | Essendo presenti dati sensibili, è fondamentale implementare misure di sicurezza adeguate, anche nel rispetto del GDPR |
| NFR-06 | Sicurezza | Tutti i dipendenti comunali devono autenticarsi con Autenticazione Forte (MFA) per garantire i principi di Autenticazione, Autorizzazione, Non Ripudio e un accesso basato per ruoli (Amministratore o Operatore Comunale) | MFA per 100% dipendenti, Role-Based Access Control | Security Testing | Alta | Occorre che tutti i dipendenti comunali usino l'autenticazione forte per garantire la sicurezza del sistema e per evitare che utenti malintenzionati possano avere accesso non autorizzato |
| NFR-07 | Usabilità | La piattaforma deve essere responsive, garantendo una corretta fruizione del servizio da qualsiasi dispositivo desktop o mobile | Design responsive su desktop/mobile | UI/UX Testing e Cross-Device Testing | Alta | L'applicazione deve essere intuitiva e facile da usare su tutti i dispositivi, sia per gli amministratori che la utilizzeranno principalmente da desktop e con pannelli personalizzati che dagli utenti che la useranno principalmente da dispositivi mobili |
| NFR-08 | Usabilità | L'applicazione deve essere abbastanza intuitiva da permettere l'inserimento di una segnalazione in meno di 3 minuti | Tempo di inserimento < 3 min | Usability Testing | Media | La scarsa usabilità può portare l'utente a rinunciare nell'inserire una segnalazione, perdendo difatti interesse nell'aiutare gli altri utenti |
| NFR-09 | Usabilità | L'applicazione deve essere abbastanza intuitiva da permettere la ricerca di una segnalazione in meno di 1 minuto | Tempo ricerca < 1 min | Usability Testing | Media | La scarsa usabilità può portare a un utilizzo ridotto del sistema in favore di altri strumenti come ad esempio canali telegram di notizie in tempo reale. |
| NFR-10 | Usabilità | L'applicazione deve essere abbastanza intuitiva da avere un tasso di errore per task sotto al 5% durante la fase di usability testing | Tasso errore < 5% | Usability Testing | Media | La scarsa usabilità può portare a un progressivo abbandono dell'applicazione e occorre sistemare un operazione se un consistente numero di persone non è in grado di usare il sistema correttamente |
| NFR-11 | Prestazioni | Le richieste di visualizzazione e i filtri più comuni devono impiegare meno di 300ms di latenza, in modo che non sia percettibile all'occhio umano | Latenza < 300ms per il 95% delle richieste di visualizzazione | Load Testing | Media | Grossi tempi di attesa possono scoraggiare un utente nell'uso dell'applicazione, facendogli di fatto perdere interesse |
| NFR-12 | Compatibilità | Il sistema deve supportare gli ultimi due rilasci dei browser web più comuni (Chrome, Firefox, Safari) e gli ultimi rilasci dei sistemi operativi mobili successivi al 2019 (Android vers. > 10, iOS vers. > 13) | Ultimi 2 rilasci browser web, versione Android > 10, versione iOS > 13 | Cross-Browser Testing e Cross-Device Testing| Media | L'applicazione deve essere compatibile con i principali browser e sistemi operativi attualmente in uso |
| NFR-13 | Manutenibilità | L'applicazione deve utilizzare un'architettura modulare per evitare riprogettazioni a seguito dell'introduzione di nuove funzionalità senza toccare il resto del sistema, mantenendo una copertura dei test automatici di almeno l'80% e un debito tecnico inferiore al 10% | Technical Debt Ratio < 10% e Code Coverage >= 80% | Analisi Statica | Media | Il sistema deve poter garantire il proprio funzionamento anche in caso di aggiunte di feature o di fix, senza pregiudicare il funzionamento dell'app a ogni minimo intervento |
| NFR-14 | Affidabilità | Il sistema deve garantire il salvataggio dei dati dell'utente anche in assenza di rete, salvati prima in locale, che andranno poi ad aggiornare il server quando ci si ricollegherà alla rete. Il client web deve tentare la sincronizzazione col server entro 5 secondi dal rilevamento del ripristino di connettività. | Sincronizzazione entro 5s dal ripristino | Network Interruption Testing | Media | Occorre garantire la disponibilità delle informazioni inserite dall'utente, per prevenirne la perdita e conseguentemente il doverle reinserire a causa di problemi con il server e/o di connettività |
| NFR-15 | Affidabilità | Il sistema deve effettuare il backup automatico dei dati per il database e le immagini con frequenza giornaliera, garantendo un Recovery Point Objective massimo di 24 ore in caso di problemi e attacchi | Recovery Point Objective <= 24 ore, Backup giornaliero | Test Disaster Recovery | Alta | Occorre garantire la resilienza dei dati anche in caso di attacchi e/o eventi avversi, in cui la conformità e la disponibilità dei dati possono essere compromessi |
| NFR-16 | Affidabilità | Il sistema deve garantire una coda di notifiche in uscita in caso di disservizi del provider di notifiche e i messaggi non inviati devono avere un Time-to-Live di 48 ore, ritentando l'invio con Backoff Esponenziale prima di essere scartati. | Time-To-Live di 48h, Tentativo di reinvio con Backoff Esponenziale | Fault Injection | Media | Occorre evitare che le comunicazioni vadano perse in caso di disservizi dei sistemi esterni o di connettività |
| NFR-17 | Manutenibilità | Tutti i parametri specifici del comune (Logo, Nome, Limiti mappa, ...) devono essere configurabili dal pannello dell'amministratore, senza richiedere modifiche al codice sorgente o interventi diretti sui server. | 100% dei Parametri inseriti mediante Dashboard dell'amministratore | Code Inspection | Alta | Occorre garantire la flessibilità del sistema per adattarsi facilmente a diverse istanze dei comuni, in modo che l'applicazione sia riutilizzabile da vari comuni|
| NFR-18 | Prestazioni | Il caricamento iniziale della visualizzazione della mappa deve avvenire in un tempo massimo di 3 secondi per ogni 1000 segnalazioni attive su reti 4G standard | Caricamento mappa < 3s su 4G per 1000 segnalazioni | Performance Testing | Alta | La scarsa usabilità può portare l'utente a rinunciare nell'utilizzare il sistema, dovendo difatti perdere troppo tempo nella consultazione delle segnalazioni |
| NFR-19 | Prestazioni | La generazione del file CSV deve richiedere meno di 3 secondi per non bloccare la navigazione utente ed eseguita in background | Export CSV < 3s | Performance Testing | Bassa | L'esportazione dei dati deve essere efficiente per non compromettere l'esperienza dell'utente, bloccandone la navigazione |
| NFR-20 | Efficienza | La dimensione di ogni foto non deve eccedere una soglia massima fissata a 5MB a foto. La foto sarà inoltre compressa per ridurre le dimensioni nello storage. | Dimensione < 5MB, foto compressa | Test Funzionale | Media | Essendo le foto un elemento chiave della piattaforma, è importante ottimizzarne le dimensioni per migliorare le prestazioni e ridurre i costi di storage, utilizzando tecniche di compressione appropriate |
| NFR-21 | Portabilità | Il Database del sistema deve supportare migrazione completa dei dati verso altri RDBMS tramite script di esportazione, per non obbligare i singoli comuni a utilizzare i Database di un Vendor specifico | Script migrazione compatibile con lo standard SQL e integrità dei dati post migrazione = 100% | Code Inspection e Integrity Testing | Bassa | Occorre garantire la portabilità dei dati per permettere la migrazione verso altri sistemi di database, essendo di fatto l'applicazione open-source e quindi indipendente da un singolo vendor |
| NFR-22 | Prestazioni | La ricerca testuale e l'applicazione di filtri complessi nella visualizzazione tabellare devono restituire i risultati entro 2 secondi per non rovinare l'usabilità dell'applicazione | Risposta query <= 2s per il 95% dei casi | Database Load Testing e Query Profiling | Alta | Occorre ottimizzare le query per garantire tempi di risposta rapidi e una buona esperienza utente |
| NFR-23 | Compatibilità | Le API pubbliche del sistema devono rispettare lo standard REST e usare solo il formato JSON per garantire massima interoperabilià con altri software già in uso nei vari comuni | uso di API REST, JSON | API Testing e Schema Validation | Alta | Occorre garantire la compatibilità delle API con i principali standard e formati utilizzati nei comuni, in modo da assicurare l'integrazione con altri servizi legacy senza problemi |
| NFR-24 | Affidabilità | Il sistema di geolocalizzazione deve registrare le coordinate della segnalazione con un margine di errore inferiore ai 10 metri rispetto alla posizione reale del GPS del dispositivo dell'utente che fa una segnalazione. | Errore GPS <= 10 metri | Field Testing e API Validation | Alta | Occorre garantire la precisione del sistema di geolocalizzazione per assicurare la corretta registrazione delle posizioni delle segnalazioni, per far si che gli utenti possano conoscere la posizione esatta del problema, ma anche per fare in modo che gli operatori comunali sappiano dove intervenire|
| NFR-25 | Sicurezza | Il sistema deve implementare Rate Limiting durante la fase di autenticazione per evitare attacchi Brute Force o DoS, bloccando un indirizzo IP dopo 5 tentativi falliti in un minuto, per almeno 20 minuti | Blocco IP di 20 minuti dopo 5 tentativi falliti in 1 minuto | Penetration Testing | Alta | Occorre implementare misure di sicurezza per prevenire attacchi di malintenzionati e garantire la disponibilità del sistema in caso di attacchi o traffico eccessivo |


## NOTE AGGIUNTIVE NON-FUNCTIONAL REQUIREMENTS:
#### Dimensione del Sistema, Scalabilità e Disponibilità:
- Le nostre scelte di Scalabilità sono state fatte su base percentuale, rispetto alla popolazione che realmente potrebbe usufruire del servizio, considerando che esiste una parte di popolazione che non è interessata a questo tipo di servizio o che non saprebbe come usarlo, come ad esempio persone anziane o molto giovani.
- Abbiamo inoltre scelto di garantire un accesso simultaneo molto elevato, per garantire la disponibilità del servizio nei momenti di picco, come ad esmpio in caso di agenti atmosferici avversi che possono causare un drastico aumento delle segnalazioni e degli accessi al sistema da parte dei cittadini che sono interessati nel fornire o nel ricevere aggiornamenti.
- Essendo inoltre un servizio critico, abbiamo scelto di garantire una disponibilità molto elevata, evitando perciò che il sistema possa essere inutilizzabile proprio nel momento di più bisogno, garantendo quindi una disponibilità quasi totale, anche in caso di eventi avversi o attacchi, implementando backup giornalieri e Disaster Recovery, permettendo inoltre il salvataggio dei dati in caso di disservizi o mancanza di connettività.
- Inoltre per garantire la disponbilità del sistema, il nostro sistema implementerà un'architettura modulare, in modo tale da poter isolare patch correttive o nuove funzionalità in moduli separati, non bloccando l'intero sistema in caso di problemi o aggiornamenti.

### Sicurezza: 
- Ricollegandoci al principio di Disponibilità, abbiamo scelto di implementare misure di sicurezza molto stringenti, per evitare il rischio che attacchi di utenti malintenzionati possano compromettere la disponibilità del sistema.
- Inoltre occorre garantire la sicurezza dei dati degli utenti, sia at rest che in transit, implementando misure di sicurezza adeguate per scongiurare il rischio di Data Breach, in modo tale da rispettare il GDPR e non perdere la fiducia degli utenti, fondamentali per il servizio offerto, basandosi difatti sulla partecipazione attiva dei cittadini. Infatti questo tipo di dati possono essere molto sensibili, come ad esempio i metadati delle foto che possono contenere informazioni sulla posizione, oppure le credenziali di accesso degli utenti, che potrebbero riutilizzare per altri servizi.

### Usabilità e Compatibilità:
- Abbiamo scelto di puntare molto sull'usabilità per evitare che gli utenti potessero essere scoraggiati nell'utilizzare il sistema, perdendo interesse e quindi difatti rendendo inutilizzabile l'applicazione anche per gli altri cittadini, infatti poche segnalazioni porterebbero a un abbandono progressivo del sistema.
- Essendo inoltre un servizio che si rivolge a un grosso numero di utenti, è fondamentale garantire un'ottima usabilità per arrivare a più utenti possibili, indipendentemente dalle loro competenze tecnologiche o dal dispositivo che utilizzano.

### Prestazioni:
- Le prestazioni sono un altro aspetto fondamentale per garantire una buona esperienza utente, soprattutto in scenari con grandi quantità di dati, come ad esempio la visualizzazione della mappa con molte segnalazioni attive, o l'applicazione di filtri complessi nella visualizzazione tabellare, che potrebbero compromettere l'usabilità se non ottimizzati correttamente.
- Inoltre, essendo le foto un elemento chiave della piattaforma, è importante ottimizzarne le dimensioni per migliorare le prestazioni e ridurre i costi di storage, utilizzando tecniche di compressione appropriate, senza però compromettere la qualità delle foto, che è fondamentale per la corretta identificazione del disservizio segnalato.

### Portabilità e Interoperabilità:
- Essendo l'applicazione open-source, abbiamo deciso di garantire la portabilità dei dati e la compatibilità delle API, usando i principali standard ad'oggi utilizzati assicurando così l'integrazione con altri servizi legacy e per fornire una facile migrazione verso altri sistemi, evitando così di relegare i singoli comuni a un vendor specifico.
=======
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

| ID    | Requirement statement (The system shall…) | Priority | User story ID | Notes |
|:------|:------------------------------------------|:---------|:--------------|:------|
| FR-XX |                                           |          |               |       |


---

# 7) Non-Functional Requirements (NFR)

| ID | Category | Requirement statement | Metric / Target | Verification | Priority | Notes |
|:---|:---|:---|:---|:---|:---|:---|
| NFR-01 | Scalabilità | Il sistema deve supportare almeno 500.000 utenti registrati | >= 500.000 utenti | Volume Testing | Alta | Abbiamo scelto questo valore avendo Torino circa 900_000 abitanti, di cui circa il 60% in età adatta a usare l'app |
| NFR-02 | Scalabilità | Il sistema deve garantire l'accesso simultaneo a 50.000 utenti simultanei | >= 50.000 utenti simultanei | Load Testing | Alta | Abbiamo scelto un valore rappresentante il 10% dei residenti in età adatta |
| NFR-03 | Disponibilità | La piattaforma deve garantire una disponibilità mensile di almeno il 99.5% | Uptime >= 99.5% | Monitoraggio continuo in produzione | Alta | Il sistema deve garantire una disponibilità pressoché totale, essendo un servizio critico per i cittadini |
| NFR-04 | Sicurezza | Tutte le comunicazioni tra utenti e sistema devono essere crittografate mediante protocollo HTTPS (Cifratura in Transit) utilizzando lo standard TLS1.2 o successivi | HTTPS, TLS >= 1.2 | Security Audit | Alta | Viaggiando, all'interno delle segnalazioni, dati sensibili quali i metadati delle foto che possono contenere informazioni quali la posizione, è necessario garantire la sicurezza delle comunicazioni da attaccanti malintenzionati (Man-in-the-Middle) |
| NFR-05 | Sicurezza | Tutte le password degli utenti devono essere opportunamente crittografate per garantire la sicurezza delle credenziali degli utenti, seguendo il principio di Cifratura at Rest | Utilizzo di Hash + Salt | Code Inspection e Security Audit | Alta | Essendo presenti dati sensibili, è fondamentale implementare misure di sicurezza adeguate, anche nel rispetto del GDPR |
| NFR-06 | Sicurezza | Tutti i dipendenti comunali devono autenticarsi con Autenticazione Forte (MFA) per garantire i principi di Autenticazione, Autorizzazione, Non Ripudio e un accesso basato per ruoli (Amministratore o Operatore Comunale) | MFA per 100% dipendenti, Role-Based Access Control | Security Testing | Alta | Occorre che tutti i dipendenti comunali usino l'autenticazione forte per garantire la sicurezza del sistema e per evitare che utenti malintenzionati possano avere accesso non autorizzato |
| NFR-07 | Usabilità | La piattaforma deve essere responsive, garantendo una corretta fruizione del servizio da qualsiasi dispositivo desktop o mobile | Design responsive su desktop/mobile | UI/UX Testing e Cross-Device Testing | Alta | L'applicazione deve essere intuitiva e facile da usare su tutti i dispositivi, sia per gli amministratori che la utilizzeranno principalmente da desktop e con pannelli personalizzati che dagli utenti che la useranno principalmente da dispositivi mobili |
| NFR-08 | Usabilità | L'applicazione deve essere abbastanza intuitiva da permettere l'inserimento di una segnalazione in meno di 3 minuti | Tempo di inserimento < 3 min | Usability Testing | Media | La scarsa usabilità può portare l'utente a rinunciare nell'inserire una segnalazione, perdendo difatti interesse nell'aiutare gli altri utenti |
| NFR-09 | Usabilità | L'applicazione deve essere abbastanza intuitiva da permettere la ricerca di una segnalazione in meno di 1 minuto | Tempo ricerca < 1 min | Usability Testing | Media | La scarsa usabilità può portare a un utilizzo ridotto del sistema in favore di altri strumenti come ad esempio canali telegram di notizie in tempo reale. |
| NFR-10 | Usabilità | L'applicazione deve essere abbastanza intuitiva da avere un tasso di errore per task sotto al 5% durante la fase di usability testing | Tasso errore < 5% | Usability Testing | Media | La scarsa usabilità può portare a un progressivo abbandono dell'applicazione e occorre sistemare un operazione se un consistente numero di persone non è in grado di usare il sistema correttamente |
| NFR-11 | Prestazioni | Le richieste di visualizzazione e i filtri più comuni devono impiegare meno di 300ms di latenza, in modo che non sia percettibile all'occhio umano | Latenza < 300ms per il 95% delle richieste di visualizzazione | Load Testing | Media | Grossi tempi di attesa possono scoraggiare un utente nell'uso dell'applicazione, facendogli di fatto perdere interesse |
| NFR-12 | Compatibilità | Il sistema deve supportare gli ultimi due rilasci dei browser web più comuni (Chrome, Firefox, Safari) e gli ultimi rilasci dei sistemi operativi mobili successivi al 2019 (Android vers. > 10, iOS vers. > 13) | Ultimi 2 rilasci browser web, versione Android > 10, versione iOS > 13 | Cross-Browser Testing e Cross-Device Testing| Media | L'applicazione deve essere compatibile con i principali browser e sistemi operativi attualmente in uso |
| NFR-13 | Manutenibilità | L'applicazione deve utilizzare un'architettura modulare per evitare riprogettazioni a seguito dell'introduzione di nuove funzionalità senza toccare il resto del sistema, mantenendo una copertura dei test automatici di almeno l'80% e un debito tecnico inferiore al 10% | Technical Debt Ratio < 10% e Code Coverage >= 80% | Analisi Statica | Media | Il sistema deve poter garantire il proprio funzionamento anche in caso di aggiunte di feature o di fix, senza pregiudicare il funzionamento dell'app a ogni minimo intervento |
| NFR-14 | Affidabilità | Il sistema deve garantire il salvataggio dei dati dell'utente anche in assenza di rete, salvati prima in locale, che andranno poi ad aggiornare il server quando ci si ricollegherà alla rete. Il client web deve tentare la sincronizzazione col server entro 5 secondi dal rilevamento del ripristino di connettività. | Sincronizzazione entro 5s dal ripristino | Network Interruption Testing | Media | Occorre garantire la disponibilità delle informazioni inserite dall'utente, per prevenirne la perdita e conseguentemente il doverle reinserire a causa di problemi con il server e/o di connettività |
| NFR-15 | Affidabilità | Il sistema deve effettuare il backup automatico dei dati per il database e le immagini con frequenza giornaliera, garantendo un Recovery Point Objective massimo di 24 ore in caso di problemi e attacchi | Recovery Point Objective <= 24 ore, Backup giornaliero | Test Disaster Recovery | Alta | Occorre garantire la resilienza dei dati anche in caso di attacchi e/o eventi avversi, in cui la conformità e la disponibilità dei dati possono essere compromessi |
| NFR-16 | Affidabilità | Il sistema deve garantire una coda di notifiche in uscita in caso di disservizi del provider di notifiche e i messaggi non inviati devono avere un Time-to-Live di 48 ore, ritentando l'invio con Backoff Esponenziale prima di essere scartati. | Time-To-Live di 48h, Tentativo di reinvio con Backoff Esponenziale | Fault Injection | Media | Occorre evitare che le comunicazioni vadano perse in caso di disservizi dei sistemi esterni o di connettività |
| NFR-17 | Manutenibilità | Tutti i parametri specifici del comune (Logo, Nome, Limiti mappa, ...) devono essere configurabili dal pannello dell'amministratore, senza richiedere modifiche al codice sorgente o interventi diretti sui server. | 100% dei Parametri inseriti mediante Dashboard dell'amministratore | Code Inspection | Alta | Occorre garantire la flessibilità del sistema per adattarsi facilmente a diverse istanze dei comuni, in modo che l'applicazione sia riutilizzabile da vari comuni|
| NFR-18 | Prestazioni | Il caricamento iniziale della visualizzazione della mappa deve avvenire in un tempo massimo di 3 secondi per ogni 1000 segnalazioni attive su reti 4G standard | Caricamento mappa < 3s su 4G per 1000 segnalazioni | Performance Testing | Alta | La scarsa usabilità può portare l'utente a rinunciare nell'utilizzare il sistema, dovendo difatti perdere troppo tempo nella consultazione delle segnalazioni |
| NFR-19 | Prestazioni | La generazione del file CSV deve richiedere meno di 3 secondi per non bloccare la navigazione utente ed eseguita in background | Export CSV < 3s | Performance Testing | Bassa | L'esportazione dei dati deve essere efficiente per non compromettere l'esperienza dell'utente, bloccandone la navigazione |
| NFR-20 | Efficienza | La dimensione di ogni foto non deve eccedere una soglia massima fissata a 5MB a foto. La foto sarà inoltre compressa per ridurre le dimensioni nello storage. | Dimensione < 5MB, foto compressa | Test Funzionale | Media | Essendo le foto un elemento chiave della piattaforma, è importante ottimizzarne le dimensioni per migliorare le prestazioni e ridurre i costi di storage, utilizzando tecniche di compressione appropriate |
| NFR-21 | Portabilità | Il Database del sistema deve supportare migrazione completa dei dati verso altri RDBMS tramite script di esportazione, per non obbligare i singoli comuni a utilizzare i Database di un Vendor specifico | Script migrazione compatibile con lo standard SQL e integrità dei dati post migrazione = 100% | Code Inspection e Integrity Testing | Bassa | Occorre garantire la portabilità dei dati per permettere la migrazione verso altri sistemi di database, essendo di fatto l'applicazione open-source e quindi indipendente da un singolo vendor |
| NFR-22 | Prestazioni | La ricerca testuale e l'applicazione di filtri complessi nella visualizzazione tabellare devono restituire i risultati entro 2 secondi per non rovinare l'usabilità dell'applicazione | Risposta query <= 2s per il 95% dei casi | Database Load Testing e Query Profiling | Alta | Occorre ottimizzare le query per garantire tempi di risposta rapidi e una buona esperienza utente |
| NFR-23 | Compatibilità | Le API pubbliche del sistema devono rispettare lo standard REST e usare solo il formato JSON per garantire massima interoperabilià con altri software già in uso nei vari comuni | uso di API REST, JSON | API Testing e Schema Validation | Alta | Occorre garantire la compatibilità delle API con i principali standard e formati utilizzati nei comuni, in modo da assicurare l'integrazione con altri servizi legacy senza problemi |
| NFR-24 | Affidabilità | Il sistema di geolocalizzazione deve registrare le coordinate della segnalazione con un margine di errore inferiore ai 10 metri rispetto alla posizione reale del GPS del dispositivo dell'utente che fa una segnalazione. | Errore GPS <= 10 metri | Field Testing e API Validation | Alta | Occorre garantire la precisione del sistema di geolocalizzazione per assicurare la corretta registrazione delle posizioni delle segnalazioni, per far si che gli utenti possano conoscere la posizione esatta del problema, ma anche per fare in modo che gli operatori comunali sappiano dove intervenire|
| NFR-25 | Sicurezza | Il sistema deve implementare Rate Limiting durante la fase di autenticazione per evitare attacchi Brute Force o DoS, bloccando un indirizzo IP dopo 5 tentativi falliti in un minuto, per almeno 20 minuti | Blocco IP di 20 minuti dopo 5 tentativi falliti in 1 minuto | Penetration Testing | Alta | Occorre implementare misure di sicurezza per prevenire attacchi di malintenzionati e garantire la disponibilità del sistema in caso di attacchi o traffico eccessivo |


## NOTE AGGIUNTIVE NON-FUNCTIONAL REQUIREMENTS:
#### Dimensione del Sistema, Scalabilità e Disponibilità:
- Le nostre scelte di Scalabilità sono state fatte su base percentuale, rispetto alla popolazione che realmente potrebbe usufruire del servizio, considerando che esiste una parte di popolazione che non è interessata a questo tipo di servizio o che non saprebbe come usarlo, come ad esempio persone anziane o molto giovani.
- Abbiamo inoltre scelto di garantire un accesso simultaneo molto elevato, per garantire la disponibilità del servizio nei momenti di picco, come ad esmpio in caso di agenti atmosferici avversi che possono causare un drastico aumento delle segnalazioni e degli accessi al sistema da parte dei cittadini che sono interessati nel fornire o nel ricevere aggiornamenti.
- Essendo inoltre un servizio critico, abbiamo scelto di garantire una disponibilità molto elevata, evitando perciò che il sistema possa essere inutilizzabile proprio nel momento di più bisogno, garantendo quindi una disponibilità quasi totale, anche in caso di eventi avversi o attacchi, implementando backup giornalieri e Disaster Recovery, permettendo inoltre il salvataggio dei dati in caso di disservizi o mancanza di connettività.
- Inoltre per garantire la disponbilità del sistema, il nostro sistema implementerà un'architettura modulare, in modo tale da poter isolare patch correttive o nuove funzionalità in moduli separati, non bloccando l'intero sistema in caso di problemi o aggiornamenti.

### Sicurezza: 
- Ricollegandoci al principio di Disponibilità, abbiamo scelto di implementare misure di sicurezza molto stringenti, per evitare il rischio che attacchi di utenti malintenzionati possano compromettere la disponibilità del sistema.
- Inoltre occorre garantire la sicurezza dei dati degli utenti, sia at rest che in transit, implementando misure di sicurezza adeguate per scongiurare il rischio di Data Breach, in modo tale da rispettare il GDPR e non perdere la fiducia degli utenti, fondamentali per il servizio offerto, basandosi difatti sulla partecipazione attiva dei cittadini. Infatti questo tipo di dati possono essere molto sensibili, come ad esempio i metadati delle foto che possono contenere informazioni sulla posizione, oppure le credenziali di accesso degli utenti, che potrebbero riutilizzare per altri servizi.

### Usabilità e Compatibilità:
- Abbiamo scelto di puntare molto sull'usabilità per evitare che gli utenti potessero essere scoraggiati nell'utilizzare il sistema, perdendo interesse e quindi difatti rendendo inutilizzabile l'applicazione anche per gli altri cittadini, infatti poche segnalazioni porterebbero a un abbandono progressivo del sistema.
- Essendo inoltre un servizio che si rivolge a un grosso numero di utenti, è fondamentale garantire un'ottima usabilità per arrivare a più utenti possibili, indipendentemente dalle loro competenze tecnologiche o dal dispositivo che utilizzano.

### Prestazioni:
- Le prestazioni sono un altro aspetto fondamentale per garantire una buona esperienza utente, soprattutto in scenari con grandi quantità di dati, come ad esempio la visualizzazione della mappa con molte segnalazioni attive, o l'applicazione di filtri complessi nella visualizzazione tabellare, che potrebbero compromettere l'usabilità se non ottimizzati correttamente.
- Inoltre, essendo le foto un elemento chiave della piattaforma, è importante ottimizzarne le dimensioni per migliorare le prestazioni e ridurre i costi di storage, utilizzando tecniche di compressione appropriate, senza però compromettere la qualità delle foto, che è fondamentale per la corretta identificazione del disservizio segnalato.

### Portabilità e Interoperabilità:
- Essendo l'applicazione open-source, abbiamo deciso di garantire la portabilità dei dati e la compatibilità delle API, usando i principali standard ad'oggi utilizzati assicurando così l'integrazione con altri servizi legacy e per fornire una facile migrazione verso altri sistemi, evitando così di relegare i singoli comuni a un vendor specifico.
>>>>>>> origin/dev
