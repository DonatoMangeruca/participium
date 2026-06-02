## 1 `ReportService.create_report`

### Control Flow Graph

![](../../data/img/wb-cf-01.png)

### Atomic Conditions

| Condition ID | Description |
| :--- | :--- |
| C1 | `category_id is not None` |
| C2 | `int(category_id)` |
| C3 | `resolved_category_id is not None` |
| C4 | `not category or not category.is_active` |
| C5 | `not title or not description` |
| C6 | `latitude is None or longitude is None` |
| C7 | `float(latitude) and float(longitude)` |
| C8 | `len(photos) > 0` |
| C9 | `photos[i] is not None and photos[i].filename is not None` |
| C10 | `len(valid_photos) == 0` |
| C11 | `len(valid_photos) > 3` |
| C12 | `len(valid_photos) > 0` |

### Structural Lower Bound

| Metrica | Valore |
| :--- | :--- |
| Nodi Decisionali | 16 |
| Complessità Ciclomatica (CC) | 16 + 1 = 17 |
| SLB | 16 + 1 = 17 |

### Node Coverage

| Test | category_id | title | description | latitude | longitude | photos | is_anonymous | Output | Node coverage | Fixture |
| :- | :- | :- | :- | :- | :- | :- | :- | :- | :- | :- |
| N1 | "str_category" | "title" | "description" | 10.0 | 10.0 | [FileStorage, FileStorage, FileStorage] | False | ValueError | 1, 2, 3, 5 | // |
| N2 | None | "title" | "description" | 10.0 | 10.0 | [FileStorage, FileStorage, FileStorage] | False | ValidationError | 6 | // |
| N3 | 1 | "title" | "description" | 10.0 | 10.0 | [FileStorage, FileStorage, FileStorage] | False | Report | 7, 9, 11, 13, 15, 17, 18, 19, 20, 21, 22, 24, 26, 27, 28, 29, 30, 31, 32 | Category with id 1 |
| N4 | 1 | None | None | 10.0 | 10.0 | [FileStorage, FileStorage, FileStorage] | False | ValidationError | 12 | Category with id 1 |
| N5 | 1 | "title" | "description" | None | None | [FileStorage, FileStorage, FileStorage] | False | ValidationError | 14 | Category with id 1 |
| N6 | 1 | "title" | "description" | "str_latitude" | "str_longitude" | [FileStorage, FileStorage, FileStorage] | False | ValueError | 16 | Category with id 1 |
| N7 | 1 | "title" | "description" | 10.0 | 10.0 | [] | False | ValidationError | 23 | Category with id 1 |
| N8 | 1 | "title" | "description" | 10.0 | 10.0 | [FileStorage, FileStorage, FileStorage, FileStorage] | False | ValidationError | 25 | Category with id 1 |

### Edge Coverage

| Test | category_id | title | description | latitude | longitude | photos | is_anonymous | Output | Fixture |
| :- | :- | :- | :- | :- | :- | :- | :- | :- | :- |
| E1 | "str_category" | "title" | "description" | 10.0 | 10.0 | [FileStorage, FileStorage, FileStorage] | False | ValueError | // |
| E2 | None | "title" | "description" | 10.0 | 10.0 | [FileStorage, FileStorage, FileStorage] | False | ValidationError | // |
| E3 | 1 | "title" | "description" | 10.0 | 10.0 | [FileStorage, FileStorage, FileStorage] | False | Report | Category(id: 1) |
| E4 | 1 | None | None | 10.0 | 10.0 | [FileStorage, FileStorage, FileStorage] | False | ValidationError | Category(id: 1) |
| E5 | 1 | "title" | "description" | None | None | [FileStorage, FileStorage, FileStorage] | False | ValidationError | Category(id: 1) |
| E6 | 1 | "title" | "description" | "str_latitude" | "str_longitude" | [FileStorage, FileStorage, FileStorage] | False | ValueError | Category(id: 1) |
| E7 | 1 | "title" | "description" | 10.0 | 10.0 | [FileStorage, FileStorage, None] | False | Report | Category(id: 1) |
| E8 | 1 | "title" | "description" | 10.0 | 10.0 | [] | False | ValidationError | Category(id: 1) |
| E9 | 1 | "title" | "description" | 10.0 | 10.0 | [FileStorage, FileStorage, FileStorage, FileStorage] | False | ValidationError | Category(id: 1) |

### Condition Coverage

