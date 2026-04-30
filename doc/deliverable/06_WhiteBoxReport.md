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

- ![](../data/img/xxx.xxx)

### Atomic Conditions

### Structural Lower Bound

### Node Coverage

### Edge Coverage

### Condition Coverage

### Loop Coverage

### Path Coverage

### Minimal Suite Test


## 4 `NotificationService.count_unread_message_notifications_by_report`

### Control Flow Graph

- ![Control Flow Graph](../../data/img/function4cf.png)

### Atomic Conditions
- C1: i<len(notifications)
- C2: notifications[i].report_id is None

### Structural Lower Bound
Nel control flow graph ci sono 2 decision nodes:
- loop condition: i<len(notifications)
- if condition: notifications[i].report_id is None

Quindi, la complessità ciclomatica è:
    cc = 2+1 = 3. 
Lo structural lower bound è 3.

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
| C1 | notifications not empty | notifications = [] |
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

0 iterazioni → lo stato iniziale rimane invariato
1 iterazione → prima transizione
2+ iterazioni con rami misti → interazione tra transizioni consecutive (utile per individuare errori off-by-one e bug di reset dello stato)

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

- ![](../data/img/xxx.xxx)

### Atomic Conditions

### Structural Lower Bound

### Node Coverage

### Edge Coverage

### Condition Coverage

### Loop Coverage

### Path Coverage

### Minimal Suite Test

