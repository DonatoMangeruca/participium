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

| ID    | Requirement statement (The system shall…) | Priority | User story ID | Notes |
|:------|:------------------------------------------|:---------|:--------------|:------|
| FR-XX |                                           |          |               |       |


---

# 7) Non-Functional Requirements (NFR)

| ID | Category | Requirement statement | Metric / Target | Verification | Priority | Notes |
|:---|:---|:---|:---|:---|:---|:---|
| NFR-01 | Scalabilità | Il sistema deve supportare almeno 500_000 utenti registrati | >= 500.000 utenti | Database Stress Testing | Alta | Abbiamo scelto questo valore avendo Torino circa 900_000 abitanti, di cui circa il 60% in età adatta a usare l'app |
| NFR-02 | Scalabilità | Il sistema deve garantire l'accesso simultaneo a 50_000 utenti simultanei | >= 50.000 utenti simultanei | Load Testing | Alta | Abbiamo scelto un valore rappresentante il 10% dei residenti in età adatta |
| NFR-03 | Disponibilità | La piattaforma deve garantire una disponibilità mensile di almeno il 99.5% | Uptime >= 99.5% | Monitoraggio in produzione | Alta | Il sistema deve garantire una disponibilità pressoché totale, essendo un servizio critico per i cittadini |
| NFR-04 | Sicurezza | Tutte le Comunicazione tra Utenti e Sistema devono essere crittografate mediante protocollo HTTPS (Cifratura in Transit) utilizzando lo standard TLS1.2 o successivi | HTTPS, TLS >= 1.2 | Security Audit | Alta | Viaggiando, all'interno delle segnalazioni, dati sensibili quali i metadati delle foto che possono contenere informazioni quali la posizione, è necessario garantire la sicurezza delle comunicazioni da attaccanti malintenzionati (Man-in-the-Middle) |
| NFR-05 | Sicurezza | Tutte le PW degli utenti devono essere opportunamente hashate e salate per garantire la sicurezza delle credenziali degli utenti, seguendo il principio di Cifratura at Rest mediante l'uso dello standard AES-256 | Hash + Salt, AES-256 | Code Inspection | Alta | Essendo presenti dati sensibili, è fondamentale implementare misure di sicurezza adeguate, anche nel rispetto del GDPR |
| NFR-06 | Sicurezza | Tutti i dipendenti comunali devono autenticarsi con Autenticazione Forte (MFA) per garantire i principi di Autorizzazione e Non Ripudio e un accesso basato per ruoli (Visitatore, Admin, Utente Registrato) | MFA per 100% dipendenti, RBAC | Test Funzionale | Alta | Occorre che tutti i dipendenti comunali utilizzino l'autenticazione forte per garantire la sicurezza del sistema e per evitare che utenti malintenzionati possano avere accesso non autorizzato |
| NFR-07 | Usabilità | La piattaforma deve essere Responsive, garantendo una corretta fruizione del servizio da qualsiasi dispositivo Desktop o Mobile | Responsive su Desktop/Mobile | UI/UX Testing | Alta | L'applicazione deve essere intuitiva e facile da usare su tutti i dispositivi, sia per admin che la utilizzeranno principalmente da Desktop o panel personalizzati che da utenti che la useranno principalmente da dispositivi mobili |
| NFR-08 | Usabilità | L'applicazione deve essere sufficientemente intuitiva da permettere l'inserimento di una segnalazione in meno di 3 minuti | Tempo inserimento < 3 min | Usability Testing | Alta | La scarsa usabilità può portare l'utente a rinunciare nell'inserire una segnalazione, perdendo difatti interesse nell'aiutare gli altri utenti |
| NFR-09 | Usabilità | L'applicazione deve essere sufficientemente intuitiva da permettere la ricerca di una segnalazione in meno di 1 minuto | Tempo ricerca < 1 min | Usability Testing | Media | La scarsa usabilità può portare a un utilizzo ridotto del sistema in favore di altri strumenti (Es. Canali di Telegram di notizie in tempo reale) |
| NFR-10 | Usabilità | L'applicazione deve essere sufficientemente intuitiva da avere un tasso di errore per task sotto al 5% durante la fase di usability testing | Tasso errore < 5% | Usability Testing | Media | La scarsa usabilità può portare a un progressivo abbandono dell'applicazione e occorre sistemare un operazione se un consistente numero di persone non è in grado di usare il sistema correttamente |
| NFR-11 | Usabilità | Il numero di ticket aperti mensilmente dovranno essere al di sotto del 5% per task | Ticket < 5% per task | Analisi statistiche | Bassa | Un così alto numero di ticket di spiegazione per uno specifico task può significare che il task sia implementato male o comunque non così intuitivo |
| NFR-12 | Usabilità | Le richieste di visualizzazione e i filtri più comuni devono stare al di sotto dei 300ms di latenza, in modo che non sia percettibile all'occhio umano | Latenza < 300ms | Performance Profiling | Alta | Grossi tempi di attesa possono scoraggiare un utente nell'uso dell'applicazione, facendogli di fatto perdere interesse |
| NFR-13 | Compatibilità | Il Sistema deve supportare le ultime 2 major release dei Browser Web Moderni (Chrome, Firefox, Safari) e gli ultimi rilasci dei Sistemi Operativi Mobili successivi al 2019 (Android vers. > 10, iOS vers. > 13) | Ultime 2 major release Browser Web, Android>10, iOS>13 | Cross-Browser Testing | Alta | L'applicazione deve essere compatibile con i principali browser e sistemi operativi attualmente in uso|
| NFR-14 | Manutenibilità | Utilizzo di Architettura Modulare per evitare riprogettazioni per introdurre nuove funzionalità senza toccare il core del sistema, mantenendo una copertura dei test automatici di almeno l'80% | Code Coverage >= 80% | Analisi Statica | Media | Il sistema deve poter garantire il proprio funzionamento anche in caso di aggiunte di feature o di fix, senza pregiudicare il funzionamento dell'app a ogni minimo intervento |
| NFR-15 | Disponibilità | Salvataggio di dati utente anche in assenza di rete, salvati prima in locale che vanno poi ad aggiornare il server quando ci si ricollega alla rete. Il client web deve tentare la sincronizzazione col server entro 5 secondi dal rilevamento del ripristino di connettività. | Sync entro 5s dal ripristino | E2E Testing | Alta | Occorre garantire la disponibilità delle informazioni inserite dall'utente, per prevenirne la perdita e conseguentemente il doverle reinserire a causa di problemi con il server e/o di connettività |
| NFR-16 | Disponibilità | Backup automatico dei dati per DB e Immagini con frequenza giornaliera, garantendo un Recovery Point Objective massimo di 24 ore in caso di problemi/attacchi | RPO <= 24 ore, Backup giornaliero | Test Disaster Recovery | Alta | Occorre garantire la resilienza dei dati anche in caso di attacchi e/o eventi avversi, in cui la conformità e la disponibilità dei dati possono essere compromessi |
| NFR-17 | Disponibilità | Il sistema deve garantire una coda di notifiche in uscita in caso di disservizi del provider di notifiche e i messaggi non inviati devono avere un Time-to-Live di 48 ore, ritentando l'invio con Backoff Esponenziale prima di essere scartati. | TTL 48h, Backoff Esponenziale | Integration Testing | Media | Occorre evitare che le comunicazioni vadano perse in caso di disservizi dei sistemi esterni o di connettività |
| NFR-18 | Manutenibilità | Tutti i parametri specifici del comune (Logo, Nome, Limiti mappa, ...) devono apparire in specifici file d'ambiente per non modificare il codice sorgente per ogni comune che lo adotterà. | Parametri in file d'ambiente | Code Inspection | Alta | Occorre garantire la flessibilità del sistema per adattarsi facilmente a diverse istanze dei comuni, in modo che l'applicazione sia riutilizzabile da vari comuni|
| NFR-19 | Prestazioni | Il caricamento iniziale della Visualizzazione della Mappa deve avvenire in un tempo massimo di 2 secondi per ogni 1000 segnalazioni attive su reti 4G standard | Caricamento < 2s su 4G per 1000 sig. | Performance Testing | Alta | L'ottimizzazione delle prestazioni è cruciale per garantire un'esperienza utente soddisfacente, soprattutto in scenari con grandi quantità di dati |
| NFR-20 | Prestazioni | L'esportazione dei dati in CSV deve richiedere meno di 3 secondi (o essere eseguita in background) per non bloccare la navigazione utente | Export CSV < 3s o background | Performance Testing | Media | L'esportazione dei dati deve essere efficiente per non compromettere l'esperienza dell'utente, bloccandone la navigazione |
| NFR-21 | Efficienza | La dimensione di ogni foto non deve eccedere una soglia massima fissata a 5MB a foto. La foto sarà inoltre compressa per ridurre le dimensioni nello storage. | Dimensione < 5MB, foto compressa | Test Funzionale | Media | Essendo le foto un elemento chiave della piattaforma, è importante ottimizzarne le dimensioni per migliorare le prestazioni e ridurre i costi di storage, utilizzando tecniche di compressione appropriate |
| NFR-22 | Portabilità | Il DB del sistema deve supportare migrazione completa dei dati verso altri RDBMS tramite script di esportazione, per non relegare i singoli comuni a un Vendor specifico | Script migrazione funzionante | Database Migration Test | Media | Occorre garantire la portabilità dei dati per permettere la migrazione verso altri sistemi di database, essendo di fatto l'applicazione open-source e quindi indipendente da un singolo vendor |
| NFR-23 | Prestazioni | La ricerca testuale e l'applicazione di filtri complessi nella visualizzazione tabellare devono restituire i risultati entro 2 secondi per non rovinare l'usabilità dell'applicazione | Risposta query <= 2s | Query Profiling | Alta | Occorre ottimizzare le query per garantire tempi di risposta rapidi e una buona esperienza utente |
| NFR-24 | Compatibilità | Le API pubbliche del sistema devono rispettare lo standard REST e usare solo il formato JSON per garantire massima interoperabilià con altri software già in uso nei vari comuni | API REST, JSON | API Testing | Alta | Occorre garantire la compatibilità delle API con i principali standard e formati utilizzati nei comuni, in modo da assicurare l'integrazione con altri servizi legacy senza problemi |
| NFR-25 | Funzionabilità | Il sistema di geolocalizzazione deve registrare le coordinate della segnalazione con un margine di errore non superiore a 10 metri rispetto alla posizione reale del GPS del dispositivo che fa la segnalazione. | Errore GPS <= 10 metri | Field Testing | Alta | Occorre garantire la precisione del sistema di geolocalizzazione per assicurare la corretta registrazione delle posizioni delle segnalazioni, per dare modo agli utenti di conoscere la posizione esatta del disservizio, ma anche per fare in modo che gli operatori comunali sappiano dove intervenire|
| NFR-26 | Sicurezza | Il Sistema deve implementare Rate Limiting per evitare attacchi Brute Force o DoS, bloccando un indirizzo IP dopo 5 tentativi falliti in un minuto, per almeno 20 minuti | Blocco IP 20 min dopo 5 fail in 1 min | Security Testing | Alta | Occorre implementare misure di sicurezza per prevenire attacchi di malintenzionati e garantire la disponibilità del sistema in caso di attacchi o traffico eccessivo |


