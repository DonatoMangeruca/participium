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

### Note
- S3: E' stato presupposto l'utilizzo di servizi di autenticazione interni, poichè nel documento iniziale fornito dal cliente non è stata esplicitamente  richiesta l'integrazione con servizi aggiuntivi (Es.: SPID, Google, ecc...).
- S4: Il servizio di notifiche viene gestito da un servizio esterno (Es.: Knock, Firebase, ecc...), così come il servizio di webmail, per garantire maggiore affidabilità e scalabilità.
- S6: Il servizio di messaggistica viene gestito internamente dal backend tramite framework specifici (Es.: TalkJS, ecc...).
- I4: La gestione dei file multimediali (foto segnalazioni) viene affidata ad un servizio CDN esterno, che garantisce una migliore gestione di file multimediali di grandi dimensioni.
- I3, I6: prevedendo una gestione del database interno, il servizio di backup dei dati applicativi viene gestito da un servizio esterno per garantire ridondanza in caso di failures nel database primario. 

# Work Breakdown Structure (WBS)

### WBS with traceability to PBS
| ID  | Work package                                   | Traced PBS outputs (IDs) |
|-----|-----------------------------------------------|--------------------------|
| 1   | Gestione del progetto (avvio e pianificazione)     | D1, D9, I1               |
| 2   | Raccolta e analisi dei requisiti          | D1, D2                   |
| 3   | Architettura                                 | D3, D4, I3               |
| 3.1 | Progettazione delle API                                     | D4                       |
| 3.2 | Selezione di framework e tecnologie          | D3                     |
| 4   | Sviluppo                                   | D8, S1, S2, S3, S4, S5, S6, S7, S8, S9, I3 |
| 4.1 | Implementazione del database                       | I3                       |
| 4.2 | Sviluppo backend                           | S2, S3, S4, S7           |
| 4.3 | Sviluppo frontend                          | S1, S5, S8, S9           |
| 5   | Storage multimediale                                 | I4                   |
| 6   | System Integration                            | D6, S1, S2, S6                 |
| 6.1 | Integrazione dei componenti di sistema (backend, frontend, servizi esterni)              | S1, S2, S6                   |
| 6.2 | Testing funzionale                            | D6                       |
| 7   | Quality assurance                             | D6, I5                   |
| 7.1 | Logging                          | I5                       |
| 7.2 | Verifica della qualità del sistema                   | D6                       |
| 8   | Gestione del rilascio                            | D10, D7, D5, I2, I6      |
| 8.1 | Deployment                             | I2, D10, I6                 |
| 8.2 | Preparazione dei manuali utente e amministratore | D5, D7                   |
| 9   | Gestione della documentazione                      | D3, D4, D5, D6, D7, D8, D10, D11 |
| 9.1 | Redazione della documentazione dell'architettura e delle API   | D3, D4                   |
| 9.2 | Redazione della documentazione tecnica e dei manuali  | D5, D7, D10              |
| 9.3 | Redazione della documentazione relativa alla sicurezza e alle licenze | D8, D11                  |

### Note

- **Gestione contenuti multimediali**: è stata modellata come attività separata perché il caricamento e la distribuzione delle immagini avvengono tramite servizi esterni (CDN / Object Storage). Questa scelta evita di sovraccaricare i server comunali, riduce il carico sull’infrastruttura applicativa e migliora scalabilità e prestazioni.

- **Integrazione del sistema**: rappresenta una fase critica in quanto coinvolge l’integrazione tra componenti interne (frontend, backend, database) e servizi esterni (mappe, notifiche, email, CDN). Eventuali incompatibilità possono compromettere il corretto funzionamento del sistema, per questo viene trattata come fase distinta.
---

# Gantt, dependencies, and critical path

## Activity table
| ID   | Activity                                   | Duration | Dependencies            | Start | End | Critical | Milestone      |
|------|---------------------------------------------|----------|-------------------------|-------|-----|----------|---------------|
| T1   | Gestione del progetto (avvio e pianificazione)    | 3        | //                      | W1    | W3  | SI       | Project Start |
| T2   | Raccolta e analisi dei requisiti        | 2        | T1                      | W4    | W5  | SI       | Req. Signed   |
| T3.1 | Progettazione delle API                              | 3        | T2                      | W6    | W8  | SI       |               |
| T3.2 | Selezione di framework e tecnologie             | 1        | T2                      | W6    | W6  | NO       |               |
| T4.1 | Implementazione del database                      | 2        | T2, T3.1                | W9    | W10 | SI       |               |
| T4.2 | Sviluppo backend                        | 8        | T3.1, T4.1              | W11   | W18 | SI       |               |
| T4.3 | Sviluppo frontend                         | 8        | T3.1, T4.2              | W13   | W20 | SI       |               |
| T5   | Storage multimediale                               | 2        | T3.1, T3.2              | W10   | W11 | NO       |               |
| T6.1 | Integrazione dei componenti di sistema (backend, frontend, servizi esterni)           | 2        | T4.2, T5, T4.3          | W21   | W22 | SI       |               |
| T6.2 | Testing funzionale                          | 2        | T4.2, T5, T4.3, T6.1    | W23   | W24 | SI       |               |
| T7.1 | Logging                      | 1        | T6.2                    | W25   | W25 | SI       |               |
| T7.2 | Verifica della qualità del sistema                | 2        | T6.2                    | W25   | W26 | NO       |               |
| T8.1 | Deployment                          | 1        | T7.1                    | W28   | W28 | SI       | Go Live       |
| T8.2 | Preparazione dei manuali utente e amministratore      | 2        | T8.1                    | W29   | W30 | NO       |               |
| T9.1 |  Redazione della documentazione dell'architettura e delle API           | 2        | T5                      | W12   | W13 | NO       |               |
| T9.2 | Redazione della documentazione tecnica e dei manuali         | 2        | T8.1                    | W30   | W31 | SI       |               |
| T9.3 | Redazione della documentazione relativa alla sicurezza e alle licenze         | 1        | T8.1                    | W32   | W32 | SI       | Project Close |


