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

### Requirements
Una transizione è considerata valida se, dato uno stato di partenza, lo stato successivo rientra tra quelli permessi. Il sistema permette sempre la auto-transizione (rimanere nello stesso stato).
- Se current_status è "Pending Approval":
    - Il next_status può essere solo: Pending Approval, Assigned o Rejected.
- Se current_status è "Assigned":
    - Il next_status può essere solo: Assigned, In Progress, Suspended o Resolved.
- Se current_status è "In Progress":
    - Il next_status può essere solo: In Progress, Suspended o Resolved.
- Se current_status è "Suspended":
    - Il next_status può essere solo: Suspended, In Progress o Resolved.
- Se current_status è "Rejected":
    - Il next_status può essere solo: Rejected (stato finale, non sono ammesse altre uscite).
- Se current_status è "Resolved":
    - Il next_status può essere solo: Resolved (stato finale, non sono ammesse altre uscite).

### Criterion
- current_status

### Predicate
- current_status == "Pending Approval" --> valid state
- current_status == "Assigned" --> valid state
- current_status == "In Progress" --> valid state
- current_status == "Suspended" --> valid state
- current_status == "Rejected" --> valid state
- current_status == "Resolved" --> valid state
- current_status == Null--> invalid type/value

### Criterion
- next_status

### Predicate
- next_status == "Pending Approval" --> valid state
- next_status == "Assigned" --> valid state
- next_status == "In Progress" --> valid state
- next_status == "Suspended" --> valid state
- next_status == "Rejected" --> valid state
- next_status == "Resolved" --> valid state
- next_status == Null --> invalid type/value

### Equivalence Classes
#### Per `current_status`
| EC-ID | Description |
| :--- | :---------- |
|EC1| "Pending Approval"|
|EC2| "Assigned"|
|EC3| "In Progress"|
|EC4| "Suspended"|
|EC5| "Rejected"|
|EC6| "Resolved"|
|EC7| Null |

#### Per `next_status`
| EC-ID | Description |
| :--- | :---------- |
|EC8| "Pending Approval"|
|EC9| "Assigned"|
|EC10| "In Progress"|
|EC11| "Suspended"|
|EC12| "Rejected"|
|EC13| "Resolved"|
|EC14| NUll|

### Combinations of Equivalence Classes
- EC1 * EC7 -> valid
- EC1 * EC8 -> valid
- EC1 * EC9 -> invalid
- EC1 * EC10 -> invalid
- EC1 * EC11 -> valid
- EC1 * EC12 -> invalid

- EC2 * EC7 -> invalid
- EC2 * EC8 -> valid
- EC2 * EC9 -> valid
- EC2 * EC10 -> valid
- EC2 * EC11 -> invalid
- EC2 * EC12 -> valid

- EC3 * EC7 -> invalid
- EC3 * EC8 -> invalid
- EC3 * EC9 -> valid
- EC3 * EC10 -> valid
- EC3 * EC11 -> invalid
- EC3 * EC12 -> valid

- EC4 * EC7 -> invalid
- EC4 * EC8 -> invalid
- EC4 * EC9 -> valid
- EC4 * EC10 -> valid
- EC4 * EC11 -> invalid
- EC4 * EC12 -> valid

- EC5 * EC7 -> invalid
- EC5 * EC8 -> invalid
- EC5 * EC9 -> invalid
- EC5 * EC10 -> invalid
- EC5 * EC11 -> valid
- EC5 * EC12 -> invalid

- EC6 * EC7 -> invalid
- EC6 * EC8 -> invalid
- EC6 * EC9 -> invalid
- EC6 * EC10 -> invalid
- EC6 * EC11 -> invalid
- EC6 * EC12 -> valid

### Test Cases

