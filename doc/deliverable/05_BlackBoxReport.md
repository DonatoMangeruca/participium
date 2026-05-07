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

### Requirement

* Il sistema deve modificare lo stato di un report esistente.

* Se il `report_id` fornito non identifica una segnalazione esistente, il sistema deve generare un errore `NotFoundError`.

* Se l’utente che esegue l’azione non è un amministratore o un operatore, il sistema deve generare un errore `AuthorizationError`.

* Se l’utente che esegue l’azione è un operatore e tenta di aggiornare una segnalazione al di fuori della propria categoria, il sistema deve generare un errore `AuthorizationError`.

* Se `next_status_value` non corrisponde a uno degli stati validi della segnalazione, il sistema deve generare un errore `ValidationError`.

* Se la transizione di stato richiesta non è consentita dalle regole del workflow, il sistema deve generare un errore `ValidationError`.

* Se il nuovo stato richiesto è “Rejected” e non viene fornita alcuna nota, il sistema deve generare un errore `ValidationError`.

* In tutti gli altri casi, il sistema deve restituire la segnalazione aggiornata.

### Criterion

- `report_id`

#### Predicate

- `report_id` identifies an existing report → valid
- `report_id` does not identify an existing report → invalid

### Criterion

- `operator`

#### Predicate

- `operator` is admin → valid
- `operator` is operator assigned to the report category → valid
- `operator` is operator not assigned to the report category → invalid
- `operator` is not allowed to update statuses → invalid

### Criterion

- `next_status_value`

#### Predicate

- `next_status_value` is one of the allowed status values → valid
- `next_status_value` is not one of the allowed status values → invalid

Valid statuses:
- `Pending Approval`
- `Assigned`
- `In Progress`
- `Suspended`
- `Rejected`
- `Resolved`

### Criterion

- `current_status -> next_status_value`

#### Predicate

- transition allowed by workflow → valid
- transition not allowed by workflow → invalid

Allowed transitions:
- `Pending Approval -> Pending Approval | Assigned | Rejected`
- `Assigned -> Assigned | In Progress | Suspended | Resolved`
- `In Progress -> In Progress | Suspended | Resolved`
- `Suspended -> Suspended | In Progress | Resolved`
- `Rejected -> Rejected`
- `Resolved -> Resolved`

La validità della transizione di stato del report è controllata dall'apposita funzione, testata in test_status_flow.py

### Criterion

- `note`

#### Predicate

- `note is present and not empty`
- `note is missing or empty`


### Equivalence Classes
| EC-ID | Description                                           |
| ----- | ----------------------------------------------------- |
| EC1   | Existing report                                       |
| EC2   | Non-existing report                                   |
| EC3   | Admin                                                 |
| EC4   | Operator of the same category                         |
| EC5   | Operator of a different category                      |
| EC6   | Unauthorized user                                     |
| EC7   | Valid status value                                    |
| EC8   | Invalid status value                                  |
| EC9   | Allowed transition                                    |
| EC10  | Forbidden transition                                  |
| EC11  | Note present and not empty |
| EC12  | Note missing or empty |

### Combinations of equivalence classes

Poiché la funzione presenta diversi input dipendenti tra loro (ad esempio, l’assenza della nota genera un `ValidationError` solo quando `next_status_value` è `Rejected`), è necessario considerare le combinazioni di classi di equivalenza più significative.

- `EC2` da sola → report non esistente → non valido  
- `EC1 × EC6` → utente non autorizzato → non valido  
- `EC1 × EC5` → operatore appartenente a una categoria diversa → non valido  
- `EC1 × (EC3 o EC4) × EC8` → valore di stato non valido → non valido  
- `EC1 × (EC3 o EC4) × EC7 × EC10` → transizione di stato non consentita → non valido  

- `EC1 × (EC3 o EC4) × EC7 × EC9 × EC11` con `next_status_value = Rejected` → valido  
- `EC1 × (EC3 o EC4) × EC7 × EC9 × EC12` con `next_status_value = Rejected` → nota obbligatoria mancante → non valido  

