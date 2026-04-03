## Use Case

---

## UC 11: Visualizzare segnalazioni su mappa

| Campo                     | Descrizione                                                                 |
|--------------------------|-----------------------------------------------------------------------------|
| ID                       | UC 3: Visualizzare segnalazioni su mappa                                   |
| Scope                    | Sistema Participium                                                        |
| Level                    | User goal                                                                  |
| Intention in Context     | Esplorare visivamente le problematiche urbane geolocalizzate sul territorio|
| Primary actor            | Utente (visitatore o registrato)                                           |
| Stakeholders' interests  | I cittadini vogliono una panoramica immediata dei problemi segnalati        |
| Precondition             | -                                                                           |
| Minimum guarantees     | La consultazione non altera i dati delle segnalazioni; l'integrità del database è preservata anche in caso di mancato caricamento della cartografia |
| Success guarantees       | L'utente visualizza i pin delle segnalazioni sulla mappa di Torino          |
| Main success scenario    | 1. Accesso alla sezione "Mappa"<br>2. Caricamento dati OpenStreetMap<br>3. Navigazione ed esplorazione |
| Extensions               | 3a. Selezione pin → accesso ai dettagli (UC 7)                              |


---

## UC 12: Consultare segnalazioni in formato tabellare

| Campo                     | Descrizione                                                                 |
|--------------------------|-----------------------------------------------------------------------------|
| ID                       | UC 4: Consultare segnalazioni in formato tabellare                         |
| Scope                    | Sistema Participium                                                        |
| Level                    | User goal                                                                  |
| Intention in Context     | Consultare l'elenco in modo strutturato e analitico                        |
| Primary actor            | Utente (visitatore o registrato)                                           |
| Stakeholders' interests  | Trasparenza pubblica sulle segnalazioni e stato di gestione                |
| Precondition             | -                                                                           |
| Minimum guarantees     | L'operazione di lettura non modifica lo stato o i contenuti delle segnalazioni esistenti |
| Success guarantees       | Lista ordinabile e filtrabile visualizzata                                 |
| Main success scenario    | 1. Selezione vista "Tabella"<br>2. Visualizzazione elenco<br>3. Applicazione filtri/ordinamenti<br>4. Aggiornamento dinamico |

---

## UC 13: Esportare segnalazioni in CSV

| Campo                     | Descrizione                                                                 |
|--------------------------|-----------------------------------------------------------------------------|
| ID                       | UC 5: Esportare segnalazioni in CSV                                        |
| Scope                    | Sistema Participium                                                        |
| Level                    | User goal                                                                  |
| Intention in Context     | Scaricare dati per analisi offline                                         |
| Primary actor            | Utente (visitatore o registrato)                                           |
| Stakeholders' interests  | Monitoraggio civico e analisi indipendente                                 |
| Precondition             | Visualizzazione tabellare attiva                                           |
| Minimum guarantees     | In caso di errore di generazione, non viene scaricato alcun file parziale e la sessione utente rimane stabile |
| Success guarantees       | Download file .csv con dati filtrati                                       |
| Main success scenario    | 1. Click "Esporta"<br>2. Elaborazione dati<br>3. Download file CSV          |

---

## UC 14: Visualizzare dettaglio segnalazione

| Campo                     | Descrizione                                                                 |
|--------------------------|-----------------------------------------------------------------------------|
|| ID                       | UC 6: Visualizzare dettaglio segnalazione                                  |
| Scope                    | Sistema Participium                                                        |
| Level                    | User goal                                                                  |
| Intention in Context     | Approfondire una problematica specifica                                    |
| Primary actor            | Utente o Personale Comunale                                                |
| Stakeholders' interests  | Accesso a dettagli completi per intervento                                 |
| Precondition             | Selezione di una segnalazione                                              |
| Minimum guarantees     | La visualizzazione non permette la modifica non autorizzata dei metadati o degli allegati della segnalazione |
| Success guarantees       | Visualizzazione completa (titolo, descrizione, categoria, foto, stato)     |
| Main success scenario    | 1. Caricamento pagina dettaglio<br>2. Visualizzazione foto (max 3) e testo<br>3. Verifica stato e aggiornamenti |

---

## UC 15: Seguire una segnalazione

| Campo                     | Descrizione                                                                 |
|--------------------------|-----------------------------------------------------------------------------|
|| ID                       | UC 7: Seguire una segnalazione                                             |
| Scope                    | Sistema Participium                                                        |
| Level                    | User goal                                                                  |
| Intention in Context     | Ricevere aggiornamenti automatici                                          |
| Primary actor            | Cittadino Autenticato                                                      |
| Stakeholders' interests  | Aumentare fiducia tramite comunicazioni tempestive                         |
| Precondition             | Login effettuato e pagina dettaglio aperta                                 |
| Minimum guarantees     | Il sistema impedisce la creazione di relazioni di "follow" duplicate per lo stesso binomio utente-segnalazione |
| Success guarantees       | Inserimento nella lista follower                                           |
| Main success scenario    | 1. Click "Segui segnalazione"<br>2. Conferma attivazione<br>3. Invio notifiche future |

# Cross-reference tra requisiti funzionali e casi d'uso

| ID FR   | ID UC            |
|---------|------------------|
| FR-03   | UC 3, UC 4, UC 6 |
| FR-10.1 | UC 6             |
| FR-11   | UC 3, UC 4, UC 6 |
| FR-12   | UC 3             |
| FR-13   | UC 3, UC 6       |
| FR-14   | UC 6             |
| FR-15   | UC 4             |
| FR-16   | UC 4             |
| FR-17   | UC 4             |
| FR-18   | UC 4             |
| FR-19   | UC 4             |
| FR-20   | UC 4             |
| FR-21   | UC 5             |
| FR-22   | UC 7             |
| FR-22.1 | UC 7             |
| FR-23   | UC 7             |