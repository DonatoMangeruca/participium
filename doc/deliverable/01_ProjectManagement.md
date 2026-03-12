# Product Breakdown Structure (PBS)

# Product Breakdown Structure (PBS)

| ID | Deliverable | Type | Notes |
|:---|:------------|:--------------------------------------------------|:------|
| S1 | Applicazione Web (UI) | software | interfaccia responsive con area pubblica, utente e admin |
| S2 | API gateway (backend / frontend) | software | backend REST; integrazione OpenStreetMap |
| S3 | Autenticazione e gestione utenti | software | registrazione, login, gestione profilo |
| S4 | Servizio di notifiche | software | notifiche piattaforma; cambio stato segnalazioni |
| S5 | Pannello amministratore | software | configurazione sistema, categorie e gestione utenti |
| S6 | Comunicazione utente - uffici comunali | software | sistema messaggistica e richieste di chiarimento tra utenti e operatori |
| S7 | Gestione segnalazioni | software | creazione, aggiornamento e gestione stato segnalazioni |
| S8 | Ricerca / filtraggio | software | ricerca per categoria, stato, posizione |
| S9 | Analisi utilizzo e statistiche | software | dashboard statistiche e analisi dati |
| I1 | Repository Git e pipeline CI/CD | prodotti infrastrutturali | versioning codice |
| I2 | Containerizzazione applicazione | prodotti infrastrutturali | Docker |
| I3 | Database applicativo | prodotti infrastrutturali | storage utenti, messaggi e segnalazioni |
| I4 | Storage file multimediali | prodotti infrastrutturali | gestione file caricati |
| I5 | Sistema di logging | prodotti infrastrutturali | raccolta e monitoraggio log applicativi |
| I6 | Sistema di backup | prodotti infrastrutturali | backup periodico dei dati |
| D1 | Documento descrizione informazioni applicativo | documentazione | descrizione del progetto |
| D2 | Documento dei requisiti | documentazione | requisiti funzionali e non funzionali |
| D3 | Documento architettura | documentazione | descrizione architettura software e interazioni tra frontend, backend e infrastruttura |
| D4 | Documentazione API | documentazione | Swagger |
| D5 | Manuale utente | documentazione | guida all’utilizzo della piattaforma per i cittadini |
| D6 | Documento testing | documentazione | strategia di test, casi di test e criteri di validazione |
| D7 | Manuale admin | documentazione | guida per amministratori della piattaforma |
| D8 | Sicurezza e privacy | documentazione | gestione dati personali, policy cookie, misure di sicurezza |
| D9 | Project plan | documentazione | pianificazione del progetto con milestones e deliverable |
| D10 | Manualistica di deploy | documentazione | istruzioni installazione, configurazione e avvio infrastruttura |
| D11 | Licenze | documentazione | elenco e condizioni di licenza dei componenti open source |

# Work Breakdown Structure (WBS)

### WBS with traceability to PBS
| ID  | Work package | Traced PBS outputs (IDs) |
|:----|:-------------|:--------------------------|
| #.# |              |                           |


---

# Gantt, dependencies, and critical path

## Activity table
| ID | Activity | Duration | Dependencies | Start | End | Critical | Milestone |
|:---|:---------|:---------|:-------------|:------|:----|:------|:---------|
| R# |          |          |              |       |     |       |          |


## Critical path
`X → X → X → ...`



---

# Risk Management

**Scales and thresholds**
- **Probability (P)**: 1 (rare) … 5 (almost certain)
- **Impact (I)**: 1 (minor) … 5 (critical)
- **Exposure**: `P × I` (range 1–25)

Risk level thresholds (by exposure):
- **Low**: 1–5
- **Medium**: 6–10
- **High**: 11–16
- **Very High**: >16



## Risks table
| ID | Risk | Category | P | I | P×I | Level | Mitigation / Response strategy |
|:---|:-----|:---------|--:|--:|----:|:------|:-------------------------------|
|  |      |          |   |   |     |       |                                |