- `EC1 × (EC3 o EC4) × EC7 × EC9 × EC11` con `next_status_value` diverso da `Rejected` → valido  
- `EC1 × (EC3 o EC4) × EC7 × EC9 × EC12` con `next_status_value` diverso da `Rejected` → valido  


| TC-ID | report_id | operator | next_status_value | note | Expected | Fixture |
| :---- | :-------- | :------- | :---------------- | :--- | :------- | :------ |
| US1 | existing | admin | `Assigned` | `None` | updated report | existing report in `Pending Approval`, admin user |
| US2 | existing | same-category operator | `In Progress` | `Working on it` | updated report | existing report in `Assigned`, operator linked to same category |
| US3 | non-existing | admin | `Assigned` | `None` | `NotFoundError` | no report with given id |
| US4 | existing | different-category operator | `In Progress` | `None` | `AuthorizationError` | existing report, operator linked to different category |
| US5 | existing | citizen | `Assigned` | `None` | `AuthorizationError` | existing report, citizen user |
| US6 | existing | admin | `INVALID_STATUS` | `None` | `ValidationError` | existing report, admin user |
| US7 | existing | admin | `Resolved` | `None` | `ValidationError` | existing report currently in `Pending Approval` |
| US8 | existing | admin | `Rejected` | `Duplicate report` | updated report | existing report in `Pending Approval`, admin user |
| US9 | existing | admin | `Rejected` | `None` | `ValidationError` | existing report in `Pending Approval`, admin user |

### Boundary: status value and rejection note

| TC-ID | current_status | next_status_value | note | Boundary covered | Expected |
| :---- | :------------- | :---------------- | :--- | :--------------- | :------- |
| USB1 | `Pending Approval` | `Assigned` | `None` | valid status value | success |
| USB2 | `Pending Approval` | `INVALID` | `None` | invalid status value | `ValidationError` |
| USB3 | `Pending Approval` | `None` | `None` | null status value | `ValidationError` |
| USB4 | `Pending Approval` | `Rejected` | `"r"` | minimum non-empty rejection note | success |
| USB5 | `Pending Approval` | `Rejected` | `""` | empty rejection note | `ValidationError` |
| USB6 | `Pending Approval` | `Rejected` | `None` | null rejection note | `ValidationError` |

#### Note:
Poiché il cambio di stato è controllato da funzione apposita, i boundaries qui si concentrano solo sulla validità della nota e del valore dello stato

---
## 6 `participium.services.report_service.ReportService.list_public_reports`

Suggested test file: `test_public_reports.py`

Prototype: `list_public_reports(category_id: int | None = None, status: ReportStatus | None = None, date_from: datetime | None = None, date_to: datetime | None = None, sort: str = "desc") -> list[Report]`

### Requirement

Il sistema deve restituire l’elenco delle segnalazioni visibili pubblicamente.

Se viene fornito `category_id`, devono essere restituite solo le segnalazioni appartenenti a quella categoria.

Se viene fornito `status`, devono essere restituite solo le segnalazioni con quello stato.

Se viene fornito `date_from`, devono essere restituite solo le segnalazioni create in quella data o successivamente.

Se viene fornito `date_to`, devono essere restituite solo le segnalazioni create in quella data o precedentemente.

Se `sort` è `"desc"`, le segnalazioni devono essere ordinate dalla più recente alla meno recente.

Se `sort` è `"asc"`, le segnalazioni devono essere ordinate dalla meno recente alla più recente.

Se i filtri escludono tutte le segnalazioni, il sistema deve restituire una lista vuota.

Non viene generata alcuna eccezione di dominio documentata.


### Criterion

- `category_id`

#### Predicate

- `category_id is None` → no category filter
- `category_id` identifies an existing category with matching public reports → valid filtered result
- `category_id` identifies no matching public reports → valid empty result

### Criterion

- `status`

#### Predicate

