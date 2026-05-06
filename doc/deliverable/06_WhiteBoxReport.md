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

