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
| TC-01 | report_con_destinatario | sender_non_autorizzato | "  Messaggio di prova" | AuthorizationError | Sender non autorizzato | EC1, EC4, EC6 |
| TC-02 | report_con_destinatario | sender_autorizzato | "" | ValidationError | Report con almeno un destinatario, sender autorizzato e body vuoto | EC1, EC3, EC5 |
| TC-03 | report_senza_destinatari | sender_autorizzato | "  Messaggio di prova" | ValidationError | Report senza destinatari, sender autorizzato e body non vuoto | EC2, EC3, EC6 |
| TC-04 | report_con_destinatario | sender_autorizzato | "  Messaggio di prova" | Message | report con almeno un destinatario, sender autorizzato e body non vuoto | EC1, EC3, EC6 |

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
- password rispetto a password_hash

### Predicate
- password corrisponde a password_hash --> valid  
- password non corrisponde a password_hash --> invalid  

### Equivalence Classes
- EC1: match tra password-password_hash  
- EC2: non match tra password-password_hash  

---

| TC-ID | password | password_hash | Expected | Fixture | EC-covered |
| :---- | :------- | :------------ | :------- | :------ | :--------- |
| TC-01 | "correct_password" | hash("correct_password") | True | hash valido generato a partire da "correct_password" | EC2, EC4, EC5 |
| TC-02 | "wrong_password" | hash("correct_password")| False | hash valido generato a partire da "correct_password", no match | EC2, EC4, EC6 |

---

### Boundary: password
Qui il confine è tra password vuota e non vuota.

| TC-ID | password | password_hash | Boundary covered | Expected |
| :---- | :------- | :------------ | :--------------- | :------- |
| B-01 | "" | hash("password")| exact boundary | False |
| B-02 | "a" | hash("a") | immediately above | True |

Per la stringa vuota non ha senso controllare il boundary immediately below.

---

### Boundary: password_hash
Qui il confine è tra hash vuoto e non vuoto.

| TC-ID | password | password_hash | Boundary covered | Expected |
| :---- | :------- | :------------ | :--------------- | :------- |
| B-03 | "password" | "" | exact boundary | False |
| B-04 | "password" | hash("password") | immediately above | True |

Per la stringa vuota non ha senso controllare il boundary immediately below.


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
| CN-01 | User | NotificationType | Title | Body | Report | Notification Object | Valid User and Report Inserted |
| CN-02 | User | NotificationType | Title | Body | None | Notification Object | Valid User and Report not Inserted |
| CN-03 | None  | NotificationType | Title | Body | Report | None | None User Provided and Report Inserted |
| CN-04 | None  | NotificationType | Title | Body | None | None | None User Provided and No Report Inserted |
| CN-05 | User  | NotificationType | Title | Body | Report | No Exception Raised | Valid User and Report Inserted |

## Additional Notes
### Requirements
R1: If user is not None, a Notification object must be returned.
R2: If user is None, None must be returned.
R3: No domain exception is propagated from the method, regardless of input.
R4: Email delivery failures, if any, are internally swallowed and must not propagate.

### Criterion: `user`
#### Predicate
- user is a valid persisted User → Notification returned
- user is None → None returned

### Criterion: `report`
#### Predicate
- report is a valid persisted Report → Notification linked to report
- report is None → Notification not linked to any report

### Equivalence Classes
#### Per `user`
- EC1: valid persisted User
- EC2: None

#### Per `report`
- EC3: valid persisted Report
- EC4: None

### Boundary Cases
There are no meaningful numeric or string boundaries for this function. The only boundary is the None / non-None distinction on user and report, which is already covered by the equivalence classes.

### Combinations of Equivalence Classes
Using Each Choice coverage (2 criteria, 2 values each — all combinations are meaningful):

- EC1 × EC3 → Notification linked to report
- EC1 × EC4 → Notification with no linked report
- EC2 × EC3 → None (user is None, report irrelevant)
- EC2 × EC4 → None (user is None, no report)

## 10 `participium.services.user_service.UserService.update_profile`

Suggested test file: `test_update_profile.py`