- `status is None` → no status filter
- `status` is a valid report status with matchi## 1 `participium.services.auth_service.AuthService.authenticate`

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

### Requirement

* Il sistema deve modificare lo stato di un report esistente.

* Se il `report_id` fornito non identifica una segnalazione esistente, il sistema deve generare un errore `NotFoundError`.

* Se l’utente che esegue l’azione non è un amministratore o un operatore, il sistema deve generare un errore `AuthorizationError`.

* Se l’utente che esegue l’azione è un operatore e tenta di aggiornare una segnalazione al di fuori della propria categoria, il sistema deve generare un errore `AuthorizationError`.

* Se `next_status_value` non corrisponde a uno degli stati validi della segnalazione, il sistema deve generare un errore `ValidationError`.

* Se la transizione di stato richiesta non è consentita dalle regole del workflow, il sistema deve generare un errore `ValidationError`.

* Se il nuovo stato richiesto è “Rejected” e non viene fornita alcuna nota, il sistema deve generare un errore `ValidationError`.

* In tutti gli altri casi, il sistema deve restituire la segnalazione aggiornata.

### Criterion

- `report_id`

#### Predicate

- `report_id` identifies an existing report → valid
- `report_id` does not identify an existing report → invalid

### Criterion

- `operator`

#### Predicate

- `operator` is admin → valid
- `operator` is operator assigned to the report category → valid
- `operator` is operator not assigned to the report category → invalid
- `operator` is not allowed to update statuses → invalid

### Criterion

- `next_status_value`

#### Predicate

- `next_status_value` is one of the allowed status values → valid
- `next_status_value` is not one of the allowed status values → invalid

Valid statuses:
- `Pending Approval`
- `Assigned`
- `In Progress`
- `Suspended`
- `Rejected`
- `Resolved`

### Criterion

- `current_status -> next_status_value`

#### Predicate

- transition allowed by workflow → valid
- transition not allowed by workflow → invalid

Allowed transitions:
- `Pending Approval -> Pending Approval | Assigned | Rejected`
- `Assigned -> Assigned | In Progress | Suspended | Resolved`
- `In Progress -> In Progress | Suspended | Resolved`
- `Suspended -> Suspended | In Progress | Resolved`
- `Rejected -> Rejected`
- `Resolved -> Resolved`

La validità delle transizioni di stato è verificata separatamente nel test `test_status_flow.py`.
### Criterion

- `note`

#### Predicate

- `note is present and not empty`
- `note is missing or empty`


### Equivalence Classes
| EC-ID | Description                                           |
| ----- | ----------------------------------------------------- |
| EC1   | Existing report                                       |
| EC2   | Non-existing report                                   |
| EC3   | Admin                                                 |
| EC4   | Operator of the same category                         |
| EC5   | Operator of a different category                      |
| EC6   | Unauthorized user                                     |
| EC7   | Valid status value                                    |
| EC8   | Invalid status value                                  |
| EC9   | Allowed transition                                    |
| EC10  | Forbidden transition                                  |
| EC11  | Note present and not empty |
| EC12  | Note missing or empty |

### Combinations of equivalence classes

Poiché la funzione presenta diversi input dipendenti tra loro (ad esempio, l’assenza della nota genera un `ValidationError` solo quando `next_status_value` è `Rejected`), è necessario considerare le combinazioni di classi di equivalenza più significative.

- `EC2` da sola → report non esistente → non valido  
- `EC1 × EC6` → utente non autorizzato → non valido  
- `EC1 × EC5` → operatore appartenente a una categoria diversa → non valido  
- `EC1 × (EC3 o EC4) × EC8` → valore di stato non valido → non valido  
- `EC1 × (EC3 o EC4) × EC7 × EC10` → transizione di stato non consentita → non valido  

- `EC1 × (EC3 o EC4) × EC7 × EC9 × EC11` con `next_status_value = Rejected` → valido  
- `EC1 × (EC3 o EC4) × EC7 × EC9 × EC12` con `next_status_value = Rejected` → nota obbligatoria mancante → non valido  

