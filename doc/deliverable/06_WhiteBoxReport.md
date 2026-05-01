## 1 `ReportService.create_report`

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

## 2 `MessagingService._resolve_recipient`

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