| Condition | T requires | F requires |
| :- | :- | :- |
| C1 | category_id != None | category_id == None |
| C2 | int(category_id) fails | int(category_id) succeeds |
| C3 | resolved_category_id != None  | resolved_category_id == None |
| C4A | category == None  | category != None |
| C4B | !category.is_active | category.is_active |
| C5A | title == None | title != None |
| C5B | description == None | description != None |
| C6A | latitude == None | latitude != None |
| C6B | longitude == None | longitude != None |
| C7A | float(latitude) fails | float(latitude) succeeds |
| C7B | float(longitude) fails | float(longitude) succeeds |
| C8 | i < len(photos) | i >= len(photos) |
| C9A | photos[i] != None and photos[i].filename != None | photos[i] == None |
| C9B | photos[i] != None and photos[i].filename != None | photos[i] != None and photos[i].filename != None |
| C10 | len(valid_photos) == 0 | len(valid_photos) > 0 |
| C11 | len(valid_photos) > 3 | len(valid_photos) <= 3 |
| C12 | i < len(valid_photos) | i >= len(valid_photos) |


| Test | category_id | title | description | latitude | longitude | photos | is_anonymous | Outcome | Conditions witnessed | Fixture |
| :- | :- | :- | :- | :- | :- | :- | :- | :- | :- | :- |
| T1 | 1 | "title" | "description" | 10.0 | 10.0 | [FileStorage(filename: None), FileStorage, None] | // | Report | C1 = T, C2 = F, C3 = T, C4A = F, C4B = F, C5A = F, C5B = F, C6A = F, C6B = F, C7A = F, C7B = F, C8 = T, C8 = F, C9A = T, C9A = F, C9B = T, C9B = F, C10 = F, C11 = F, C12 = T, C12 = F | Category(id: 1, is_active: True) |
| T2 | None | "title" | "description" | 10.0 | 10.0 | [FileStorage(filename: None), FileStorage, None] | // | Report | C1 = F, C3 = F | // |
| T3 | "str_category" | "title" | "description" | 10.0 | 10.0 | [FileStorage(filename: None), FileStorage, None] | // | Report | C2 = T | // |
| T4 | 1 | "title" | "description" | 10.0 | 10.0 | [FileStorage(filename: None), FileStorage, None] | // | Report | C4A = T | // |
| T5 | 1 | "title" | "description" | 10.0 | 10.0 | [FileStorage(filename: None), FileStorage, None] | // | Report | C4B = T | Category(id: 1, is_active: False) |
| T6 | 1 | None | "description" | 10.0 | 10.0 | [FileStorage(filename: None), FileStorage, None] | // | Report | C4B = T | Category(id: 1, is_active: True) |
| T7 | 1 | "title" | None | 10.0 | 10.0 | [FileStorage(filename: None), FileStorage, None] | // | Report | C4B = T | Category(id: 1, is_active: True) |
| T8 | 1 | "title" | "description" | None | 10.0 | [FileStorage(filename: None), FileStorage, None] | // | Report | C6A = T | Category(id: 1, is_active: True) |
| T9 | 1 | "title" | "description" | 10.0 | None | [FileStorage(filename: None), FileStorage, None] | // | Report | C6B = T | Category(id: 1, is_active: True) |
| T10 | 1 | "title" | "description" | "str_latitude" | 10.0 | [FileStorage(filename: None), FileStorage, None] | // | Report | C7A = T | Category(id: 1, is_active: True) |
| T11 | 1 | "title" | "description" | 10.0 | "str_longitude" | [FileStorage(filename: None), FileStorage, None] | // | Report | C7B = T | Category(id: 1, is_active: True) |
| T12 | 1 | "title" | "description" | 10.0 | 10.0 | [] | // | Report | C10 = T | Category(id: 1, is_active: True) |
| T13 | 1 | "title" | "description" | 10.0 | 10.0 | [FileStorage, FileStorage, FileStorage, FileStorage] | // | Report | C11 = T | Category(id: 1, is_active: True) |

### Loop Coverage

| Test | category_id | title | description | latitude | longitude | photos | is_anonymous | Iterations |
| :- | :- | :- | :- | :- | :- | :- | :- | :- |
| L1 | // | // | // | // | // | // | [] | // | 0 |
| L2 | // | // | // | // | // | // | [FileStorage(filename: str)] | // | 1 |
| L3 | // | // | // | // | // | // | [FileStorage(filename: None)] | // | 1 |
| L4 | // | // | // | // | // | // | [FileStorage(filename: str), FileStorage(filename: str)] | // | 2 |
| L5 | // | // | // | // | // | // | [FileStorage(filename: None), FileStorage(filename: None)] | // | 2 |
| L6 | // | // | // | // | // | // | [FileStorage(filename: str), FileStorage(filename: str), FileStorage(filename: str)] | // | 3 |

