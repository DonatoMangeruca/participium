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
| I1 | Repository Git e pipeline CI/CD | infrastruttura | versioning codice |
| I2 | Containerizzazione applicazione | infrastruttura | Docker |
| I3 | Database applicativo | infrastruttura | storage utenti, messaggi e segnalazioni |
| I4 | Storage file multimediali | infrastruttura | gestione file caricati |
| I5 | Sistema di logging | infrastruttura | raccolta e monitoraggio log applicativi |
| I6 | Sistema di backup | infrastruttura | backup periodico dei dati |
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
| ID  | Work package                                   | Traced PBS outputs (IDs) |
|-----|-----------------------------------------------|--------------------------|
| 1   | Project management (startup and planning)     | D1, D9, I1               |
| 2   | Requirements collection and analysis          | D1, D2                   |
| 3   | Architecture                                  | D3, D4, I3               |
| 3.1 | API design                                    | D4                       |
| 3.2 | Framework and technologies selection          | D3                       |
| 3.3 | Integration between backend and frontend      | D3                       |
| 4   | Development                                   | D8, S1, S2, S3, S4, S5, S7, S8, S9, I3 |
| 4.1 | Database implementation                       | I3                       |
| 4.2 | Backend development                           | S2, S3, S4, S7           |
| 4.3 | Frontend development                          | S1, S5, S8, S9           |
| 5   | Media storage                                 | I5, I4                   |
| 6   | System integration                            | D6, I1                   |
| 6.1 | Integration of system components              | S1, S2                   |
| 6.2 | Functional testing                            | D6                       |
| 7   | Quality assurance                             | D6, I5                   |
| 7.1 | Logging verification                          | I5                       |
| 7.2 | System quality verification                   | D6                       |
| 8   | Release management                            | D10, D7, D5, I2, I6      |
| 8.1 | System deployment                             | I2, D10                  |
| 8.2 | Preparation of user and administrator manuals | D5, D7                   |
| 9   | Documentation management                      | D3, D4, D5, D6, D7, D8, D10, D11 |
| 9.1 | Architecture and API documentation drafting   | D3, D4                   |
| 9.2 | Technical documentation and manuals drafting  | D5, D7, D10              |
| 9.3 | Security and licenses documentation drafting  | D8, D11                  |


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

| ID  | Rischio                                                                                         | Categoria | P | I | Esposizione | Livello | Mitigazione                                                                                                                                                                                                                                        |
|:----|:------------------------------------------------------------------------------------------------|:----------|--:|--:|------------:|:--------|:---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R1  | Instabilità di componenti software di terze parti (es. librerie per mappe o gestione immagini)  | Tecnico | 2 | 4 | 8 | Medio | Utilizzare librerie stabili e monitorare aggiornamenti e breaking changes                                                                                                                                                                          |
| R2  | Limitazioni della piattaforma server nel gestire molte segnalazioni e immagini                  | Tecnico | 3 | 4 | 12 | Alto | Ottimizzare upload immagini e prevedere scalabilità del sistema                                                                                                                                                                                    |
| R3  | Membri del team impegnati in altri corsi o attività                                             | Project | 3 | 2 | 6 | Medio | Pianificazione realistica delle attività e divisione chiara dei compiti                                                                                                                                                                            |
| R4  | Problemi di comunicazione tra membri del team                                                   | Project | 4 | 3 | 12 | Alto | Riunioni periodiche, documentazione condivisa e uso di strumenti collaborativi                                                                                                                                                                     |
| R5  | Utilizzo di tecnologie o framework non familiari al team                                        | Tecnico | 2 | 2 | 4 | Basso | Studio preliminare                                                                                                                                                                                                                                 |
| R6  | Problemi di conformità al GDPR nella gestione dei dati personali                                | Business | 3 | 5 | 15 | Alto | Implementare policy privacy e gestione sicura dei dati                                                                                                                                                                                             |
| R7  | Caricamento di contenuti inappropriati o protetti da copyright da parte degli utenti            | Business | 4 | 5 | 20 | Molto Alto | Sistema di moderazione                                                                                                                                                                                                                             |
| R8  | Cambiamenti nei termini di utilizzo dei servizi esterni (API mappe, ecc.)                       | Business | 2 | 3 | 6 | Medio | Monitorare i termini di servizio                                                                                                                                                                                                                   |
| R9  | Vulnerabilità e Data Breach                                                                     | Privacy e Sicurezza | 2 | 5 | 10 | Medio | Testing periodico, analisi dei log e strumenti di incident response                                                                                                                                                                                |
| R10 | Perdita del Know-how se un membro del team lascia il progetto                                   | Project | 3 | 4 | 12 | Alto | Documentazione tecnica precisa erigorosa e condivisione delle competenze (Rotazione dei task)                                                                                                                                                      |
| R11 | Scarsa Adozione dell'applicazione                                                               | Project | 3 | 5 | 15 | Alto | Campagne Mirate di promozione coordinate dagli stakeholder                                                                                                                                                                                         |
| R12 | Indisponibilità dei Servizi di Hosting, Object Storage e Database                               | Tecnico | 2 | 5 | 10 | Medio | Strategie di Backup Multi-Regione e procedure di Disaster Recovery per garantire la Disponibilità delle Informazioni                                                                                                                               |
| R13 | Attacchi di tipo Social Engineering/Phishing ai danni del team o dei dipendenti Comunali        | Sicurezza | 3 | 5 | 15 | Alto | Formazione del Personale e implementazione di autenticazione forte mediante MFA per Admin e Sviluppatori                                                                                                                                           |
| R14 | Rischio di Privilege Escalation                                                                 | Sicurezza | 2 | 4 | 8 | Medio | Implementazione dei principi di Least Privilege e Need-to-Know e controllo granulare degli accessi per chi può fare certe mansioni (Accessi differenziati per Admin e Utente Registrato)                                                           |
| R15 | Rischio di ricevere attacchi DoS e DDos per saturare le risorse (legato a R2)                   | Sicurezza | 3 | 4 | 12 | Alto | Uso di un Web Application Firewall per la mitigazione di attacchi DoS mediante l'uso di Rate Limiting                                                                                                                                              |
| R16 | Costi operativi e di storage superiori al previsto (server, manutenzione, immagini)             | Business | 3 | 5 | 15 | Alto | Definizione di un documento dei Costi (Total Cost of Ownership), compressione immagini e ottimizzazione dello storage                                                                                                                              |
| R17 | Segnalazione di Emergenze Critiche all'applicazione invece che ai numeri di emergenza (es. 112) | Legale | 3 | 5 | 15 | Alto | Disclaimer non removibile che esplicita il fatto di avvalersi dei numeri di emergenza invece che all'applicazione in caso di incendi, crolli e altre emergenze critiche e sua aggiunta nei Termini di Servizio.                                    |




