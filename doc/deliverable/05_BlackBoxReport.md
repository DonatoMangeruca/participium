## 1 `participium.services.auth_service.AuthService.authenticate`

Suggested test file: `test_authenticate.py`

Prototype: `authenticate(identifier: str, password: str) -> User`

| TC-ID | identifier | password | Expected | Fixture |
| :---- | :--------- | :------- | :------- | :------ |
|  |  |  |  |  |

## 2 `participium.core.utils.parse_date`

Suggested test file: `test_parse_date.py`

Prototype: `parse_date(value: str | None) -> datetime | None`

| TC-ID | value | Expected | Fixture |
| :---- | :---- | :------- | :------ |
|  |  |  |  |

## 3 `participium.core.status_flow.ensure_transition_allowed`

Suggested test file: `test_status_flow.py`

Prototype: `ensure_transition_allowed(current_status: ReportStatus, next_status: ReportStatus) -> bool`

Allowed transitions:
`Pending Approval -> Pending Approval | Assigned | Rejected`;
`Assigned -> Assigned | In Progress | Suspended | Resolved`;
`In Progress -> In Progress | Suspended | Resolved`;
`Suspended -> Suspended | In Progress | Resolved`;
`Rejected -> Rejected`;
`Resolved -> Resolved`.

| TC-ID | current_status | next_status | Expected | Fixture |
| :---- | :------------- | :---------- | :------- | :------ |
|  |  |  |  |  |

## 4 `participium.services.report_service.ReportService.create_report`

Suggested test file: `test_create_report.py`

Prototype: `create_report(reporter: User, category_id: int | str | None, title: str | None, description: str | None, latitude: float | str | None, longitude: float | str | None, photos: list[FileStorage], is_anonymous: bool = False) -> Report`

| TC-ID | reporter | category_id | title | description | latitude | longitude | photos | is_anonymous | Expected | Fixture |
| :---- | :------- | :---------- | :---- | :---------- | :------- | :-------- | :----- | :----------- | :------- | :------ |
|  |  |  |  |  |  |  |  |  |  |  |

## 5 `participium.services.report_service.ReportService.update_status`

Suggested test file: `test_update_status.py`

Prototype: `update_status(report_id: int, operator: User, next_status_value: str, note: str | None = None) -> Report`

| TC-ID | report_id | operator | next_status_value | note | Expected | Fixture |
| :---- | :-------- | :------- | :---------------- | :--- | :------- | :------ |
|  |  |  |  |  |  |  |

## 6 `participium.services.report_service.ReportService.list_public_reports`

Suggested test file: `test_public_reports.py`

Prototype: `list_public_reports(category_id: int | None = None, status: ReportStatus | None = None, date_from: datetime | None = None, date_to: datetime | None = None, sort: str = "desc") -> list[Report]`

| TC-ID | category_id | status | date_from | date_to | sort | Expected | Fixture |
| :---- | :---------- | :----- | :-------- | :------ | :--- | :------- | :------ |
|  |  |  |  |  |  |  |  |


## 7 `participium.services.messaging_service.MessagingService.send_message`

Suggested test file: `test_send_message.py`  

Prototype: `send_message(report: Report, sender: User, body: str) -> Message`

### Requirement
Il sistema deve inviare un messaggio.

Se il mittente non può accedere al thread della conversazione, il sistema deve sollevare un AuthorizationError.

Se il corpo del messaggio è vuoto o composto solo da spazi dopo il trimming, il sistema deve sollevare un ValidationError.

Se non è possibile determinare alcun destinatario per la conversazione, il sistema deve sollevare un ValidationError.

Altrimenti, il sistema deve salvare e restituire il Message creato.

---

### Criterion
- report

### Predicate
- La conversazione associata al report ha almeno un destinatario --> valid  
- La conversazione associata al report non ha destinatari --> invalid  

### Equivalence Classes
- EC1: La conversazione associata al report ha almeno un destinatario  
- EC2: La conversazione associata al report non ha destinatari  

---

### Criterion
- sender

### Predicate
- Il sender può accedere al thread della conversazione --> valid  
- Il sender non può accedere al thread della conversazione --> invalid  

### Equivalence Classes
- EC3: Il sender può accedere al thread  
- EC4: Il sender non può accedere al thread  

---

### Criterion
- body

### Predicate
- Il body, dopo il trimming, non è vuoto --> valid  
- Il body, dopo il trimming, è vuoto o composto solo da spazi --> invalid  

### Equivalence Classes
- EC5: Il body, dopo il trimming, è vuoto o composto solo da spazi  
- EC6: Il body, dopo il trimming, non è vuoto  

---

### Combinazione delle equivalence classes
Dato che la funzione ha più input, è significativo considerare tutte le possibili combinazioni delle equivalence classes.

- EC4 --> AuthorizationError  
- EC3 * EC5 --> ValidationError  
- EC3 * EC6 * EC2 --> ValidationError  
- EC3 * EC6 * EC1 --> success  

---