## Critical path
`T1 → T2 → T3.1 → T4.1 → T4.2 → T4.3 → T6.1 → T6.2 → T7.1 → T8.1 → T9.2 → T9.3`

![Gantt Diagram](../../data/img/image.png)

### Note

- **Parallelizzazione sviluppo**: backend e frontend vengono sviluppati in parallelo per ridurre la durata complessiva del progetto, assumendo API definite in fase di progettazione.

- **Integrazione e testing sequenziali**: System Integration e test funzionali avvengono dopo lo sviluppo completo, essendo fasi critiche che richiedono tutte le componenti disponibili.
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

| ID  | Rischio                                                                                         | Categoria | P | I | Esposizione | Livello    | Mitigazione                                                                                                                                                                                                     |
|:----|:------------------------------------------------------------------------------------------------|:----------|--:|--:|------------:|:-----------|:----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R1  | Instabilità di componenti software di terze parti (es. librerie per mappe o gestione immagini)  | Tecnico | 2 | 5 |          10 | Alto       | Utilizzare librerie stabili e monitorare aggiornamenti e breaking changes                                                                                                                                       |
| R2  | Limitazioni della piattaforma server nel gestire molte segnalazioni e immagini                  | Tecnico | 3 | 4 |          12 | Alto       | Ottimizzare upload immagini e prevedere scalabilità del sistema                                                                                                                                                 |
| R3  | Membri del team impegnati in altri corsi o attività                                             | Project | 3 | 2 |           6 | Medio      | Pianificazione realistica delle attività e divisione chiara dei compiti                                                                                                                                         |
| R4  | Problemi di comunicazione tra membri del team                                                   | Project | 4 | 3 |          12 | Alto       | Riunioni periodiche, documentazione condivisa e uso di strumenti collaborativi                                                                                                                                  |
| R5  | Utilizzo di tecnologie o framework non familiari al team                                        | Tecnico | 2 | 2 |           4 | Basso      | Studio preliminare                                                                                                                                                                                              |
| R6  | Problemi di conformità al GDPR nella gestione dei dati personali                                | Business | 3 | 4 |          12 | Alto       | Implementare policy privacy e gestione sicura dei dati                                                                                                                                                          |
| R7  | Caricamento di contenuti inappropriati o protetti da copyright da parte degli utenti            | Business | 5 | 3 |          15 | Alto       | Sistema di moderazione                                                                                                                                                                                          |
| R8  | Cambiamenti nei termini di utilizzo dei servizi esterni (API mappe, ecc.)                       | Business | 2 | 3 |           6 | Medio      | Monitorare i termini di servizio                                                                                                                                                                                |
| R9  | Vulnerabilità e Data Breach                                                                     | Privacy e Sicurezza | 2 | 5 |          10 | Medio      | Testing periodico, analisi dei log e strumenti di incident response                                                                                                                                             |
| R10 | Perdita del Know-how se un membro del team lascia il progetto                                   | Project | 2 | 4 |           8 | Medio      | Documentazione tecnica precisa e rigorosa e condivisione delle competenze (Rotazione dei task)                                                                                                                  |
| R11 | Scarsa Adozione dell'applicazione                                                               | Project | 3 | 5 |          15 | Alto       | Campagne Mirate di promozione coordinate dagli stakeholder                                                                                                                                                      |
| R12 | Indisponibilità dei Servizi di Hosting, Object Storage e Database                               | Tecnico | 2 | 5 |          10 | Medio      | Strategie di Backup Multi-Regione e procedure di Disaster Recovery per garantire la Disponibilità delle Informazioni                                                                                            |
| R13 | Attacchi di tipo Social Engineering/Phishing ai danni del team o dei dipendenti Comunali        | Sicurezza | 4 | 5 |          20 | Molto Alto | Formazione del Personale e implementazione di autenticazione forte mediante MFA per Admin e Sviluppatori                                                                                                        |
| R14 | Rischio di Privilege Escalation                                                                 | Sicurezza | 2 | 5 |          10 | Medio      | Implementazione dei principi di Least Privilege e Need-to-Know e controllo granulare degli accessi per chi può fare certe mansioni (Accessi differenziati per Admin e Utente Registrato)                        |
| R15 | Rischio di ricevere attacchi DoS e DDos per saturare le risorse (legato a R2)                   | Sicurezza | 3 | 3 |           9 | Medio      | Uso di un Web Application Firewall per la mitigazione di attacchi DoS mediante l'uso di Rate Limiting                                                                                                           |
| R16 | Costi operativi e di storage superiori al previsto (server, manutenzione, immagini)             | Business | 3 | 5 |          15 | Alto       | Definizione di un documento dei Costi (Total Cost of Ownership), compressione immagini e ottimizzazione dello storage                                                                                           |
| R17 | Segnalazione di Emergenze Critiche all'applicazione invece che ai numeri di emergenza (es. 112) | Legale | 3 | 3 |           9 | Medio      | Disclaimer non removibile che esplicita il fatto di avvalersi dei numeri di emergenza invece che all'applicazione in caso di incendi, crolli e altre emergenze critiche e sua aggiunta nei Termini di Servizio. |

### Note
- Il grado di esposizione è stato particolarmente influenzato da scelte di carattere economico e da rischi legati alla sicurezza e stabilità del sistema.
