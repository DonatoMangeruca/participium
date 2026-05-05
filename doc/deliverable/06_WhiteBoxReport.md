## 1 `ReportService.create_report`

### Control Flow Graph

![](../../data/img/wb-cf-01.png)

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
- Calcolabile come il numero di Condizioni Atomiche per 2 -> 11 * 2 = 22
- Oppuew calcolabile con la metrica di McCabe: E - N + 2P con P=1 -> 37 - 28 + 2 = 11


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
#### Condition Coverage Semplificata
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
| C8 | if ("category_id" in payload \|\| payload.get("role")) != None | il campo category_id o role si trova nel payload, prendo il valore del payload e lo metto in next_category | il campo category_id e role non si trovano nel payload, salto l'istruzione e procedo con la successiva |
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