## NOTE AGGIUNTIVE NON-FUNCTIONAL REQUIREMENTS:
#### Dimensione del Sistema, Scalabilità e Disponibilità:
- Le nostre scelte di Scalabilità sono state fatte su base percentuale, rispetto alla popolazione che realmente potrebbe usufruire del servizio, considerando che esiste una parte di popolazione che non è interessata a questo tipo di servizio o che non saprebbe come usarlo, come ad esempio persone anziane o molto giovani.
- Abbiamo inoltre scelto di garantire un accesso simultaneo molto elevato, per garantire la disponibilità del servizio nei momenti di picco, come ad in caso di agenti atmosferici avversi che possono causare un drastico aumento delle segnalazioni e degli accessi al sistema da parte dei cittadini che sono interessati nel fornire o nel ricevere aggiornamenti.
- Essendo inoltre un servizio critico e che quindi può necessitare di essere usato in situazioni di emergenza, abbiamo scelto di garantire una disponibilità molto elevata, evitando perciò che il sistema possa essere inutilizzabile proprio nel momento di più bisogno, garantendo quindi una disponibilità quasi totale, anche in caso di eventi avversi o attacchi, implementando backup giornalieri e Disaster Recovery, permettendo inoltre il salvataggio dei dati in caso di disservizi o mancanza di connettività.
- Inoltre per garantire la disponbilità del sistema, il nostro sistema implementerà un'architettura modulare, in modo tale da poter isolare patch correttive o nuove funzionalità in moduli separati, non bloccando l'intero sistema in caso di problemi o aggiornamenti.