### Path Coverage

| Test | category_id | title | description | latitude | longitude | photos | is_anonymous | Path | Fixture |
| :- | :- | :- | :- | :- | :- | :- | :- | :- | :- |
| P1 | "str_category" | "title" | "description" | 10.0 | 10.0 | [FileStorage, FileStorage, FileStorage] | // | 1, 2, 3, 5 | // |
| P2 | None | "title" | "description" | 10.0 | 10.0 | [FileStorage, FileStorage, FileStorage] | // | 1, 2, 4, 6, 8, 9, 10 | // |
| P3 | 1 | "title" | "description" | 10.0 | 10.0 | [FileStorage, FileStorage, FileStorage] | // | 1, 2, 3, 6, 7, 9, 10 | // |
| P4 | 1 | None | None | 10.0 | 10.0 | [FileStorage, FileStorage, FileStorage] | // | 1, 2, 3, 6, 7, 9, 11, 12 | Category(id: 1) |
| P5 | 1 | "title" | "description" | None | None | [FileStorage, FileStorage, FileStorage] | // | 1, 2, 3, 6, 7, 9, 11, 13, 14 | Category(id: 1) |
| P6 | 1 | "title" | "description" | "str_latitude" | "str_longitude" | [FileStorage, FileStorage, FileStorage] | // | 1, 2, 3, 6, 7, 9, 11, 13, 15, 16 | Category(id: 1) |
| P7 | 1 | "title" | "description" | 10.0 | 10.0 | [] | // | 1, 2, 3, 6, 7, 9, 11, 13, 15, 17, 18, 22, 23 | Category(id: 1) |
| P8 | 1 | "title" | "description" | 10.0 | 10.0 | [FileStorage, FileStorage, FileStorage, FileStorage] | // | 1, 2, 3, 6, 7, 9, 11, 13, 15, 17, 18, 22, 24, 25 | Category(id: 1) |
| P9 | 1 | "title" | "description" | 10.0 | 10.0 | [FileStorage, FileStorage, FileStorage] | // | 1, 2, 3, 6, 7, 9, 11, 13, 15, 17, 18, 22, 24, 26, 27, 28, 30, 32 | Category(id: 1) |

### Minimal Suite Test

| Criterio | Min Test |
| :--- | :--- |
| Node | 8 |
| Edge | 9 |
| Condition | 13 |
| Path | ∞ (approssimato con 9 test) |
| Loop | 3 (0, 1, 2+) |
| Cumulativo | 13 |

- La suite minima cumulativa è guidata dalla Condition Coverage, che presenta il requisito che richiede il maggior numero di test per essere interamente testato.


## 2 `MessagingService._resolve_recipient`

### Control Flow Graph

![_resolve_recipient](../../data/img/Control_Flow_Graph_2.png)

### Atomic Conditions

| Condition ID | Description |
| :--- | :--- |
| C1 | `sender.role in {Role.ADMIN, Role.OPERATOR}` |
| C2 | `i < len(messages)` (ciclo 1) |
| C3 | `message.sender` (is not None) |
| C4 | `message.sender.role in {Role.ADMIN, Role.OPERATOR}` |
| C5 | `i < len(report.status_history)` (ciclo 2) |
| C6 | `status_event.changed_by` (is not None) |
| C7 | `status_event.changed_by.role in {Role.ADMIN, Role.OPERATOR}` |

### Structural Lower Bound

| Metrica | Valore |
| :--- | :--- |
| Nodi Decisionali | 7 |
| Complessità Ciclomatica (CC) | 7 + 1 = 8 |
| SLB | 8 |

### Node Coverage

| Test | Return raggiunti | Note |
| :--- | :--- | :--- |
|T1|`return report.reporter`| Uscita immediata. |
|T2|`return message.sender`| Entra nel primo ciclo, salta il primo elemento (USER), effettua il return sul secondo (ADMIN). |
|T3|`return status_event.changed_by`| Salta il primo ciclo. Entra nel secondo, effettua il return sul secondo elemento (ADMIN). |
|T4|`return None`| Itera entrambi i cicli con entità `None`, non trova corrispondenze, raggiunge il return finale. |

### Edge Coverage

| Decision Node | True Branch | False Branch |
| :--- | :--- | :--- |
| C1 (entry if) | T1 | T2, T3, T4 |
| C2 (loop 1) | T2, T4 | T3, T4 (uscita dal ciclo) |
| C3 + C4 (if msg...) | T2 (seconda iterazione) | T4 (copre C3=F), T2 (prima iterazione copre C4=F) |
| C5 (loop 2) | T3, T4 | T2 (non lo raggiunge), T4 (uscita dal ciclo) |
| C6 + C7 (if status...) | T3 (seconda iterazione) | T4 (copre C6=F), T3 (prima iterazione copre C7=F) |