| TC-ID | report | sender | body | Expected | Fixture | EC covered |
| :---- | :----- | :----- | :--- | :------- | :------ | :--------- |
| TC-01 | report_con_destinatario | sender_non_autorizzato | "  Messaggio di prova" | AuthorizationError | report con almeno un destinatario, sender non autorizzato e body non vuoto | EC1, EC4, EC6 |
| TC-02 | report_con_destinatario | sender_autorizzato | "" | ValidationError | report con almeno un destinatario, sender autorizzato e body vuoto | EC1, EC3, EC5 |
| TC-03 | report_con_destinatario | sender_autorizzato | "    " | ValidationError | report con almeno un destinatario, sender autorizzato e body con spazi vuoti | EC1, EC3, EC5 |
| TC-04 | report_senza_destinatari | sender_autorizzato | "  Messaggio di prova" | ValidationError | report senza destinatari, sender autorizzato e body non vuoto | EC2, EC3, EC6 |
| TC-05 | report_con_destinatario | sender_autorizzato | "  Messaggio di prova" | Message | report con almeno un destinatario, sender autorizzato e body non vuoto | EC1, EC3, EC6 |

---

### Boundary: body
Rappresenta il confine tra possibilità e impossibilità di accesso al thread.

| TC-ID | report | sender | body | Boundary covered | Expected |
| :---- | :----- | :----- | :--- | :--------------- | :------- |
| B-01 | "report_con_destinatario" | "sender_autorizzato" | "" | exact boundary | ValidationError |
| B-02 | "report_con_destinatario" | "sender_autorizzato" | "  " | immediately above | ValidationError |
| B-03 | "report_con_destinatario" | "sender_autorizzato" | "a" | immediately above | Message |

---

## 8 `participium.core.security.verify_password`

Suggested test file: `test_verify_password.py`  

Prototype: `verify_password(password: str, password_hash: str) -> bool`

### Requirement
Il sistema deve verificare una password in chiaro rispetto a un hash memorizzato.

Se la password corrisponde all’hash memorizzato, il sistema deve restituire True.

Altrimenti, il sistema deve restituire False.

---

### Criterion
- password

### Predicate
- password è vuota --> invalid  
- password non è vuota --> valid  

### Equivalence Classes
- EC1: password = ""  
- EC2: password != ""  

---

### Criterion
- password_hash

### Predicate
- password_hash è vuoto --> invalid  
- password_hash non è vuoto --> valid  

### Equivalence Classes
- EC3: password_hash = ""  
- EC4: password_hash != ""  

---

### Criterion
- password rispetto a password_hash

### Predicate
- password corrisponde a password_hash --> valid  
- password non corrisponde a password_hash --> invalid  

### Equivalence Classes
- EC5: match tra password-password_hash  
- EC6: non match tra password-password_hash  

---

Dato che ci sono più input, è significativo riportare la combinazione delle equivalence classes.

### Combinazione delle equivalence classes
- EC2 * EC4 * EC5 --> True  
- EC2 * EC4 * EC6 --> False  
- EC1 * EC4 --> False  
- EC2 * EC3 --> False  

---

| TC-ID | password | password_hash | Expected | Fixture | EC-covered |
| :---- | :------- | :------------ | :------- | :------ | :--------- |
| TC-01 | "correct_password" | "hash_password" | True | hash valido generato a partire da "correct_password" | EC2, EC4, EC5 |
| TC-02 | "wrong_password" | "hash_password" | False | hash valido generato a partire da "correct_password", no match | EC2, EC4, EC6 |
| TC-03 | "" | "hash_password" | False | password vuota | EC1, EC4, EC6 |
| TC-04 | "correct_password" | "" | False | hash vuoto | EC2, EC3, EC6 |

---

### Boundary: password
Qui il confine è tra password vuota e non vuota.

| TC-ID | password | password_hash | Boundary covered | Expected |
| :---- | :------- | :------------ | :--------------- | :------- |
| B-01 | "" | "hash_password" | exact boundary | False |
| B-02 | "a" | "hash_a" | immediately above | True |

Per la stringa vuota non ha senso controllare il boundary immediately below.

---

### Boundary: password_hash
Qui il confine è tra hash vuoto e non vuoto.

| TC-ID | password | password_hash | Boundary covered | Expected |
| :---- | :------- | :------------ | :--------------- | :------- |
| B-03 | "password" | "" | exact boundary | False |
| B-04 | "password" | "hash_password" | immediately above | True |

Per la stringa vuota non ha senso controllare il boundary immediately below.

---

### Boundary: password rispetto a password_hash
Questo è il boundary più significativo: match/no-match.

| TC-ID | password | password_hash | Boundary covered | Expected |
| :---- | :------- | :------------ | :--------------- | :------- |
| B-05 | "password" | "hash_password" | exact boundary | True |
| B-06 | "password1" | "hash_password" | immediately above | False |
| B-07 | "passwor" | "hash_password" | immediately below | False |

## 9 `participium.services.notification_service.NotificationService.create_notification`

Suggested test file: `test_create_notification.py`

Prototype: `create_notification(user: User | None, notification_type: NotificationType, title: str, body: str, report: Report | None = None) -> Notification | None`

| TC-ID | user | notification_type | title | body | report | Expected | Fixture |
| :---- | :--- | :---------------- | :---- | :--- | :----- | :------- | :------ |
|  |  |  |  |  |  |  |  |

## 10 `participium.services.user_service.UserService.update_profile`

Suggested test file: `test_update_profile.py`

Prototype: `update_profile(user: User, username: str | None = None, first_name: str | None = None, last_name: str | None = None, email_notifications_enabled: bool | None = None, profile_picture: FileStorage | None = None) -> User`

| TC-ID | user | username | first_name | last_name | email_notifications_enabled | profile_picture | Expected | Fixture |
| :---- | :--- | :------- | :--------- | :-------- | :-------------------------- | :-------------- | :------- | :------ |
|  |  |  |  |  |  |  |  |  |
