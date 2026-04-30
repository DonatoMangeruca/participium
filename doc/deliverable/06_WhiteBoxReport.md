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
| L0 | `[]` | 0 | loop skipped |
| L1 | `[user1]` | 1 | single iteration |
| L2 | `[user1, user2]` | 2+ | repeated execution |

Eseguendo questi test è possibile osservare il comportamento del loop in ogni scenario.

### Path Coverage
A path is a sequence of nodes traversed during execution in the Control Flow Graph (CFG).

Path coverage attempts to execute all possible execution paths.

Since loops may generate an infinite number of paths, complete path coverage is generally infeasible. Therefore, bounded path coverage is considered by identifying the main independent paths.

The following independent paths exist in the CFG:

| Path ID | Path Description | Covered By |
| :--- | :--- | :--- |
| P1 | Entry → initialization → loop condition = False → Exit | T1 |
| P2 | Entry → loop entered → `recipient is None` → continue → loop exit | T2 |
| P3 | Entry → loop entered → valid recipient → `seen.add()` → `create_notification()` → loop exit | T3 |
| P4 | Entry → loop entered → duplicate recipient (`recipient.id in seen`) → continue → loop exit | T4 |
| P5 | Entry → loop entered multiple times → multiple valid recipients → repeated notification creation → exit | T5 |

#### Path Descriptions

##### P1 — Empty recipient list
##### P2 — Empty recipient list
##### P3 — Empty recipient list
##### P4 — Empty recipient list
##### P5 — Empty recipient list

### Minimal Suite Test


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