### Sicurezza: 
- Ricollegandoci al principio di Disponibilità, abbiamo scelto di implementare misure di sicurezza molto stringenti, per evitare il rischio che attacchi di utenti malintenzionati possano compromettere la disponibilità del sistema.
- Inoltre occorre garantire la sicurezza dei dati degli utenti, sia at rest che in transit, implementando misure di sicurezza adeguate per scongiurare il rischio di Data Breach, in modo tale da rispettare il GDPR e non perdere la fiducia degli utenti, fondamentali per il servizio offerto, basandosi sulla partecipazione attiva dei cittadini. Infatti questo tipo di dati possono essere molto sensibili, come ad esempio i metadati delle foto che possono contenere informazioni sulla posizione, oppure le credenziali di accesso degli utenti, che potrebbero riutilizzare per altri servizi.

### Usabilità e Compatibilità:
- Abbiamo scelto di puntare molto sull'usabilità per evitare che gli utenti potessero essere scoraggiati nell'utiilizzare il sistema, perdendo difatti interesse e quindi difatti rendendo inutilizzabile l'applicazione anche per gli altri cittadini, infatti poche segnalazioni porterebbero a un abbandono progressivo e totale del sistema.
- Essendo inoltre un servizio che si rivolge a un grosso numero di utenti, è fondamentale garantire un'ottima usabilità per arrivare a più utenti possibili, indipendentemente dalle loro competenze tecnologiche o dal dispositivo che utilizzano.

### Prestazioni:
- Le prestazioni sono un altro aspetto fondamentale per garantire una buona esperienza utente, soprattutto in scenari con grandi quantità di dati, come ad esempio la visualizzazione della mappa con molte segnalazioni attive, o l'applicazione di filtri complessi nella visualizzazione tabellare, che potrebbero compromettere l'usabilità se non ottimizzati correttamente.
- Inoltre, essendo le foto un elemento chiave della piattaforma, è importante ottimizzarne le dimensioni per migliorare le prestazioni e ridurre i costi di storage, utilizzando tecniche di compressione appropriate, senza però compromettere la qualità delle foto, che è fondamentale per la corretta identificazione del disservizio segnalato.

### Portabilità e Interoperabilità:
- Essendo l'applicazione open-source, abbiamo deciso di garantire la portabilità dei dati e la compatibilità delle API, usando i principali standard ad'oggi utilizzati assicurando così l'integrazione con altri servizi legacy e per fornire una facile migrazione verso altri sistemi, evitando così di relegare i singoli comuni a un vendor specifico.