- `EC1 × (EC3 o EC4) × EC7 × EC9 × EC11` con `next_status_value` diverso da `Rejected` → valido  
- `EC1 × (EC3 o EC4) × EC7 × EC9 × EC12` con `next_status_value` diverso da `Rejected` → valido  


| TC-ID | report_id | operator | next_status_value | note | Expected | Fixture |
| :---- | :-------- | :------- | :---------------- | :--- | :------- | :------ |
| US1 | existing | admin | `Assigned` | `None` | updated report | existing report in `Pending Approval`, admin user |
| US2 | existing | same-category operator | `In Progress` | `Working on it` | updated report | existing report in `Assigned`, operator linked to same category |
| US3 | non-existing | admin | `Assigned` | `None` | `NotFoundError` | no report with given id |
| US4 | existing | different-category operator | `In Progress` | `None` | `AuthorizationError` | existing report, operator linked to different category |
| US5 | existing | citizen | `Assigned` | `None` | `AuthorizationError` | existing report, citizen user |
| US6 | existing | admin | `INVALID_STATUS` | `None` | `ValidationError` | existing report, admin user |
| US7 | existing | admin | `Resolved` | `None` | `ValidationError` | existing report currently in `Pending Approval` |
| US8 | existing | admin | `Rejected` | `Duplicate report` | updated report | existing report in `Pending Approval`, admin user |
| US9 | existing | admin | `Rejected` | `None` | `ValidationError` | existing report in `Pending Approval`, admin user |

### Boundary: status value and rejection note

| TC-ID | current_status | next_status_value | note | Boundary covered | Expected |
| :---- | :------------- | :---------------- | :--- | :--------------- | :------- |
| USB1 | `Pending Approval` | `Assigned` | `None` | valid status value | success |
| USB2 | `Pending Approval` | `INVALID` | `None` | invalid status value | `ValidationError` |
| USB3 | `Pending Approval` | `None` | `None` | null status value | `ValidationError` |
| USB4 | `Pending Approval` | `Rejected` | `"r"` | minimum non-empty rejection note | success |
| USB5 | `Pending Approval` | `Rejected` | `""` | empty rejection note | `ValidationError` |
| USB6 | `Pending Approval` | `Rejected` | `None` | null rejection note | `ValidationError` |

Poiché le regole di transizione sono testate separatamente, questi boundary test si concentrano solo sulla validità di `next_status_value` e della `note`.

---
## 6 `participium.services.report_service.ReportService.list_public_reports`

Suggested test file: `test_public_reports.py`

Prototype: `list_public_reports(category_id: int | None = None, status: ReportStatus | None = None, date_from: datetime | None = None, date_to: datetime | None = None, sort: str = "desc") -> list[Report]`

### Requirement

Il sistema deve restituire l’elenco delle segnalazioni visibili pubblicamente.

Se viene fornito `category_id`, devono essere restituite solo le segnalazioni appartenenti a quella categoria.

Se viene fornito `status`, devono essere restituite solo le segnalazioni con quello stato.

Se viene fornito `date_from`, devono essere restituite solo le segnalazioni create in quella data o successivamente.

Se viene fornito `date_to`, devono essere restituite solo le segnalazioni create in quella data o precedentemente.

Se `sort` è `"desc"`, le segnalazioni devono essere ordinate dalla più recente alla meno recente.

Se `sort` è `"asc"`, le segnalazioni devono essere ordinate dalla meno recente alla più recente.

Se i filtri escludono tutte le segnalazioni, il sistema deve restituire una lista vuota.

Non viene generata alcuna eccezione di dominio documentata.


### Criterion

- `category_id`

#### Predicate

- `category_id is None` → no category filter
- `category_id` identifies an existing category with matching public reports → valid filtered result
- `category_id` identifies no matching public reports → valid empty result

### Criterion

- `status`

#### Predicate