4 test sufficenti

### Condition Coverage

Ogni $C_{i}$ assume sia T che F attraverso i 4 test sopra indicati della Node Coverage. Il minimo è ancora 4, perché le uscite anticipate (come C1=T o i return all'interno dei cicli) interrompono immediatamente l'esecuzione del metodo. Non potendo coprire più di un esito finale per singola esecuzione, ognuno richiede un test separato, mantenendo il limite inferiore a 4.


### Loop Coverage

#### 3 test (0, 1, 2+)

| Test | Input | Iterazioni | Note |
| :--- | :--- | :--- | :--- |
|L0| `messages = []`, `status_history = []` | 0 | Entrambi i cicli saltati immediatamente|
|L1| `messages = [msg(ADMIN)]`, `status_history = [event(ADMIN)]` | 1 | Il corpo del ciclo viene eseguito esattamente una volta. |
|L2| `messages = [msg(A), msg(U)]` | 2 | Due iterazioni, interazione con molteplici elementi della lista (coperto dal test T2 e T3 precedenti). |

### Path Coverage

**Infinito (approssimato)**

Poiché la funzione contiene due cicli `for` (`messages` e `status_history`) i cui limiti dipendono dall'input, il numero di cammini distinti è potenzialmente infinito. Seguendo il principio di equivalenza comportamentale, approssimiamo il set infinito selezionando i percorsi che producono traiettorie qualitativamente differenti verso i quattro punti di uscita:

| Path ID | Path Description | Risultato Finale |
| :--- | :--- | :--- |
| P1 | Uscita immediata tramite il primo `if` (mittente ADMIN o OPERATOR). | `report.reporter` |
| P2 | Mittente USER; il primo ciclo trova un destinatario e termina. | `message.sender` |
| P3 | Mittente USER; il primo ciclo non trova nulla, il secondo ciclo trova un destinatario. | `status_event.changed_by` |
| P4 | Mittente USER; entrambi i cicli vengono completati senza trovare corrispondenze. | `None` |

Questa selezione, combinata con il test dei cicli nei regimi 0, 1 e 2+ iterazioni, costituisce una solida approssimazione della path coverage.

### Minimal Suite Test

La suite minimale cumulativa è l'insieme più piccolo di test che soddisfa simultaneamente tutti i criteri applicabili. Per questa funzione, sono necessari **4 test**.

| Test | Input (Scenario) | Iterazioni Loop (1 / 2) | Esito Finale (Return) |
| :--- | :--- | :--- | :--- |
| T1 | `sender.role = ADMIN` | 0 / 0 | `report.reporter` |
| T2 | `sender.role = USER`, `messages = [msg(OPERATOR), msg(USER)]` | 2+ / 0 | `message.sender` |
| T3 | `sender.role = USER`, `messages = []`, `status_history = [event(ADMIN)]` | 0 / 1 | `status_event.changed_by` |
| T4 | `sender.role = USER`, `messages = [msg(USER)]`, `status_history = [event(USER)]` | 1 / 1 | `None` |

**Note sulla copertura:**
* **Node/Edge/Path**: I 4 test visitano ogni nodo e arco del CFG, coprendo tutti i punti di uscita mutuamente esclusivi.
* **Condition**: Tutti i rami delle condizioni atomiche sono esercitati (inclusi i casi di short-circuit e le diverse valutazioni dei ruoli ADMIN/USER/OPERATOR).
* **Loop**: Vengono testati i tre regimi (0, 1, 2+) per entrambi i cicli presenti nella funzione.

| Criterio | Min Test |
| :--- | :--- |
| Node | 4 |
| Edge | 4 |
| Condition | 4 |
| Path | ∞ (approssimato con 4 test) |
| Loop | 3 (0, 1, 2+) |

## 3 `NotificationService.notify_status_change`

### Control Flow Graph

- ![cfg-f3](../../data/img/wb-cfg/wb-f3.jpg)

### Atomic Conditions
| Condition ID | Description |
| :--- | :--- |
| C1 | `i < len(recipients)` |
| C2 | `recipient is None` |
| C3 | `recipient.id in seen` |

### Structural Lower Bound
DECISIONS:
- Ho dei recipient in recipients?
- recipient is none OR recipient is seen?

Sono necessari almeno 4 test per attraversare i principali cammini indipendenti del CFG.

| Metrica | Valore |
| :--- | :--- |
| Nodi Decisionali | 3 |
| Complessità Ciclomatica (CC) | 3 + 1 = 4 |
| SLB | 3 + 1 = 4 |

### Node Coverage

I seguenti test raggiungono il coverage massimo:

| Test | Covered nodes                                           | Note                                             |
| :--- |:--------------------------------------------------------|:-------------------------------------------------|
| T1 | 1: Entry, 2: initialization, 3: loop false, 9: exit     | Empty recipient list                             |
| T2 | 5: Continue branch   (recipient none or recipient seen) | Covers skipped recipient                         |
| T3 | 6: saving as seen, 7: create notification               | Covers valid recipient and notification creation |

### Edge Coverage
Per ottenere un Edge Coverage massima in questa funzione, i test devono comprendere:

- ingresso nel loop (`i < len(recipients)` = True)
- loop saltato (`i < len(recipients)` = False)
- `if` condition True → continue branch
- `if` condition False → branch notification
- arco di loop-back (`i++ → loop condition`)

| Test | Covered edges | Note |
| :--- | :--- | :--- |
| T1 | loop False | Empty list |
| T2 | loop True → condizione True → continue | `recipient = None` |
| T3 | loop True → condizione False → notification | recipient valido |
| T4 | duplicate recipient → `id in seen=True` | True branch alternativo |

### Condition Coverage
Per ottenere il massimo della condition coverage, è necessario che tutte le condizioni atomiche siano verificate come `true` e `false` almeno una volta.

| Condition | True | False |
| :--- | :--- | :--- |
| C1 | loop entered | loop terminated |
| C2 | recipient is None | valid recipient |
| C3 | duplicate recipient | unseen recipient |

Per soddisfarle tutte è necessario eseguire questi test:
| Test | C1 | C2 | C3 |
| :--- | :--- | :--- | :--- |
| T1 `[]` | F | — | — |
| T2 `[None]` | T | T | — |
| T3 `[user1]` | T | F | F |
| T4 `[user1,user1]` | T | F | T |

### Loop Coverage

Ogni loop dovrebbe essere eseguito:

- 0 times
- 1 time
- 2+ times

| Test | Input | Iterations | Purpose |
| :--- | :--- | :--- | :--- |
| T1 | `[]` | 0 | Loop skipped |
| T3 | `[user1]` | 1 | Single iteration |
| T5 | `[user1, user2]` | 2+ | Multiple loop iterations |

Eseguendo questi test è possibile osservare il comportamento del loop in ogni scenario.

### Path Coverage

| Path ID | Path Description | Covered By |
| :--- | :--- |:-----------|
| P1 | Entry → initialization → loop condition = False → Exit | T1         |
| P2 | Entry → loop entered → `recipient is None` → continue → loop exit | T2         |
| P3 | Entry → loop entered → valid recipient → `seen.add()` → `create_notification()` → loop exit | T3         |
| P4 | Entry → loop entered → duplicate recipient (`recipient.id in seen`) → continue → loop exit | T4         |
| P5 | Entry → loop entered multiple times → multiple valid recipients → repeated notification creation → exit | T5         |

#### Path Descriptions

##### P1 — Recipient vuoto
Entry → seen=set() → i < len(recipients)=False → Exit
##### P2 — Recipient nullo
Entry → loop=True → recipient is None=True → continue → loop=False → Exit
##### P3 — Un solo elemento nel recipient
Entry → loop=True → condition=False → seen.add() → create_notification() → loop=False → Exit
##### P4 — Recipient duplicato
Entry → loop=True → recipient.id in seen=True → continue → loop=False → Exit
##### P5 — Più recipient validi
Entry → loop=True → valid recipient → notification → loop=True → valid recipient → notification → Exit

### Minimal Suite Test

| Criterio | Min Tests | Test utilizzati |
| :--- | :--- | :--- |
| Node | 3 | T1, T2, T3 |
| Edge | 4 | T1, T2, T3, T4 |
| Condition | 4 | T1, T2, T3, T4 |
| Path | ∞ | Approssimata tramite bounded path coverage |
| Loop | 3 | T1, T3, T5 |

### Suite di test selezionata

| Test ID | Input (`recipients`) | Risultato Atteso |
| :--- | :--- | :--- |
| T1 | `[]` | Nessuna notifica creata |
| T2 | `[None]` | Nessuna notifica creata |
| T3 | `[user1]` | Una notifica creata |
| T4 | `[user1, user1]` | Una sola notifica creata (duplicato ignorato) |
| T5 | `[user1, user2]` | Due notifiche create |

## 4 `NotificationService.count_unread_message_notifications_by_report`

### Control Flow Graph

- ![Control Flow Graph](../../data/img/function4cf.png)

### Atomic Conditions
| Condition ID | Description |
| :--- | :--- |
| C1 | `i < len(notifications)` |
| C2 | `notifications[i].report_id is None`

### Structural Lower Bound
Nel control flow graph ci sono 2 decision nodes:
- loop condition: i<len(notifications)
- if condition: notifications[i].report_id is None

| Metrica | Valore |
| :--- | :--- |
| Nodi Decisionali | 2 |
| Complessità Ciclomatica (CC) | 2 + 1 = 3 |
| SLB | 3 |

### Node Coverage
| Test | user_id | Fixture | Output| Reached Nodes |
|:-----------:|:-----------|:-----------|:-----------|:-----------|
| N1 | 1 | [] | {} | 1, 2, 3, 4, 6 |
| N2 | 1 | [Notification(report_id: None)] | {} | 1, 2, 3, 4, 5, 7, 9, 4, 6 |
| N3 | 1 | [Notification(report_id: 1)] | {1: 1} |1, 2, 3, 4, 5, 8, 9, 4, 6 |

### Edge Coverage

Servono sempre 3 tests come nel Node Coverage:
| Test | user_id | Fixture | Output|
|:-----------:|:-----------|:-----------|:-----------|
| N1 | 1 | [] | {} | 1, 2, 3, 4, 6 |
| N2 | 1 | [Notification(report_id: None)] | {} | 
| N3 | 1 | [Notification(report_id: 1)] | {1: 1} |

### Condition Coverage

| Condition | T requires | F requires |
|:-----------:|:-----------|:-----------|
| C1 | notifications not empty | notifications = [] or exit loop |
| C2 | report_id is None | report_id is not None | 

| Test | user_id | Fixture | Outcome | Conditions witnessed|
|:-----------:|:-----------|:-----------|:-----------|:-----------|
| T1 | 1 | [] | {} | C1 = F |
| T2 | 1 | [Notification(report_id: None)] | {} | C1 = T, C2 = T |
| T3 | 1 | [Notification(report_id: 1)] | {1: 1} | C1 = T, C2 = F |

Servono sempre 3 tests.

### Path Coverage

Il numero di iterazioni non si può sapere a priori (len(notifications)). Ad ogni iterazione il body ha 2 branches, quindi con n iterazioni ci sono 2ⁿ paths distinti(tende ad infinito). 
Pertanto, si fa un'approssimazione. Si raccoglie un subset rappresentativo basato sul behavioural-equivalence
principle: due percorsi sono equivalenti se producono la stessa evoluzione dello stato rilevante per l’oracolo (in questo caso: counts). Per questo conviene testare il ciclo con 0, 1 e 2+ iterazioni. 
I tre test di loop coverage riportati di seguito sono considerati una buona approssimazione della path coverage per questa funzione. 

| Scenario | Descrizione Comportamento | Approssimazione |
| :--- | :--- | :--- |
| 0 Iterazioni | Lo stato iniziale rimane invariato. | Bounded testing. |
| 1 Iterazione | Prima transizione. | Subset rappresentativo (behavioural-equivalence). |
| 2+ Iterazioni | Interazione tra transizioni consecutive (rami misti utili per errori off-by-one). | I 3 test di Loop Coverage approssimano gli $2^n$ paths infiniti. |

### Loop Coverage

| Test | user_id | Fixture | Iterations | Notes |
|:---:|:---|:-----------|:--|:-------------------------------|
| L0 | 1 | [] | 0 | esce subito e ritorna counts = {} |
| L1 | 1 | [Notification(report_id: 1)] | 1 | entra nel ciclo for, esegue il body una volta, branch C2=F (o usa [Notification(report_id: None)] per C2=T) |
| L2+ | 1 | [Notification(report_id: 1), Notification(report_id: None)]| 2 | 2 iterazioni e entrambi i branches vengono eseguiti |

### Minimal Suite Test
| Criterion | Min Tests |
|:---------:|:---------|
| Node | 3 |
| Edge | 3 |
| Condition | 3 |
| Path | ∞ (approssimata a 3 test cases nel loop-coverage) |
| Loop | 3 |

## 5 `UserService.update_user`

### Control Flow Graph

![](../../data/img/wb-cfg-05.png)

### Atomic Conditions
| Condition | Description |
| --------- | ----------- |
| C1 | if username && username != user.username && self.user_repository.get_by_username(username) |
| C2 | if email && email != user.email && self.user_repository.get_by_email(email) |
| C3 | i < len(field) |
| C4 | if payload.get("field") is not None
| C5 | if isinstance(value, str)
| C6 | if payload.get("role") != None |
| C7 | if payload.get("role") != None |
| C8 | if ("category_id" in payload || payload.get("role")) != None |
| C9 | if category |
| C10 | if payload.get("is_active") != None |
| C11 | if payload.get("email_notifications_enabled") != None |

### Structural Lower Bound

| Metrica | Dettaglio / Valore |
| :--- | :--- |
| Nodi Decisionali | 16 |
| Complessità Ciclomatica (CC) | 16 + 1 = 17 |
| SLB | 17 |


### Node Coverage
- Questi 4 casi di test coprono tutti i nodi del CFG, raggiungendo così il 100% di Node Coverage.

| Node ID | Covered Nodes | Description | Expected Result |
| ------- | ------------- | ----------- | --------------- |
| NC1 | N1, N2, N3 | se lo username scelto è già usato da un altro utente, viene sollevata un'eccezione | raise Validation Error |
| NC2 | N1, N2, N4, N5 | se l'email scelto è già usato da un altro utente, viene sollevata un'eccezione | raise Validation Error |
| NC3 | N1, N2, N4, N6, N7, N8 (o N12), N9, N10, N12, N6, N13, N14, N16, N17, N18, N19, N20, N21, N23, N24, N25, N26, N27, N28 | lo username e la mail sono validi, così come role, category, is_active, email_notifications_enabled (caso completo) | return User |
| NC4 | N1, N2, N4, N6, N7, N8 (o N12), N9, N11, N12, N6, N13, N15, N16, N18, N20, N22, N23, N25, N27, N28 | lo username e la mail sono validi, ma non role, category, is_active, email_notifications_enabled | return User |


### Edge Coverage
-  Gli stessi 4 casi di test che coprono tutti i nodi del Control Flow Graph, coprono anche tutti gli edge, raggiungendo così il 100% di Edge Coverage.


### Condition Coverage
- Qui sotto riportata la Condition Coverage nel caso semplice, considerando le istruzioni condizionali come blocchi monolitici senza espanderli nel caso in cui siano presenti più condizioni all'interno di un'istruzione condizionale.
- Nonostante abbia deciso di espandere le istruzioni condizionali con più condizioni in più condizioni atomiche, è comunque possibile raggiungere il 100% di Condition Coverage con i 4 casi di test già individuati, infatti in ogni caso di test copriamo sia il ramo true che il ramo false di ogni condizione, raggiungendo così il 100% di Condition Coverage.

| Condition ID | Description | Case True | Case False |
| --------- | ----------- | --------- | ---------- |
| C1 | if username && username != user.username && self.user_repository.get_by_username(username) | username già usato da un altro utente, solleva l'eccezione | username non usato da nessun altro utente, procede con l'aggiornamento |
| C2 | if email && email != user.email && self.user_repository.get_by_email(email) | email già usata da un altro utente, solleva l'eccezione | email non usata da nessun altro utente, procede con l'aggiornamento |
| C3 | i < len(field) | Continuo a iterare sui campi, controllo il successivo | Ho iterato su tutti i campi, esco dal ciclo |
| C4 | if payload.get("field") is not None | Il campo è presente nel payload, procedo con l'aggiornamento | Il campo non è presente nel payload, salto l'aggiornamento di questo campo e procedo con il successivo |
| C5 | if isinstance(value, str) | il payload del campo è una stringa, chiamo setattr(user, field, value.strip()) per eliminare gli spazi ai bordi | il payload del campo non è una stringa, chiamo setattr(user, field, value)|
| C6 | if payload.get("role") != None | il campo role si trova nel payload, prendo il valore del payload e lo metto in next_role | il campo role non si trova nel payload, prendo il valore presente in user.role e lo metto in next_role |
| C7 | if payload.get("role") != None | il campo role si trova nel payload e procedo con l'aggiornamento | il campo role non si trova nel payload, salto l'aggiornamento di questo campo e procedo con il successivo |
| C8 | if ("category_id" in payload or payload.get("role")) != None | il campo category_id o role si trova nel payload, prendo il valore del payload e lo metto in next_category | il campo category_id e role non si trovano nel payload, salto l'istruzione e procedo con la successiva |
| C9 | if category | la categoria esiste, procedo con l'aggiornamento di user.category_id con category\.id | la categoria non esiste, aggiorno user.category_id a None |
| C10 | if payload.get("is_active") != None | il campo is_active si trova nel payload, aggiorno user.is_active con il valore del payload | il campo is_active non si trova nel payload, salto l'istruzione e procedo con la successiva |
| C11 | if payload.get("email_notifications_enabled") != None | il campo email_notification_enabled si trova nel payload, abilito le notifiche via email | il campo email_notification_enabled non si trova nel payload, salto l'istruzione e procedo con il commit


### Loop Coverage
- Normalmente, per raggiungere il 100% di Loop Coverage, è necessario testare i loop con 0 iterazioni, 1 iterazione e più di 1 iterazione. Nel caso di `UserService.update_user`, abbiamo questa esatta situazione, infatti nel caso in cui si abbiano 0 iterazioni avremo un payload senza campi da aggiornare e passeremo dal ramo false che collega il nodo N7 con il nodo N12, nel caso in cui si abbia 1 iterazione avremo un payload con un solo campo da aggiornare e passeremo dal ramo true che collega N7 con N8, dove poi controlleremo se il campo è una stringa o no, e infine nel caso in cui si abbiano più di 1 iterazione avremo un payload con piu campi da aggiornare e passeremo piu volte dal ramo true che collega N7 con N8, dove poi controlleremo se i campi sono stringhe o no.
- Quindi questi 3 casi coprono tutte le possibili iterazioni del ciclo, raggiungendo così il 100% di Loop Coverage.
- Qui sotto riportata per semplicità la tabella di Loop Coverage per i casi 0, 1, 2+ iterazioni, con i test che li coprono:

| Step | Test | Description | Expected Result |
| ------- | ---- | ----------- | --------------- |
| 1 | test_update_user_loop_zero_updates_without_loop_fields | 0 iterazioni, payload senza campi del loop (`username`, `first_name`, `last_name`, `email`) | entrata nel ramo false e aggiornamento ciclo finché non esco dal loop e continuo il programma per aggiornare username e email |
| 2 | test_update_user_loop_one_update_strips_string | 1 iterazione, payload con un solo campo del loop | entro nel ramo true e controllo se è stringa o no, poi aggiorno il ciclo finché non esco dal loop e continuo il programma per aggiornare username e email |
| 3 | test_update_user_nc3_full_valid_update | 2+ iterazioni, payload con più campi del loop | entro più volte nel ramo true e controllo se i campi sono stringhe o no, poi aggiorno il ciclo finché non esco dal loop e continuo il programma per aggiornare username e email |


### Path Coverage
- Differentemente da come capita di solito, avendo valori fissi per i campi da aggiornare, sarebbe calcolabile anche il 100% di path coverage, infatti 4 campi da aggiornare avremo 2^4 = 16 possibili combinazioni di campi da aggiornare, ed è quindi possibile avere tutte le combinazioni in un numero finito di casi di test. Tuttavia, per mantenere un approccio più standard, abbiamo deciso di mantenere l'approssimazione standard fatta dai 3 test del Loop Coverage, coprendo difatti il caso di 0, 1, 2+ iterazioni, che ci permette di coprire tutte le combinazioni di campi da aggiornare in modo più efficiente.
- Quindi, la path coverage, in questo caso, è calcolabile e limitata, ma la combinazione dei test sopra riportati garantisce già una copertura esaustiva dei principali percorsi di esecuzione.

| Modalità | Spiegazione | Approssimazione |
| :--- | :--- | :--- |
| Esaustiva | Essendo i campi da aggiornare 4, ci sono $2^4 = 16$ combinazioni totali, testabili con 16 esecuzioni. | Calcolabile e limitata. |
| Approssimata | Per efficienza si applica lo standard dei 3 test del Loop Coverage (0, 1, 2+ iterazioni). | Copertura esaustiva dei principali percorsi raggiunta tramite Loop Coverage. |

### Minimal Suite Test
| Criteria | Min test |
| -------- | -------- |
| Node        | 4 |
| Edge        | 4 |
| Condition   | 4 |
| Path        | finita (16 combinazioni), approssimata da 3 della Loop Coverage |
| Loop        | 3 (0, 1, 2+ iterazioni) |
| Cumulativo  | 4 |

- Per il cumulativo abbiamo scelto di prendere i 4 test case di Node Coverage, in quanto coprono interamente sia gli edge che i condition coverage. Inoltre pur avendo la Path Coverage calcolabile, in quanto abbiamo un numero finito di combinazioni di campi da aggiornare, abbiamo deciso di mantenere l'approssimazione standard fatta dai 3 test del Loop Coverage, coprendo difatti il caso di 0, 1, 2+ iterazioni.
- Quindi con questi 4 test raggiungeremmo un cumulativo del 100% per Node, Edge, Condition, Loop e un'ottima approssimazione per la Path Coverage.