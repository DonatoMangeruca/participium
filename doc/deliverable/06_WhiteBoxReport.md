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

- ![_resolve_recipient](../../data/img/Control_Flow_Graph_2.png)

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
|T1| `return report.reporter` | Uscita immediata. |
|T2| `return message.sender` | Entra nel primo ciclo, salta il primo elemento (USER), effettua il return sul secondo (ADMIN). |
|T3| `return status_event.changed_by` | Salta il primo ciclo. Entra nel secondo, effettua il return sul secondo elemento (ADMIN). |
|T4| `return None` | Itera entrambi i cicli con entità `None`, non trova corrispondenze, raggiunge il return finale. |

### Edge Coverage

I test attraversano tutti i rami True/False di ogni nodo decisionale: C1 (entry if): T (T1), F (T2, T3, T4), C2 (loop 1): T (T2, T4), F (T3, T4 uscita dal ciclo), C3 + C4 (if msg...): T (T2 seconda iterazione), F (T4 copre C3=F; T2 prima iterazione copre C4=F),C5 (loop 2): T (T3, T4), F (T2 non lo raggiunge; T4 uscita dal ciclo), C6 + C7 (if status...): T (T3 seconda iterazione), F (T4 copre C6=F; T3 prima iterazione copre C7=F)

4 test sufficenti

### Condition Coverage

Ogni $C_{i}$ assume sia T che F attraverso i 4 test sopra indicati (vedi la tabella sottostante). Il minimo è ancora 4, perché le uscite anticipate (come C1=T o i return all'interno dei cicli) interrompono immediatamente l'esecuzione del metodo. Non potendo coprire più di un esito finale per singola esecuzione, ognuno richiede un test separato, mantenendo il limite inferiore a 4.


### Loop Coverage

#### 3 test (0, 1, 2+)

| Test | Input | Iterazioni | Note |
| :--- | :--- | :--- | :--- |
|L0| `messages = []`, `status_history = []` | 0 | Entrambi i cicli saltati immediatamente (può essere un test dedicato o simile alla logica di C2=F/C5=F in T3 e T4). |
|L1| `messages = [msg(ADMIN)]`, `status_history = [event(ADMIN)]` | 1 | Il corpo del ciclo viene eseguito esattamente una volta. |
|L2| `messages = [msg(A), msg(U)]` | 2 | Due iterazioni, interazione con molteplici elementi della lista (coperto dal test **T2** e T3 precedenti). |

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

