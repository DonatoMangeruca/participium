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

| ID    | Interface             | Actor                                   | Physical interface                      | Logical interface                              |
|-------|----------------------|-----------------------------------------|-----------------------------------------|------------------------------------------------|
| IF-01 | Portale Cittadino    | Cittadino (Registrato/Visitatore)       | Smartphone/PC con connessione a Internet| Web App Responsive                             |
| IF-02 | Dashboard Operativa  | Operatore (Uffici Comunali)             | PC con connessione a Internet           | Dashboard di gestione segnalazioni              |
| IF-03 | Pannello Admin       | Amministratore                          | PC con connessione a Internet           | Dashboard di amministrazione e analytics        |
| IF-04 | Servizio Mappe      | OpenStreetMap                           | Connessione a Internet                  | API REST / Tile Server                         |
| IF-05 | Servizio Notifiche/Email | Knock / Firebase / Provider SMTP   | Connessione a Internet                  | API / SDK                                      |
| IF-06 | Storage Multimediale | Content Delivery Network (CDN)          | Connessione a Internet                  | API / Protocollo HTTPS per gestione foto        |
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

| ID    | Requirement statement (The system shall…) | Priority | User story ID | Notes |
|:------|:------------------------------------------|:---------|:--------------|:------|
| FR-XX |                                           |          |               |       |


---

# 7) Non-Functional Requirements (NFR)

| ID     | Category | Requirement statement | Metric / Target | Verification                           | Priority | Notes |
|:-------|:---------|:----------------------|:----------------|:---------------------------------------|:---------|:------|
| NFR-XX |          |                       |                 |                                        |          |       |