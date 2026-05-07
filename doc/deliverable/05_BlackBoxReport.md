## 1 `participium.services.auth_service.AuthService.authenticate`

Suggested test file: `test_authenticate.py`

Prototype: `authenticate(identifier: str, password: str) -> User`

### Requirements

Autenticare un utente tramite identificativo e password.

Se l'identificativo, username/email non esiste, viene lanciata un'eccezione.

Se l'identificativo è valido, ma la password non è corretta, viene lanciata un'eccezione.

Se le credenziali sono valide, ma l'utente è inattivo, viene lanciata un'eccezione

Se le credenziali sono valide, ma l'utente non è verificato, viene lanciata un'eccezione

### Criterion
- identifier

### Predicate
- identifier: email valida
- identifier: email invalido
- identifier: username valido
- identifier: username invalido
- identifier: utente non verificato
- identifier: utente inattivo

### Criterion
- password

### Predicate
- password: valida
- password: invalida

### Equivalence classes
| EC-ID | Description |
| :--- | :---------- |
| EC01 | identifier e password validi |
| EC02 | identifier valido e password invalida |
| EC03 | identifier non valido |
| EC04 | Utente inattivo |
| EC05 | Email non verificata |

### Test cases

| TC-ID | identifier | password | Expected | Fixture |
| :---- | :--------- | :------- | :------- | :------ |
| TC01 | "valid_user" | "valid_password" | User | User |
| TC02 | "valid_email" | "valid_password" | User | User |
| TC03 | "valid_user" | "invalid_password" | AuthenticationError | // |
| TC04 | "valid_email" | "invalid_password" | AuthenticationError | // |
| TC05 | "invalid_user" | "password" | AuthenticationError | // |
| TC06 | "invalid_email" | "password" | AuthenticationError | // |
| TC07 | "inactive_user" | "password" | AuthenticationError | // |
| TC08 | "unverified_user" | "password" | AuthenticationError | // |

### Boundaries

- Boundary: identifier empty

| TC-ID | identifier | Boundary covered | Expected |
| :- | :- | :- | :- |
| TCB01 | `""` | Exact boundary | AuthenticationError |

- Boundary: password empty

| TC-ID | password | Boundary covered | Expected |
| :- | :- | :- | :- |
| TCB01 | `""` | Exact boundary | AuthenticationError |

- Boundary: identifier null

| TC-ID | identifier | Boundary covered | Expected |
| :- | :- | :- | :- |
| TCB01 | None | Exact boundary | AuthenticationError |

- Boundary: password null

| TC-ID | password | Boundary covered | Expected |
| :- | :- | :- | :- |
| TCB01 | None | Exact boundary | AuthenticationError |

### Note
- Per le stringhe non possiamo rappresentare valori inferiori alla stringa vuota o al valore nullo.
- I boundary non sono stati analizzati perchè qualsiasi boundary relativa a value equivale ad una data non valida

## 2 `participium.core.utils.parse_date`

Suggested test file: `test_parse_date.py`

Prototype: `parse_date(value: str | None) -> datetime | None`

### Requirements
Eseguire il parsing di una data in formato ISO-8601.
Se la data non è rappresentata in un formato valido, viene lanciata un'eccezione.
Se la data è nulla, viene restituito un valore nullo.

### Criterion
- value

### Predicate
- value: Stringa in formato valido
- value: Stringa in formato non valido
- value: Valore nullo

### Equivalence classes

| EC-ID | Description |
| :--- | :---------- |
| EC01 | Data valida |
| EC02 | Valore non-nullo e non valido |
| EC03 | Valore nullo | 

| TC-ID | value | Expected | Fixture |
| :---- | :---- | :------- | :------ |
| TC01 | "01-01-2026" | datetime | // |
| TC02 | "InvalidDate" | ValueError | // |
| TC03 | None | None | // |

### Note
- Ci si aspetta che non sia necessario testare il funzionamento della libreria datetime (non vengono eseguiti test sulle diverse rappresentazioni valide di una data in formato ISO-8601)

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

| TC-ID | report | sender | body | Expected | Fixture |
| :---- | :----- | :----- | :--- | :------- | :------ |
|  |  |  |  |  |  |

## 8 `participium.core.security.verify_password`

Suggested test file: `test_verify_password.py`

Prototype: `verify_password(password: str, password_hash: str) -> bool`

| TC-ID | password | password_hash | Expected | Fixture |
| :---- | :------- | :------------ | :------- | :------ |
|  |  |  |  |  |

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
