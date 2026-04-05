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
| PER-XX |      |      |                      |       |             |                         |                                  |

---

# 5) User Stories

| ID    | Persona/Role | User story (As a… I want… so that…) |
|:------|:-------------|:------------------------------------|
| US-XX |              |                                     |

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
