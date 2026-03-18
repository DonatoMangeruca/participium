# 1) Stakeholders

| ID     | Stakeholder name | Description | Role | Main concerns |
|:-------|:-----------------|:------------|:-----|:--------------|
| STK-## |                  |             |      |               |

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

| ID | Requirement statement (The system shall…) | Priority | User story ID | Notes |
|:------|:------------------------------------------|:---------|:--------------|:------|

| FR-01 | Il sistema deve consentire agli utenti di creare un account cittadino | Alta | | L’utente deve potersi registrare per inserire una segnalazione |
| FR-01.1 | Il sistema deve memorizzare le informazioni identificative di base di un utente (username, nome, cognome) | Alta | | I dati inseriti dagli utenti non devono andare persi |
| FR-01.2 | Il sistema deve consentire agli utenti di poter confermare l'indirizzo email tramite un link di verifica | Alta | | L’account deve restare inattivo finché l’email non è verificata |
| FR-02 | Il sistema deve consentire agli utenti registrati di effettuare l'accesso | Alta | | Accesso tramite credenziali (es. email + password) |
| FR-03 | Il sistema deve consentire ai visitatori di poter accedere al portale pubblico per consultare le segnalazioni | Alta | | Non è richiesta autenticazione |
| FR-04 | Il sistema deve consentire agli utenti di aggiornare le informazioni del proprio profilo | Media | | L’utente può modificare i propri dati personali |
| FR-05 | Il sistema deve consentire agli utenti registrati di poter inserire una foto profilo opzionale | Bassa | | Upload immagine associata all’account |
| FR-06 | Il sistema deve consentire agli utenti registrati di poter abilitare / disabilitare la ricezione delle notifiche via mail sul proprio profilo | Bassa | | Preferenza salvata a livello utente |
| FR-07 | Il sistema deve consentire agli utenti registrati di inserire una o più segnalazioni | Alta | | Creazione di nuove segnalazioni |
| FR-07.1 | Il sistema deve consentire agli utenti registrati di poter selezionare una posizione su una mappa di Torino basata su OpenStreetMap | Alta | | Selezione tramite interazione con mappa (click) |
| FR-07.2 | Il sistema deve consentire di inserire un titolo per la segnalazione | Media | | Campo obbligatorio |
| FR-07.3 | Il sistema deve consentire di inserire una descrizione testuale | Bassa | | Campo descrittivo |
| FR-07.4 | Il sistema deve consentire di allegare fino a un massimo di 3 immagini | Bassa | | Validazione lato sistema sul numero massimo |
| FR-08 | Il sistema deve associare ogni segnalazione inserita al segnalante | Alta | | Relazione tra utente segnalante e segnalazione |
| FR-09 | Il sistema deve consentire ad un utente registrato di contrassegnare una segnalazione come anonima | Bassa | | L’identità non viene mostrata pubblicamente |
| FR-09.1 | Il sistema deve garantire che l'identità del segnalante, nelle segnalazioni anonime, non sia mostrata al pubblico | Bassa | | L’identità resta visibile solo al sistema |
| FR-10 | Il sistema deve tracciare lo stato di una segnalazione | Alta | | Ogni segnalazione ha uno stato corrente |
| FR-10.1 | Il sistema deve supportare i seguenti stati: Pending Approval, Assigned, In Progress, Suspended, Rejected, Resolved | Alta | | Elenco stati previsti per una segnalazione |
| FR-10.2 | Il sistema deve consentire agli operatori comunali di aggiornare lo stato di una segnalazione | Alta | | Solo utenti con ruolo operatore |
| FR-10.3 | Il sistema deve consentire di specificare una motivazione quando una segnalazione viene respinta | Bassa | | Campo testuale obbligatorio se stato = Rejected |
| FR-11 | Il sistema deve supportare la classificazione per categoria delle segnalazioni | Bassa | | Ogni segnalazione appartiene a una categoria |
| FR-11.1 | Il sistema deve supportare le seguenti categorie: Waterworks-DrinkingWater, Architectural Barriers, Sewerage, Public Lighting, Waste, Road Signs and Traffic Lights, Roads and Urban Furniture, Public Green Areas and Playgrounds, Other | Bassa | | Lista chiusa definita dal sistema |
| FR-12 | Il sistema deve visualizzare le segnalazioni su una mappa come elementi geolocalizzati (longitudine e latitudine) | Alta | | Ogni segnalazione è rappresentata con marker sulla mappa di OpenStreetMap|
| FR-13 | Il sistema deve consentire agli utenti di poter accedere ai dettagli di una segnalazione selezionandola sulla mappa fornita | Media | | Click su marker apre dettaglio |
| FR-14 | Il sistema deve mostrare titolo, descrizione, categoria, stato, posizione e immagini nella pagina di dettaglio riferita alla segnalazione| Bassa | | Vista completa della segnalazione |
| FR-15 | Il sistema deve fornire una visualizzazione tabellare delle segnalazioni | Bassa | | Alternativa alla vista mappa |
| FR-16 | Il sistema deve supportare il filtraggio delle segnalazioni per categoria | Media | | Filtro applicato alla lista/tabella |
| FR-17 | Il sistema deve supportare il filtraggio delle segnalazioni per intervallo temporale | Media | | Filtro su data creazione |
| FR-18 | Il sistema deve supportare il filtraggio delle segnalazioni per stato | Media | | Filtro su stato |
| FR-19 | Il sistema deve supportare l'ordinamento delle segnalazioni per campi specifici | Media | | Ordinamento per data, stato, ecc. |
| FR-20 | Il sistema deve consentire agli utenti di cercare le segnalazioni | Media | | Ricerca per parole chiave |
| FR-21 | Il sistema deve consentire l'esportazione dei risultati in formato CSV | Media | | Export dei dati filtrati |
| FR-22 | Il sistema deve consentire agli utenti registrati di seguire l'evoluzione di una segnalazione | Bassa | | Meccanismo di “follow” della segnalazione |
| FR-22.1 | Il sistema deve consentire agli utenti di seguire segnalazioni create da altri utenti | Bassa | | Non limitato al segnalante |
| FR-23 | Il sistema deve inviare delle notifiche ai segnalanti (e ai cittadini che hanno scelto di seguire la segnalazione ) per fornire aggiornamenti sull'evoluzione della segnalazione effettuata | Alta | | Trigger su cambio stato |
| FR-24 | Il sistema deve consentire agli utenti registrati di poter comunicare, attraverso una messaggistica diretta, con un operatore comunale | Media | | Sistema di messaggistica interno |
| FR-24.1 | Il sistema deve consentire agli operatori comunali di richiedere chiarimenti | Media | | Messaggi tra operatore e cittadino |
| FR-24.2 | Il sistema deve consentire agli operatori comunali di fornire aggiornamenti | Media | | Comunicazione stato avanzamento |
| FR-24.3 | Il sistema deve consentire agli utenti di poter avviare una chat di messaggistica diretta con gli operatori comunali | Media | | Avvio conversazione da utente |
| FR-25 | Il sistema deve consentire agli utenti registrati e ai visitatori di vedere le statistiche pubbliche | Media | | Accessibili senza login |
| FR-25.1 | Il sistema deve tenere traccia del numero di segnalazioni per categoria | Media | | Conteggio aggregato |
| FR-25.2 | Il sistema deve tenere traccia dei trend nel tempo aggregati per giorno | Media | | Definizione granularità specifica |
| FR-25.3 | Il sistema deve tenere traccia dei trend nel tempo aggregati per settimana | Media | | Definizione granularità specifica |
| FR-25.4 | Il sistema deve tenere traccia dei trend nel tempo aggregati per mese | Media | | Definizione granularità specifica |
| FR-26 | Il sistema deve consentire agli amministratori di vedere le statistiche private | Media | | Accesso limitato agli admin |
| FR-26.1 | Il sistema deve tenere traccia del numero di segnalazioni per stato | Media | | Statistiche interne |
| FR-26.2 | Il sistema deve tenere traccia del numero di segnalazioni per tipologia | Media | | Analisi categorie |
| FR-26.3 | Il sistema deve tenere traccia del numero di segnalazioni per tipologia e stato | Media | | Analisi combinata |
| FR-26.4 | Il sistema deve tenere traccia del numero di segnalazioni per segnalante | Media | | Analisi utenti |
| FR-26.5 | Il sistema deve tenere traccia del numero di segnalazioni per segnalante e tipologia | Media | | Analisi avanzata |
| FR-26.6 | Il sistema deve tenere traccia del numero di segnalazioni per segnalante, tipologia e stato | Media | | Analisi avanzata |
| FR-26.7 | Il sistema deve tenere traccia del numero di segnalazioni inserite dal top 1% dei segnalanti, per tipologia | Media | | Analisi avanzata |
| FR-26.8 | Il sistema deve tenere traccia del numero di segnalazioni inserite dal top 5% dei segnalanti, per tipologia | Media | | Analisi avanzata |
| FR-27 | Il sistema deve consentire agli amministratori di gestire gli utenti | Alta | | Creazione/modifica/eliminazione utenti |

---

# 7) Non-Functional Requirements (NFR)

| ID     | Category | Requirement statement | Metric / Target | Verification                           | Priority | Notes |
|:-------|:---------|:----------------------|:----------------|:---------------------------------------|:---------|:------|
| NFR-XX |          |                       |                 |                                        |          |       |