- `status is None` → no status filter
- `status` is a valid report status with matching public reports → valid filtered result
- `status` is a valid report status with no matches → valid empty result

### Criterion

- `date_from`

#### Predicate

- `date_from is None` → no lower bound
- `date_from` provided and matching reports exist on/after it → valid filtered result
- `date_from` provided and no reports satisfy it → valid empty result

### Criterion

- `date_to`

#### Predicate

- `date_to is None` → no upper bound
- `date_to` provided and matching reports exist on/before it → valid filtered result
- `date_to` provided and no reports satisfy it → valid empty result

### Criterion

- `date_from` / `date_to` interval

#### Predicate

- both omitted → no date filter
- valid interval with matches → valid filtered result
- valid interval without matches → valid empty result
- `date_from > date_to` → invalid logical interval, expected behavior to be verified from implementation

### Criterion

- `sort`

#### Predicate

- `sort == "desc"` → valid descending order
- `sort == "asc"` → valid ascending order

### Equivalence Classes

| EC-ID | Description                                                                |
| ----- | -------------------------------------------------------------------------- |
| EC1   | `category_id` is `None`                                                    |
| EC2   | Existing category with matching results                                    |
| EC3   | Category with no matches / non-existing category producing an empty result |
| EC4   | `status` is `None`                                                         |
| EC5   | Valid status with matching results                                         |
| EC6   | Valid status with no matching results                                      |
| EC7   | `date_from` is `None`                                                      |
| EC8   | Valid lower bound with matching results                                    |
| EC9   | Valid lower bound with no matching results                                 |
| EC10  | `date_to` is `None`                                                        |
| EC11  | Valid upper bound with matching results                                    |
| EC12  | Valid upper bound with no matching results                                 |
| EC13  | No interval specified                                                      |
| EC14  | Valid interval with matching results                                       |
| EC15  | Valid interval without matching results                                    |
| EC16  | Invalid logical interval (`date_from > date_to`)                           |
| EC17  | `sort = "desc"`                                                            |
| EC18  | `sort = "asc"`                                                             |

### Useful combinations of equivalence classes

Since the function supports multiple optional filters, combinations must cover filtering and ordering behavior.

- `EC1 × EC4 × EC13 × EC17` → all public reports, descending → valid
- `EC2 × EC4 × EC13 × EC17` → category-only filter → valid
- `EC1 × EC5 × EC13 × EC17` → status-only filter → valid
- `EC2 × EC5 × EC13 × EC17` → category + status filter → valid
- `EC1 × EC4 × EC14 × EC17` → date interval with matches → valid
- `EC1 × EC4 × EC15 × EC17` → date interval without matches → valid (empty list)
- `EC1 × EC4 × EC13 × EC18` → ascending order → valid
- `EC3 × EC4 × EC13 × EC17` → empty result due to category filter → valid (empty list)
- `EC1 × EC6 × EC13 × EC17` → empty result due to status filter → valid (empty list)
- `EC16` → `date_from > date_to` → invalid logical interval → implementation-defined behavior

| TC-ID | category_id | status | date_from | date_to | sort | Expected | Fixture |
| :---- | :---------- | :----- | :-------- | :------ | :--- | :------- | :------ |
| PR1 | `None` | `None` | `None` | `None` | `desc` | all public reports, newest first | dataset with multiple public reports on different dates |
| PR2 | valid category with matches | `None` | `None` | `None` | `desc` | only reports of that category | dataset with reports in multiple categories |
| PR3 | `None` | valid status with matches | `None` | `None` | `desc` | only reports with that status | dataset with reports in multiple statuses |
| PR4 | valid category with matches | valid status with matches | `None` | `None` | `desc` | only reports matching both filters | dataset with cross-combinations of category and status |
| PR5 | `None` | `None` | valid lower bound with matches | `None` | `desc` | only reports on/after `date_from` | reports before and after lower boundary |
| PR6 | `None` | `None` | `None` | valid upper bound with matches | `desc` | only reports on/before `date_to` | reports before and after upper boundary |
| PR7 | `None` | `None` | valid interval with matches | valid interval with matches | `desc` | reports within interval | reports inside and outside interval |
| PR8 | `None` | `None` | `None` | `None` | `asc` | all public reports, oldest first | dataset with multiple public reports on different dates |
| PR9 | category with no matches | `None` | `None` | `None` | `desc` | empty list | dataset with no reports in selected category |
| PR10 | `None` | valid status with no matches | `None` | `None` | `desc` | empty list | dataset with no reports in selected status |
| PR11 | `None` | `None` | valid interval without matches | valid interval without matches | `desc` | empty list | dataset fully outside selected interval |
| PR12 | `None` | `None` | later date | earlier date | `desc` | behavior to verify from implementation | dataset with multiple public reports |

