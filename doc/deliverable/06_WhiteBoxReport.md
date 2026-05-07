## 1 `ReportService.create_report`

### Control Flow Graph

![](../../data/img/wb-cf-01.png)

### Atomic Conditions

- C1: `category_id is not None`
- C2: `int(category_id)`
- C3: `resolved_category_id is not None`
- C4: `not category or not category.is_active`
- C5: `not title or not description`
- C6: `latitude is None or longitude is None`
- C7: `float(latitude) and float(longitude)`
- C8: `len(photos) > 0`
- C9: `photos[i] is not None and photos[i].filename is not None`
- C10: `len(valid_photos) == 0`
- C11: `len(valid_photos) > 3`
- C12: `len(valid_photos) > 0`

### Structural Lower Bound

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

## 2 `MessagingService._resolve_recipient`

### Control Flow Graph

![_resolve_recipient](../../data/img/Control_Flow_Graph_2.png)

### Atomic Conditions

- C1: `sender.role in {Role.ADMIN, Role.OPERATOR}`
- C2: `i < len(messages)` (ciclo 1)
- C3: `message.sender` (is not None)
- C4: `message.sender.role in {Role.ADMIN, Role.OPERATOR}`
- C5: `i < len(report.status_history)` (ciclo 2)
- C6: `status_event.changed_by` (is not None)
- C7: `status_event.changed_by.role in {Role.ADMIN, Role.OPERATOR}`

### Structural Lower Bound

La funzione produce 4 risultati mutuamente esclusivi (report.reporter, message.sender, status_event.changed_by, None). Ogni esecuzione di test restituisce esattamente uno di questi, quindi qualsiasi criterio che richieda di visitare ogni return finale impone $\ge 4$ test. Questo è il limite inferiore dominante per il node, edge e condition coverage
### Node Coverage

| Test | Return raggiunti | Note |
| :--- | :--- | :--- |
|T1|`return report.reporter`| Uscita immediata. |
|T2|`return message.sender`| Entra nel primo ciclo, salta il primo elemento (USER), effettua il return sul secondo (ADMIN). |
|T3|`return status_event.changed_by`| Salta il primo ciclo. Entra nel secondo, effettua il return sul secondo elemento (ADMIN). |
|T4|`return None`| Itera entrambi i cicli con entità `None`, non trova corrispondenze, raggiunge il return finale. |

### Edge Coverage

I test attraversano tutti i rami True/False di ogni nodo decisionale:C1 (entry if): T (T1), F (T2, T3, T4), C2 (loop 1): T (T2, T4), F (T3, T4 uscita dal ciclo), C3 + C4 (if msg...): T (T2 seconda iterazione), F (T4 copre C3=F; T2 prima iterazione copre C4=F),C5 (loop 2): T (T3, T4), F (T2 non lo raggiunge; T4 uscita dal ciclo), C6 + C7 (if status...): T (T3 seconda iterazione), F (T4 copre C6=F; T3 prima iterazione copre C7=F)

4 test sufficenti

### Condition Coverage

Ogni $C_{i}$ assume sia T che F attraverso i 4 test sopra indicati. Il minimo è ancora 4, perché le uscite anticipate (come C1=T o i return all'interno dei cicli) interrompono immediatamente l'esecuzione del metodo. Non potendo coprire più di un esito finale per singola esecuzione, ognuno richiede un test separato, mantenendo il limite inferiore a 4.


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

* **P1**: Uscita immediata tramite il primo `if` (mittente ADMIN o OPERATOR).
* **P2**: Mittente USER; il primo ciclo trova un destinatario tra i messaggi e termina con `return message.sender`.
* **P3**: Mittente USER; il primo ciclo non trova nulla, il secondo ciclo trova un destinatario nella cronologia stati e termina con `return status_event.changed_by`.
* **P4**: Mittente USER; entrambi i cicli vengono completati senza trovare corrispondenze, raggiungendo il `return None` finale.

Questa selezione, combinata con il test dei cicli nei regimi 0, 1 e 2+ iterazioni, costituisce una solida approssimazione della path coverage.

### Minimal Suite Test

La suite minimale cumulativa è l'insieme più piccolo di test che soddisfa simultaneamente tutti i criteri applicabili. Per questa funzione, sono necessari **4 test**.

| Test | Input (Scenario) | Iterazioni Loop (1 / 2) | Esito Finale (Return) |
| :--- | :--- | :--- | :--- |
| **T1** | `sender.role = ADMIN` | 0 / 0 | `report.reporter` |
| **T2** | `sender.role = USER`, `messages = [msg(OPERATOR), msg(USER)]` | 2+ / 0 | `message.sender` |
| **T3** | `sender.role = USER`, `messages = []`, `status_history = [event(ADMIN)]` | 0 / 1 | `status_event.changed_by` |
| **T4** | `sender.role = USER`, `messages = [msg(USER)]`, `status_history = [event(USER)]` | 1 / 1 | `None` |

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
`C1`: i < len(recipients)
`C2`: recipient is None
`C3`: recipient.id in seen

### Structural Lower Bound
DECISIONS:
- recipient in recipients?
- recipient is none OR recipient is seen?

number of decisions = 2
SLB = 2 + 1 = 3

Sono necessari almeno 3 test per attraversare i principali cammini indipendenti del CFG.

### Node Coverage

I seguenti test raggiungono il coverage massimo:

| Test | Covered nodes                                           | Note                                             |
| :--- |:--------------------------------------------------------|:-------------------------------------------------|
| T1 | 1: Entry, 2: initialization, 3: loop false, 9: exit     | Empty recipient list                             |
| T2 | 5: Continue branch   (recipient none or recipient seen) | Covers skipped recipient                         |
| T3 | 6: saving as seen, 7: create notification               | Covers valid recipient and notification creation |

### Edge Coverage
Per ottenere un Edge Coverage massima in questa funzione, i test devono comprendere:

- loop entered (`i < len(recipients)` = True)
- loop skipped (`i < len(recipients)` = False)
- `if` condition True → continue branch
- `if` condition False → notification branch
- loop-back edge (`i++ → loop condition`)

| Test | Covered edges | Note |
| :--- | :--- | :--- |
| T1 | loop False | Empty list |
| T2 | loop True → condition True → continue | `recipient = None` |
| T3 | loop True → condition False → notification | valid recipient |
| T4 | duplicate recipient → `id in seen=True` | alternate True branch |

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

- ![](../data/img/xxx.xxx)

### Atomic Conditions

### Structural Lower Bound

### Node Coverage

### Edge Coverage

### Condition Coverage

### Loop Coverage

### Path Coverage

### Minimal Suite Test


## 5 `UserService.update_user`

### Control Flow Graph

- ![](../data/img/xxx.xxx)

### Atomic Conditions

### Structural Lower Bound

### Node Coverage

### Edge Coverage

### Condition Coverage

### Loop Coverage

### Path Coverage

### Minimal Suite Test