| TC    | current_status   | next_status       | EC covered | Expected        | Fixture |
|:-------|:------------------|:-------------------|:------------|:-----------------|:---------|
| TC1  | Pending Approval | Pending Approval  | EC1, EC8     | True |//|
| TC2  | Pending Approval | Assigned          | EC1, EC9     | True |//|
| TC3  | Pending Approval | In Progress       | EC1, EC10    | ValidationError |//|
| TC4  | Pending Approval | Suspended         | EC1, EC11    | ValidationError |//|
| TC5  | Pending Approval | Rejected          | EC1, EC12    | True |//|
| TC6  | Pending Approval | Resolved          | EC1, EC13    | ValidationError |//|
| TC7  | Assigned         | Pending Approval  | EC2, EC8     | ValidationError |//|
| TC8  | Assigned         | Assigned          | EC2, EC9     | True |//|
| TC9  | Assigned         | In Progress       | EC2, EC10    | True |//|
| TC10 | Assigned         | Suspended         | EC2, EC11    | True |//|
| TC11 | Assigned         | Rejected          | EC2, EC12    | ValidationError |//|
| TC12 | Assigned         | Resolved          | EC2, EC13    | True |//|
| TC13 | In Progress      | Pending Approval  | EC3, EC8     | ValidationError |//|
| TC14 | In Progress      | Assigned          | EC3, EC9     | ValidationError |//|
| TC15 | In Progress      | In Progress       | EC3, EC10    | True |//|
| TC16 | In Progress      | Suspended         | EC3, EC11    | True |//|
| TC17 | In Progress      | Rejected          | EC3, EC12    | ValidationError |//|
| TC18 | In Progress      | Resolved          | EC3, EC13    | True |//|
| TC19 | Suspended        | Pending Approval  | EC4, EC8     | ValidationError |//|
| TC20 | Suspended        | Assigned          | EC4, EC9     | ValidationError |//|
| TC21 | Suspended        | In Progress       | EC4, EC10    | True |//|
| TC22 | Suspended        | Suspended         | EC4, EC11    | True |//|
| TC23 | Suspended        | Rejected          | EC4, EC12    | ValidationError |//|
| TC24 | Suspended        | Resolved          | EC4, EC13    | True |//|
| TC25 | Rejected         | Pending Approval  | EC5, EC8     | ValidationError |//|
| TC26 | Rejected         | Assigned          | EC5, EC9     | ValidationError |//|
| TC27 | Rejected         | In Progress       | EC5, EC10    | ValidationError |//|
| TC28 | Rejected         | Suspended         | EC5, EC11    | ValidationError |//|
| TC29 | Rejected         | Rejected          | EC5, EC12    | True |//|
| TC30 | Rejected         | Resolved          | EC5, EC13    | ValidationError |//|
| TC31 | Resolved         | Pending Approval  | EC6, EC8     | ValidationError |//|
| TC32 | Resolved         | Assigned          | EC6, EC9     | ValidationError |//|
| TC33 | Resolved         | In Progress       | EC6, EC10    | ValidationError |//|
| TC34 | Resolved         | Suspended         | EC6, EC11    | ValidationError |//|
| TC35 | Resolved         | Rejected          | EC6, EC12    | ValidationError |//|
| TC36 | Resolved         | Resolved          | EC6, EC13    | True |//|
| TC37 | None             | Assigned          | EC7, EC9     | ValidationError |//|
| TC38 | Assigned         | None              | EC2, EC14    | ValidationError |//|
| TC39 | None             | None              | EC7, EC14    | ValidationError |//|

### Note
- Abbiamo valutato di aggiungere i boundary ma non li abbiamo inseriti poichè qualunque valore al di fuori del enum non può essere inserito 
## 4 `participium.services.report_service.ReportService.create_report`

Suggested test file: `test_create_report.py`

Prototype:
`create_report(reporter: User, category_id: int | str | None, title: str | None, description: str | None, latitude: float | str | None, longitude: float | str | None, photos: list[FileStorage], is_anonymous: bool = False) -> Report`

### Requirements

La creazione di un report è considerata valida solo se tutti i dati richiesti rispettano i vincoli definiti. In caso contrario deve essere sollevata un’eccezione `ValidationError`.

- `reporter`:
  - Deve essere un utente autenticato valido.
  - Deve esistere nel sistema (persistito).