### Boundary: `date_from`

| TC-ID | date_from | Report creation date | Boundary covered | Expected |
| :---- | :-------- | :------------------- | :--------------- | :------- |
| PRB1 | `2026-04-10` | `2026-04-10` | exact lower boundary | included |
| PRB2 | `2026-04-10` | `2026-04-11` | immediately above | included |
| PRB3 | `2026-04-10` | `2026-04-09` | immediately below | excluded |

### Boundary: `date_to`

| TC-ID | date_to | Report creation date | Boundary covered | Expected |
| :---- | :------ | :------------------- | :--------------- | :------- |
| PRB4 | `2026-04-10` | `2026-04-10` | exact upper boundary | included |
| PRB5 | `2026-04-10` | `2026-04-09` | immediately below | included |
| PRB6 | `2026-04-10` | `2026-04-11` | immediately above | excluded |

### Boundary: `sort`

| TC-ID | sort | Boundary covered | Expected |
| :---- | :--- | :--------------- | :------- |
| PRB7 | `"desc"` | exact accepted value | descending order |
| PRB8 | `"asc"` | alternative accepted value | ascending order |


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
ng public reports → valid filtered result
- `status` is a valid report status with no matches → valid empty result

### Criterion

- `date_from`

#### Predicate

- `date_from is None` → no lower bound
- `date_from` provided and matching reports exist on/after it → valid filtered result
- `date_from` provided and no reports satisfy it → valid empty result

### Criterion

- `date_to`

#### Predicate

- `date_to is None` → no upper bound
- `date_to` provided and matching reports exist on/before it → valid filtered result
- `date_to` provided and no reports satisfy it → valid empty result

### Criterion

- `date_from` / `date_to` interval

#### Predicate

- both omitted → no date filter
- valid interval with matches → valid filtered result
- valid interval without matches → valid empty result
- `date_from > date_to` → invalid logical interval, expected behavior to be verified from implementation

### Criterion

- `sort`

#### Predicate

- `sort == "desc"` → valid descending order
- `sort == "asc"` → valid ascending order

### Equivalence Classes

| EC-ID | Description                                                                |
| ----- | -------------------------------------------------------------------------- |
| EC1   | `category_id` is `None`                                                    |
| EC2   | Existing category with matching results                                    |
| EC3   | Category with no matches / non-existing category producing an empty result |
| EC4   | `status` is `None`                                                         |
| EC5   | Valid status with matching results                                         |
| EC6   | Valid status with no matching results                                      |
| EC7   | `date_from` is `None`                                                      |
| EC8   | Valid lower bound with matching results                                    |
| EC9   | Valid lower bound with no matching results                                 |
| EC10  | `date_to` is `None`                                                        |
| EC11  | Valid upper bound with matching results                                    |
| EC12  | Valid upper bound with no matching results                                 |
| EC13  | No interval specified                                                      |
| EC14  | Valid interval with matching results                                       |
| EC15  | Valid interval without matching results                                    |
| EC16  | Invalid logical interval (`date_from > date_to`)                           |
| EC17  | `sort = "desc"`                                                            |
| EC18  | `sort = "asc"`                                                             |
| EC19  | Invalid or unsupported sort value                                          |