Prototype: `update_profile(user: User, username: str | None = None, first_name: str | None = None, last_name: str | None = None, email_notifications_enabled: bool | None = None, profile_picture: FileStorage | None = None) -> User`

| TC-ID | user | username | first_name | last_name | email_notifications_enabled | profile_picture | Expected | Fixture |
| :---- | :--- | :------- | :--------- | :-------- | :-------------------------- | :-------------- | :------- | :------ |
| UP-01 | User | None | None | None | None | None | User with no changes | The user profile is existing but no fields are being updated |
| UP-02 | User | New Unique Username | None | None | None | None | Updated User | The user profile is existing and the username is not already taken |
| UP-03 | User | Already Taken Username | None | None | None | None | ValidationError | The user profile is existing but the username inserted is already taken |
| UP-04 | User | None | "Mario" | None | None | None | Updated User | The user profile is existing and the first name is being updated |
| UP-05 | User | None | None | "Rossi" | None | None | Updated User | The user profile is existing and the last name is being updated |
| UP-06 | User | None | None | None | False | None | Updated User | The user profile is existing and email notifications are being disabled |
| UP-07 | User | None | None | None | True | None | Updated User | The user profile is existing and email notifications are being enabled |
| UP-08 | User | None | None | None | None | Valid FileStorage | Updated User | The user profile is existing and a new profile picture is being uploaded |
| UP-09 | User | New Unique Username | "Mario" | "Rossi" | True | Valid FileStorage | Updated User | The user profile is existing and all fields are being updated with valid values |

## Additional Notes
### Requirements
- R1: The method returns the updated User with all non-None fields applied.
- R2: Fields passed as None are not modified — the original value is preserved.
- R3: Raises ValidationError if username is already used by another account.

### Criterion: username
#### Predicate
- username is None → field not updated
- username is a string not taken by any other account → valid, field updated
- username is a string already taken by another account → invalid, ValidationError

### Criterion: first_name
#### Predicate
- first_name is None → field not updated
- first_name is a non-empty string → valid, field updated

### Criterion: last_name
#### Predicate
- last_name is None → field not updated
- last_name is a non-empty string → valid, field updated

### Criterion: email_notifications_enabled
#### Predicate
- email_notifications_enabled is None → field not updated
- email_notifications_enabled is True → notifications enabled
- email_notifications_enabled is False → notifications disabled

### Criterion: profile_picture
#### Predicate
- profile_picture is None → field not updated
- profile_picture is a valid FileStorage → valid, picture updated

### Equivalence Classes
#### Per username
- EC1: None
- EC2: unique new username
- EC3: already taken username

#### Per first_name
- EC4: None
- EC5: valid string

#### Per last_name
- EC6: None
- EC7: valid string

#### Per email_notifications_enabled
- EC8: None
- EC9: True
- EC10: False

#### Per profile_picture
- EC11: None
- EC12: valid FileStorage

### Boundary Cases
There are no meaningful numeric or string boundaries for this function. The only boundaries are the None / non-None distinctions on each optional parameter, already covered by the equivalence classes. The boolean email_notifications_enabled has only two valid values (True / False), both covered by EC9 and EC10

### Combinations of Equivalence Classes
Using Base Choice coverage with EC1, EC4, EC6, EC8, EC11 as the base choice for each criterion:
- EC1 × EC4 × EC6 × EC8 × EC11 → user unchanged (R1, R2)
- EC2 × EC4 × EC6 × EC8 × EC11 → username updated (R1, R2)
- EC3 × EC4 × EC6 × EC8 × EC11 → ValidationError (R3)
- EC1 × EC5 × EC6 × EC8 × EC11 → first name updated (R1, R2)
- EC1 × EC4 × EC7 × EC8 × EC11 → last name updated (R1, R2)
- EC1 × EC4 × EC6 × EC9 × EC11 → notifications enabled (R1, R2)
- EC1 × EC4 × EC6 × EC10 × EC11 → notifications disabled (R1, R2)
- EC1 × EC4 × EC6 × EC8 × EC12 → profile picture updated
- EC2 × EC5 × EC7 × EC9 × EC12 → all fields updated (R1, R2)