- `category_id`:
  - Non deve essere `None`.
  - Deve essere convertibile in un identificatore valido.
  - Deve corrispondere a una categoria esistente.
  - La categoria deve essere attiva.
  - In caso contrario → sollevare `ValidationError`.

- `title`:
  - Non deve essere `None` o vuoto.
  - In caso contrario → sollevare `ValidationError`.

- `description`:
  - Non deve essere `None` o vuoto.
  - In caso contrario → sollevare `ValidationError`.

- `latitude` e `longitude`:
  - Non devono essere `None`.
  - Devono essere convertibili in valori numerici (`float`).
  - Devono rappresentare coordinate valide.
  - In caso contrario → sollevare `ValidationError`.

- `photos`:
  - Devono essere considerate valide solo le entry con `filename` presente.
  - Deve esserci almeno una foto valida.
  - Non possono esserci più di 3 foto valide.
  - In caso contrario → sollevare `ValidationError`.

- `is_anonymous`:
  - Se `True`, il report non deve esporre pubblicamente l’identità del `reporter`.
  - Se `False`, il `reporter` può essere visibile.

- Persistenza:
  - Il report deve essere salvato nel sistema.
  - Il valore restituito deve essere il `Report` aggiornato dopo la persistenza (reload).

- Output:
  - Se tutte le validazioni sono soddisfatte:
    - La funzione restituisce un oggetto `Report` valido e persistito.

### Criterion: `reporter`

#### Predicate

* valid persisted user --> valid

### Criterion: `category_id`

#### Predicate

* active and existing ID --> valid
* missing (`None`) --> invalid
* malformed (e.g., non-numeric string) --> invalid
* unknown (not in DB) --> invalid
* inactive category --> invalid

### Criterion: `title`
#### Predicate

* provided (non-empty string) --> valid
* missing (`None` or empty) --> invalid


### Criterion: `description`

#### Predicate

* provided (non-empty string) --> valid
* missing (`None` or empty) --> invalid

### Criterion: `latitude`

#### Predicate

* valid numeric (float or convertible string) --> valid
* missing (`None`) --> invalid
* non-numeric string --> invalid


### Criterion: `longitude`

#### Predicate

* valid numeric (float or convertible string) --> valid
* missing (`None`) --> invalid
* non-numeric string --> invalid

### Criterion: `photos`

#### Predicate

* contains 1 to 3 valid photos --> valid
* contains 0 valid photos --> invalid
* contains > 3 valid photos --> invalid


### Criterion: `is_anonymous`

#### Predicate

* False --> valid
* True --> valid

### Equivalence Classes

#### Per `reporter`
| EC-ID | Description |
| :--- | :---------- |
| EC1 | Valid persisted user |

#### Per `category_id`
| EC-ID | Description |
| :--- | :---------- |
| EC2 | Valid active category ID |
| EC3 | Missing (`None`) |
| EC4 | Malformed string |
| EC5 | Unknown ID |
| EC6 | Inactive category ID |

#### Per `title`
| EC-ID | Description |
| :--- | :---------- |
| EC7 | Valid string |
| EC8 | Missing (`None` or "") |

#### Per `description`
| EC-ID | Description |
| :--- | :---------- |
| EC9 | Valid string |
| EC10 | Missing (`None` or "") |

#### Per `latitude`
| EC-ID | Description |
| :--- | :---------- |
| EC11 | Valid numeric |
| EC12 | Missing (`None`) |
| EC13 | Non-numeric |

#### Per `longitude`
| EC-ID | Description |
| :--- | :---------- |
| EC14 | Valid numeric |
| EC15 | Missing (`None`) |
| EC16 | Non-numeric |

#### Per `photos`
| EC-ID | Description |
| :--- | :---------- |
| EC17 | 1 to 3 photos |
| EC18 | 0 photos |
| EC19 | > 3 photos |

#### Per `is_anonymous`
| EC-ID | Description |
| :--- | :---------- |
| EC20 | False |
| EC21 | True |

### Combinations of Equivalence Classes