### Useful combinations of equivalence classes

Since the function supports multiple optional filters, combinations must cover filtering and ordering behavior.

- `EC1 × EC4 × EC13 × EC17` → all public reports, descending → valid
- `EC2 × EC4 × EC13 × EC17` → category-only filter → valid
- `EC1 × EC5 × EC13 × EC17` → status-only filter → valid
- `EC2 × EC5 × EC13 × EC17` → category + status filter → valid
- `EC1 × EC4 × EC14 × EC17` → date interval with matches → valid
- `EC1 × EC4 × EC15 × EC17` → date interval without matches → valid (empty list)
- `EC1 × EC4 × EC13 × EC18` → ascending order → valid
- `EC3 × EC4 × EC13 × EC17` → empty result due to category filter → valid (empty list)
- `EC1 × EC6 × EC13 × EC17` → empty result due to status filter → valid (empty list)
- `EC16` → `date_from > date_to` → invalid logical interval → implementation-defined behavior

| TC-ID | category_id | status | date_from | date_to | sort | Expected | Fixture |
| :---- | :---------- | :----- | :-------- | :------ | :--- | :------- | :------ |
| PR1 | `None` | `None` | `None` | `None` | `desc` | all public reports, newest first | dataset with multiple public reports on different dates |
| PR2 | valid category with matches | `None` | `None` | `None` | `desc` | only reports of that category | dataset with reports in multiple categories |
| PR3 | `None` | valid status with matches | `None` | `None` | `desc` | only reports with that status | dataset with reports in multiple statuses |
| PR4 | valid category with matches | valid status with matches | `None` | `None` | `desc` | only reports matching both filters | dataset with cross-combinations of category and status |
| PR5 | `None` | `None` | valid lower bound with matches | `None` | `desc` | only reports on/after `date_from` | reports before and after lower boundary |
| PR6 | `None` | `None` | `None` | valid upper bound with matches | `desc` | only reports on/before `date_to` | reports before and after upper boundary |
| PR7 | `None` | `None` | valid interval with matches | valid interval with matches | `desc` | reports within interval | reports inside and outside interval |
| PR8 | `None` | `None` | `None` | `None` | `asc` | all public reports, oldest first | dataset with multiple public reports on different dates |
| PR9 | category with no matches | `None` | `None` | `None` | `desc` | empty list | dataset with no reports in selected category |
| PR10 | `None` | valid status with no matches | `None` | `None` | `desc` | empty list | dataset with no reports in selected status |
| PR11 | `None` | `None` | valid interval without matches | valid interval without matches | `desc` | empty list | dataset fully outside selected interval |
| PR12 | `None` | `None` | later date | earlier date | `desc` | behavior to verify from implementation | dataset with multiple public reports |

### Boundary: `date_from`

| TC-ID | date_from | Report creation date | Boundary covered | Expected |
| :---- | :-------- | :------------------- | :--------------- | :------- |
| PRB1 | `2026-04-10` | `2026-04-10` | exact lower boundary | included |
| PRB2 | `2026-04-10` | `2026-04-11` | immediately above | included |
| PRB3 | `2026-04-10` | `2026-04-09` | immediately below | excluded |

### Boundary: `date_to`

| TC-ID | date_to | Report creation date | Boundary covered | Expected |
| :---- | :------ | :------------------- | :--------------- | :------- |
| PRB4 | `2026-04-10` | `2026-04-10` | exact upper boundary | included |
| PRB5 | `2026-04-10` | `2026-04-09` | immediately below | included |
| PRB6 | `2026-04-10` | `2026-04-11` | immediately above | excluded |

### Boundary: `sort`

| TC-ID | sort | Boundary covered | Expected |
| :---- | :--- | :--------------- | :------- |
| PRB7 | `"desc"` | exact accepted value | descending order |
| PRB8 | `"asc"` | alternative accepted value | ascending order |
| PRB9 | `"DESC"` | outside accepted set | behavior to verify from implementation |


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
