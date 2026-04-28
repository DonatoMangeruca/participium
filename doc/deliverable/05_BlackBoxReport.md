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

the test on the validity of the transaction function is executed on tests/blackbox/test_status_flow
### Criterion

- `note`

#### Predicate

- `next_status_value == "Rejected"` and `note is not None` and not empty → valid
- `next_status_value == "Rejected"` and `note is None` or empty → invalid
- `next_status_value != "Rejected"` and `note` omitted → valid
- `next_status_value != "Rejected"` and `note` present → valid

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
| EC11  | Note provided when required for rejection             |
| EC12  | Missing or empty note when required for rejection     |
| EC13  | Note irrelevant because next status is not `Rejected` |

#TODO: cambia predicate con nota presente e non presente e le relative classi di equivalenza e combinazioni 

### Combinations of equivalence classes

Since the function has multiple dependent inputs, meaningful combinations must be considered.

- `EC2` alone → report not found → invalid
- `EC1 × EC6` → unauthorized actor → invalid
- `EC1 × EC5` → operator outside category → invalid
- `EC1 × (EC3 or EC4) × EC8` → invalid status value → invalid
- `EC1 × (EC3 or EC4) × EC7 × EC10` → invalid transition → invalid
- `EC1 × (EC3 or EC4) × EC7 × EC9 × EC12` with next status `Rejected` → missing mandatory note → invalid
- `EC1 × (EC3 or EC4) × EC7 × EC9 × EC11` → success
- `EC1 × (EC3 or EC4) × EC7 × EC9 × EC13` → success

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

### Boundary: status transition boundaries
# TODO: correggi boundaries solo per nota vuota e valori nulli
# TODO: correggi solo con valori validi o non validi di pending approval
Here the main boundaries are between allowed and forbidden transitions.

| TC-ID |  next_status_value | Boundary covered | Expected |
| :---- | :------------- | :---------------- | :--------------- | :------- |
| USB1 | `Pending Approval` | `Assigned` | allowed transition | success |
| USB2 | `Pending Approval` | `Rejected` | allowed transition | success if note present |
| USB3 | `Pending Approval` | `Resolved` | immediately outside allowed set | `ValidationError` |
| USB4 | `Assigned` | `Assigned` | exact self-transition boundary | success |
| USB5 | `Resolved` | `Resolved` | exact terminal self-transition boundary | success |
| USB6 | `Resolved` | `In Progress` | immediately outside terminal allowed set | `ValidationError` |
| USB7 | `Rejected` | `Rejected` | exact terminal self-transition boundary | success |
| USB8 | `Rejected` | `Assigned` | immediately outside terminal allowed set | `ValidationError` |

### Boundary: rejection note

| TC-ID | next_status_value | note  | Boundary covered | Expected          |
| :---- |:------------------|:------| :--------------- |:------------------|
| USB9 | `Rejected`        | `"r"` | exact valid boundary | success           |
| USB10 | `Rejected`        | `""`  | empty note boundary | `ValidationError` |
| USB11 | `Not Rejected`    | `""`    | missing note boundary | success           |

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