* EC1 × EC2 × EC7 × EC9 × EC11 × EC14 × EC17 × EC20 --> Allowed (Public Report)
* EC1 × EC2 × EC7 × EC9 × EC11 × EC14 × EC17 × EC21 --> Allowed (Anonymous Report)
* EC3 × All valid --> Forbidden
* EC4 × All valid --> Forbidden
* EC5 × All valid --> Forbidden
* EC6 × All valid --> Forbidden
* EC8 × All valid --> Forbidden
* EC10 × All valid --> Forbidden
* EC12 × All valid --> Forbidden
* EC13 × All valid --> Forbidden
* EC15 × All valid --> Forbidden
* EC18 × All valid --> Forbidden
* EC19 × All valid --> Forbidden

### Test Cases

| TC-ID | reporter       | category_id   | title   | description | latitude | longitude | photos        | is_anonymous | Expected        | Fixture                      |
| ----- | -------------- | ------------- | ------- | ----------- | -------- | --------- | ----------------- | ------------ | --------------- | ---------------------------- |
| CR1   | User1 (active) | Valid         | Buca    | Buca grande | 45.0     | 9.0       | [file1]       | False        | Report          | user, cat_active, files(1)   |
| CR2   | User1 (active) | Valid         | Rifiuti | Spazzatura  | 45.0     | 9.0       | [file1, file2, file3]    | True         | Report          | user, cat_active, files(3)   |
| CR3   | User           | None          | Buca    | Buca grande | 45.0     | 9.0       | [file1]       | False        | ValidationError | user, files(1)               |
| CR4   | User           | "abc"         | Buca    | Buca grande | 45.0     | 9.0       | [file1]       | False        | ValidationError | user, files(1)               |
| CR5   | User           | 999 (unknown) | Buca    | Buca grande | 45.0     | 9.0       | [file1]       | False        | ValidationError | user, files(1)               |
| CR6   | User           | 2 (inactive)  | Buca    | Buca grande | 45.0     | 9.0       | [file1]       | False        | ValidationError | user, cat_inactive, files(1) |
| CR7   | User1 (active) | Valid         | None    | Buca grande | 45.0     | 9.0       | [file1]       | False        | ValidationError | user, cat_active, files(1)   |
| CR8   | User1 (active) | Valid         | Buca    | None        | 45.0     | 9.0       | [file1]       | False        | ValidationError | user, cat_active, files(1)   |
| CR9   | User1 (active) | Valid         | Buca    | Buca grande | None     | 9.0       | [file1]       | False        | ValidationError | user, cat_active, files(1)   |
| CR10  | User1 (active) | Valid         | Buca    | Buca grande | invalid  | 9.0       | [file1]       | False        | ValidationError | user, cat_active, files(1)   |
| CR11  | User1 (active) | Valid         | Buca    | Buca grande | 45.0     | None      | [file1]       | False        | ValidationError | user, cat_active, files(1)   |
| CR12  | User1 (active) | Valid         | Buca    | Buca grande | 45.0     | 9.0       | []            | False        | ValidationError | user, cat_active, files(0)   |
| CR13  | User1 (active) | Valid         | Buca    | Buca grande | 45.0     | 9.0       | [file1, file2, file3, file4] | False        | ValidationError | user, cat_active, files(4)   |

#### Boundary
Per `description`
| TC   | a    | Boundary covered  | Expected             |
| ---- | ---: | ----------------- | -------------------- |
|DEB1|""|exact boundary|ValidationError|
|DEB2|" "|immediately above|report|

Per `title`
| TC   | a    | Boundary covered  | Expected             |
| ---- | ---: | ----------------- | -------------------- |
|TTB1|""|exact boundary|ValidationError|
|TTB2|" "|immediately above|report|

Per `latitude`
| TC   | a    | Boundary covered  | Expected             |
| ---- | ---: | ----------------- | -------------------- |
|TCB1|""|exact boundary|ValidationError|
|TCB2|" "|immediately above|report|

Per `longitude`
| TC   | a    | Boundary covered  | Expected             |
| ---- | ---: | ----------------- | -------------------- |
|TCB1|""|exact boundary|ValidationError|
|TCB2|" "|immediately above|report|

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
