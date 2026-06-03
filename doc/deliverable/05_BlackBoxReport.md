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

### NOTE AGGIUNTIVE: Boundary Cases
- Per le stringhe non possiamo rappresentare valori inferiori alla stringa vuota o al valore nullo, quindi abbiamo scelto di considerare solo il caso esatto.

## 2 `participium.core.utils.parse_date`

Suggested test file: `test_parse_date.py`

Prototype: `parse_date(value: str | None) -> datetime | None`

### Requirements
- Eseguire il parsing di una data in formato ISO-8601.
- Se la data non è rappresentata in un formato valido, viene lanciata un'eccezione.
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
| TC01 | "2026-01-01" | datetime | // |
| TC02 | "InvalidDate" | ValueError | // |
| TC03 | None | None | // |

### NOTE AGGIUNTIVE: Boundary Cases
- Ci si aspetta che non sia necessario testare il funzionamento della libreria datetime (non vengono eseguiti test sulle diverse rappresentazioni valide di una data in formato ISO-8601)
- I boundary non sono stati analizzati perchè qualsiasi boundary relativa a value equivale ad una data non valida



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
- current_status == "Pending Approval" --> stato valido
- current_status == "Assigned" --> stato valido
- current_status == "In Progress" --> stato valido
- current_status == "Suspended" --> stato valido
- current_status == "Rejected" --> stato valido
- current_status == "Resolved" --> stato valido

### Criterion
- next_status

### Predicate
- next_status == "Pending Approval" --> stato valido
- next_status == "Assigned" --> stato valido
- next_status == "In Progress" --> stato valido
- next_status == "Suspended" --> stato valido
- next_status == "Rejected" --> stato valido
- next_status == "Resolved" --> stato valido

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

#### Per `next_status`
| EC-ID | Description |
| :--- | :---------- |
|EC7| "Pending Approval"|
|EC8| "Assigned"|
|EC9| "In Progress"|
|EC10| "Suspended"|
|EC11| "Rejected"|
|EC12| "Resolved"|

### Equivalence Classes
- EC1 * EC7 -> valido
- EC1 * EC8 -> valido
- EC1 * EC9 -> invalido
- EC1 * EC10 -> invalido
- EC1 * EC11 -> valido
- EC1 * EC12 -> invalido

- EC2 * EC7 -> invalido
- EC2 * EC8 -> valido
- EC2 * EC9 -> valido
- EC2 * EC10 -> valido
- EC2 * EC11 -> invalido
- EC2 * EC12 -> valido

- EC3 * EC7 -> invalido
- EC3 * EC8 -> invalido
- EC3 * EC9 -> valido
- EC3 * EC10 -> valido
- EC3 * EC11 -> invalido
- EC3 * EC12 -> valido

- EC4 * EC7 -> invalido
- EC4 * EC8 -> invalido
- EC4 * EC9 -> valido
- EC4 * EC10 -> valido
- EC4 * EC11 -> invalido
- EC4 * EC12 -> valido

- EC5 * EC7 -> invalido
- EC5 * EC8 -> invalido
- EC5 * EC9 -> invalido
- EC5 * EC10 -> invalido
- EC5 * EC11 -> valido
- EC5 * EC12 -> invalido

- EC6 * EC7 -> invalido
- EC6 * EC8 -> invalido
- EC6 * EC9 -> invalido
- EC6 * EC10 -> invalido
- EC6 * EC11 -> invalido
- EC6 * EC12 -> valido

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

### NOTE AGGIUNTIVE: Boundary Cases
- Abbiamo ragionato se aggiungere o meno i boundary/classi di equivalenza per i valori nulli (None) o per tipi non validi (es. stringhe arbitrarie). Abbiamo deciso di escluderli dai Test Case. La firma del metodo (current_status: ReportStatus, next_status: ReportStatus) impone in modo rigoroso l'utilizzo dell'enum. Passare tipi non validi causa una violazione a runtime (AttributeError durante la formattazione del messaggio di errore) imputabile alla natura del linguaggio Python, non a un difetto della logica di validazione del workflow. Pertanto, abbiamo scelto di non includere test per questi casi, concentrandoci invece sui valori validi e sulle transizioni consentite o non consentite tra di essi.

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

* utente persistente e valido --> valido

### Criterion: `category_id`

#### Predicate

* ID esistente e valido --> valido
* Mancante (`None`) --> invalido
* Mal formattato (e.g., Stringa non numerica) --> invalido
* Sconosciuto (non presente in DB) --> invalido
* categoria inattiva --> invalido

### Criterion: `title`
#### Predicate

* fornito (Stringa non vuota) --> valido
* mancante (`None` o vuota) --> invalido


### Criterion: `description`

#### Predicate

* fornito (Stringa non vuota) --> valido
* mancante (`None` o vuota) --> invalido

### Criterion: `latitude`

#### Predicate

* valore numerico valido (float o stringa convertibile) --> valido
* mancante (`None`) --> invalido
* stringa non numerica --> invalido


### Criterion: `longitude`

#### Predicate

* valore numerico valido (float o stringa convertibile) --> valido
* mancante (`None`) --> invalido
* stringa non numerica --> invalido

### Criterion: `photos`

#### Predicate

* contiene 1-3 foto valide --> valido
* contiene 0 foto valide --> invalido
* contiene > 3 foto valide --> invalido


### Criterion: `is_anonymous`

#### Predicate

* False --> valido
* True --> valido

### Equivalence Classes

#### Per `reporter`
| EC-ID | Description |
| :--- | :---------- |
| EC1 | Utente persistente e valido |

#### Per `category_id`
| EC-ID | Description |
| :--- | :---------- |
| EC2 | ID categoria valido e attivo |
| EC3 | Mancante (`None`) |
| EC4 | Stringa mal formattata |
| EC5 | ID sconosciuto |
| EC6 | ID categoria inattiva |

#### Per `title`
| EC-ID | Description |
| :--- | :---------- |
| EC7 | Stringa valida |
| EC8 | Mancante (`None` or "") |

#### Per `description`
| EC-ID | Description |
| :--- | :---------- |
| EC9 | Stringa valida |
| EC10 | Mancante (`None` or "") |

#### Per `latitude`
| EC-ID | Description |
| :--- | :---------- |
| EC11 | Valore numerico valido |
| EC12 | Mancante (`None`) |
| EC13 | Stringa non numerica |

#### Per `longitude`
| EC-ID | Description |
| :--- | :---------- |
| EC14 | Valore numerico valido |
| EC15 | Mancante (`None`) |
| EC16 | Stringa non numerica |

#### Per `photos`
| EC-ID | Description |
| :--- | :---------- |
| EC17 | 1-3 foto valide |
| EC18 | 0 foto valide |
| EC19 | > 3 foto valide |

#### Per `is_anonymous`
| EC-ID | Description |
| :--- | :---------- |
| EC20 | False |
| EC21 | True |

### Equivalence Classes

* EC1 × EC2 × EC7 × EC9 × EC11 × EC14 × EC17 × EC20 --> Permesso (Report Pubblico)
* EC1 × EC2 × EC7 × EC9 × EC11 × EC14 × EC17 × EC21 --> Permesso (Report Anonimo)
* EC3 × tutto valido --> Non permesso
* EC4 × tutto valido --> Non permesso
* EC5 × tutto valido --> Non permesso
* EC6 × tutto valido --> Non permesso
* EC8 × tutto valido --> Non permesso
* EC10 × tutto valido --> Non permesso
* EC12 × tutto valido --> Non permesso
* EC13 × tutto valido --> Non permesso
* EC15 × tutto valido --> Non permesso
* EC18 × tutto valido --> Non permesso
* EC19 × tutto valido --> Non permesso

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
|TCB2|"0"|immediately above|report|

Per `longitude`
| TC   | a    | Boundary covered  | Expected             |
| ---- | ---: | ----------------- | -------------------- |
|TCB1|""|exact boundary|ValidationError|
|TCB2|"0"|immediately above|report|

# NOTE AGGIUNTIVE: Boundary Cases
- Abbiamo considerato i boundary per le stringhe (title e description) e per i campi latitude e longitude, per i casi di stringa non covertibile in numero, considerando come caso
limite la stringa vuota, essendo il caso più vicino a una stringa numerica covertibile (es. "0"). Non abbiamo considerato i boundary per il numero di foto, poiché già opportunamente trattato nei criteri di equivalenza.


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

- `report_id` identifica un report esistente → valido
- `report_id` non identifica un report esistente → invalido

### Criterion

- `operator`

#### Predicate

- `operator` è un admin → valido
- `operator` è un operatore assegnato alla categoria del report → valido
- `operator` è un operatore non assegnato alla categoria del report → invalido
- `operator` non è autorizzato a aggiornare gli stati → invalido

### Criterion

- `next_status_value`

#### Predicate

- `next_status_value` è uno dei valori di stato consentiti → valido
- `next_status_value` non è uno dei valori di stato consentiti → invalido

Stati validi:
- `Pending Approval`
- `Assigned`
- `In Progress`
- `Suspended`
- `Rejected`
- `Resolved`

### Criterion

- `current_status -> next_status_value`

#### Predicate

- transizione ammessa dal workflow → valido
- transizione non ammessa dal workflow → invalido

Transizioni consentite:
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

- `La nota è presente e non vuota` -> valido
- `La nota è mancante o vuota` -> valido


### Equivalence Classes
| EC-ID | Description                                           |
| ----- | ----------------------------------------------------- |
| EC1   | Report Esistente                                      |
| EC2   | Report Non Esistente                                  |
| EC3   | Admin                                                 |
| EC4   | Operatore della stessa categoria                      |
| EC5   | Operatore di una categoria diversa                    |
| EC6   | Utente Non Autorizzato                                |
| EC7   | Valore di Stato Valido                                |
| EC8   | Valore di Stato Non Valido                            |
| EC9   | Transizione Consentita                                |
| EC10  | Transizione Non Consentita                            |
| EC11  | Nota presente e non vuota                             |
| EC12  | Nota mancante o vuota                                 |

### Equivalence classes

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
| US1 | esistente | admin | `Assigned` | `None` | report aggiornato | report esistente in `Pending Approval`, admin user |
| US2 | esistente | same-category operator | `In Progress` | `Working on it` | report aggiornato | report esistente in `Assigned`, operatore assegnato alla stessa categoria |
| US3 | non-esistente | admin | `Assigned` | `None` | `NotFoundError` | nessun report con l'ID specificato |
| US4 | esistente | different-category operator | `In Progress` | `None` | `AuthorizationError` | report esistente, operatore assegnato a una categoria diversa |
| US5 | esistente | citizen | `Assigned` | `None` | `AuthorizationError` | report esistente, ma lo user è il cittadino |
| US6 | esistente | admin | `INVALID_STATUS` | `None` | `ValidationError` | report esistente, ma lo user è l'admin |
| US7 | esistente | admin | `Resolved` | `None` | `ValidationError` | report esistente attualmente in `Pending Approval` |
| US8 | esistente | admin | `Rejected` | `Duplicate report` | report aggiornato | report esistente attialmente in `Pending Approval`, lo user è l'admin |
| US9 | esistente | admin | `Rejected` | `None` | `ValidationError` | report esistente attualmente in `Pending Approval`, lo user è l'admin |

### Boundary: valori di stato e note

| TC-ID | current_status | next_status_value | note | Boundary covered | Expected |
| :---- | :------------- | :---------------- | :--- | :--------------- | :------- |
| USB1 | `Pending Approval` | `Assigned` | `None` | valore dello stato valido | success |
| USB2 | `Pending Approval` | `INVALID` | `None` | valore dello stato non valido | `ValidationError` |
| USB3 | `Pending Approval` | `None` | `None` | valore dello stato null | `ValidationError` |
| USB4 | `Pending Approval` | `Rejected` | `"r"` | nota di rifiuto minima non vuota | success |
| USB5 | `Pending Approval` | `Rejected` | `""` | nota di rifiuto vuota | `ValidationError` |
| USB6 | `Pending Approval` | `Rejected` | `None` | nota di rifiuto null | `ValidationError` |

# NOTE AGGIUNTIVE: Boundary Cases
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

- `category_id is None` → nesun filtro per categoria
- `category_id` identifica una categoria esistente con segnalazioni pubbliche corrispondenti → risultato filtrato valido
- `category_id` non identifica alcuna segnalazione pubblica corrispondente → risultato vuoto valido

### Criterion

- `status`

#### Predicate

- `status is None` → nesun filtro per stato
- `status` è uno stato di segnalazione valido con segnalazioni pubbliche corrispondenti → risultato filtrato valido
- `status` è uno stato di segnalazione valido senza corrispondenze → risultato vuoto valido

### Criterion

- `date_from`

#### Predicate

- `date_from is None` → nessun limite inferiore
- `date_from` è fornito e le segnalazioni corrispondenti esistono in quella data o successivamente → risultato filtrato valido
- `date_from` è fornito e nessuna segnalazione soddisfa il criterio → risultato vuoto valido

### Criterion

- `date_to`

#### Predicate

- `date_to is None` → nessun limite superiore
- `date_to` è fornito e le segnalazioni corrispondenti esistono in quella data o precedentemente → risultato filtrato valido
- `date_to` è fornito e nessuna segnalazione soddisfa il criterio → risultato vuoto valido

### Criterion

- intervallo tra `date_from` e `date_to`

#### Predicate

- entrambi omessi → nessun filtro per data
- intervallo valido con corrispondenze → risultato filtrato valido
- intervallo valido senza corrispondenze → risultato vuoto valido
- `date_from > date_to` → intervallo logico non valido, comportamento atteso da verificare dall'implementazione

### Criterion

- `sort`

#### Predicate

- `sort == "desc"` → ordinamento decrescente valido
- `sort == "asc"` → ordinamento crescente valido

### Equivalence Classes

| EC-ID | Description                                                                |
| ----- | -------------------------------------------------------------------------- |
| EC1   | `category_id` è `None`                                                    |
| EC2   | Categoria esistente con risultati corrispondenti                            |
| EC3   | Categoria senza corrispondenze / categoria non esistente che produce un risultato vuoto |
| EC4   | `status` è `None`                                                         |
| EC5   | Stato valido con risultati corrispondenti                                     |
| EC6   | Stato valido senza risultati corrispondenti                                  |
| EC7   | `date_from` è `None`                                                      |
| EC8   | Limite inferiore valido con risultati corrispondenti                        |
| EC9   | Limite inferiore valido senza risultati corrispondenti                       |
| EC10  | `date_to` è `None`                                                        |
| EC11  | Limite superiore valido con risultati corrispondenti                        |
| EC12  | Limite superiore valido senza risultati corrispondenti                       |
| EC13  | Nessun intervallo specificato                                                      |
| EC14  | Intervallo valido con risultati corrispondenti                                       |
| EC15  | Intervallo valido senza risultati corrispondenti                                    |
| EC16  | Intervallo logico non valido (`date_from > date_to`)                           |
| EC17  | `sort = "desc"`                                                            |
| EC18  | `sort = "asc"`                                                             |
| EC19  | valore di ordinamento non valido o non supportato                                          |


### Equivalence classes
Dato che la funzione supporta più filtri opzionali, le combinazioni devono coprire il comportamento di filtraggio e ordinamento.

- `EC1 × EC4 × EC13 × EC17` → tutti i report pubblici, ordinamento decrescente → valido
- `EC2 × EC4 × EC13 × EC17` → filtro solo per categoria → valido
- `EC1 × EC5 × EC13 × EC17` → filtro solo per stato → valido
- `EC2 × EC5 × EC13 × EC17` → filtro per categoria e stato → valido
- `EC1 × EC4 × EC14 × EC17` → intervallo di date con corrispondenze → valido
- `EC1 × EC4 × EC15 × EC17` → intervallo di date senza corrispondenze → valido (lista vuota)
- `EC1 × EC4 × EC13 × EC18` → ordinamento crescente → valido
- `EC3 × EC4 × EC13 × EC17` → risultato vuoto a causa del filtro di categoria → valido (lista vuota)
- `EC1 × EC6 × EC13 × EC17` → risultato vuoto a causa del filtro di stato → valido (lista vuota)
- `EC16` → `date_from > date_to` → intervallo logico non valido → comportamento definito dall'implementazione

| TC-ID | category_id | status | date_from | date_to | sort | Expected | Fixture |
| :---- | :---------- | :----- | :-------- | :------ | :--- | :------- | :------ |
| PR1 | `None` | `None` | `None` | `None` | `desc` | tutti i report pubblici, i più recenti per primi | dataset con più report pubblici in date differenti |
| PR2 | categoria valida con corrispondenze | `None` | `None` | `None` | `desc` | solo report della categoria selezionata | dataset con più report nella categoria selezionata |
| PR3 | `None` | stato valido con corrispondenze | `None` | `None` | `desc` | solo report dello stato selezionato | dataset con più report nello stato selezionato |
| PR4 | category valida con corrispondenze | status valido con corrispondenze | `None` | `None` | `desc` | solo report che corrispondono a entrambi i filtri | dataset con combinazioni di categoria e stato |
| PR5 | `None` | `None` | limite inferiore valido con corrispondenze | `None` | `desc` | solo report successivi al limite inferiore | dataset con report successivi al limite inferiore |
| PR6 | `None` | `None` | `None` | limite superiore valido con corrispondenze | `desc` | solo report precedenti al limite superiore | dataset con report precedenti al limite superiore |
| PR7 | `None` | `None` | limite inferiore valido con corrispondenze | limite superiore valido con corrispondenze | `desc` | report corrispondenze all'interno dell'intervallo | dataset con report all'interno dell'intervallo |
| PR8 | `None` | `None` | `None` | `None` | `asc` | tutti i report pubblici, i meno recenti per primi | dataset con più report pubblici in date differenti |
| PR9 | category valida senza corrispondenze | `None` | `None` | `None` | `desc` | empty list | dataset senza report nella categoria selezionata |
| PR10 | `None` | status valido senza corrispondenze | `None` | `None` | `desc` | empty list | dataset con nessun report nello stato selezionato |
| PR11 | `None` | `None` | limite inferiore valido senza corrispondenze | limite superiore valido senza corrispondenze | `desc` | empty list | dataset completamente fuori dall'intervallo selezionato |
| PR12 | `None` | `None` | data successiva | data precedente | `desc` | lista vuota | dataset con report pubblici multipli |

### Boundary: `date_from`

| TC-ID | date_from | Report creation date | Boundary covered | Expected |
| :---- | :-------- | :------------------- | :--------------- | :------- |
| PRB1 | `2026-04-10` | `2026-04-10` | exact lower boundary | incluso |
| PRB2 | `2026-04-10` | `2026-04-11` | immediately above | incluso |
| PRB3 | `2026-04-10` | `2026-04-09` | immediately below | escluso |

### Boundary: `date_to`

| TC-ID | date_to | Report creation date | Boundary covered | Expected |
| :---- | :------ | :------------------- | :--------------- | :------- |
| PRB4 | `2026-04-10` | `2026-04-10` | exact upper boundary | incluso |
| PRB5 | `2026-04-10` | `2026-04-09` | immediately below | incluso |
| PRB6 | `2026-04-10` | `2026-04-11` | immediately above | escluso |

### Boundary: `sort`

| TC-ID | sort | Boundary covered | Expected |
| :---- | :--- | :--------------- | :------- |
| PRB7 | `"desc"` | valore accettato esatto | ordinamento decrescente |
| PRB8 | `"asc"` | valore accettato alternativo | ordinamento crescente |
| PRB9 | `"DESC"` | valore al di fuori dell'insieme accettato | ordinamento decrescente |

# NOTE AGGIUNTIVE: Boundary Cases
- Per i boundary di `date_from` e `date_to`, il confine è rappresentato dalla data di creazione del report, verificando l'inclusione o esclusione in base alla posizione rispetto a questa data.
- Per il boundary di `sort`, abbiamo incluso un caso con un valore non esattamente previsto ma che potrebbe essere accettato (ad esempio, "DESC" invece di "desc") per verificare se l'implementazione è case-sensitive o se gestisce valori simili in modo flessibile.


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
- La conversazione associata al report ha almeno un destinatario --> valido  
- La conversazione associata al report non ha destinatari --> invalido  

### Equivalence Classes
- EC1: La conversazione associata al report ha almeno un destinatario  
- EC2: La conversazione associata al report non ha destinatari  

---

### Criterion
- sender

### Predicate
- Il sender può accedere al thread della conversazione --> valido
- Il sender non può accedere al thread della conversazione --> invalido  

### Equivalence Classes
- EC3: Il sender può accedere al thread  
- EC4: Il sender non può accedere al thread  

---

### Criterion
- body

### Predicate
- Il body, dopo il trimming, non è vuoto --> valido
- Il body, dopo il trimming, è vuoto o composto solo da spazi --> invalido  

### Equivalence Classes
- EC5: Il body, dopo il trimming, è vuoto o composto solo da spazi  
- EC6: Il body, dopo il trimming, non è vuoto  

---

### Equivalence classes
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

### NOTE AGGIUNTIVE: Boundary Cases
- Per il boundary di `body`, abbiamo considerato il confine tra un messaggio vuoto (dopo un eventuale trimming) e un messaggio non vuoto, includendo anche il caso di un messaggio composto solo da spazi, che dovrebbe essere trattato come vuoto.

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
- password corrisponde a password_hash --> valido  
- password non corrisponde a password_hash --> invalido  

### Equivalence Classes
- EC1: match tra password-password_hash  
- EC2: non match tra password-password_hash  

---

| TC-ID | password | password_hash | Expected | Fixture | EC-covered |
| :---- | :------- | :------------ | :------- | :------ | :--------- |
| TC-01 | "correct_password" | hash("correct_password") | True | hash valido generato a partire da "correct_password" | EC1, EC4, EC5 |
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

### NOTE AGGIUNTIVE: Boundary Cases
- Per i boundary di `password` e `password_hash`, abbiamo considerato il confine tra stringa vuota e non vuota, poiché una stringa vuota rappresenta un caso limite significativo in questo contesto, mentre il confine immediately below non è rappresentabile, in quanto non è possibile avere una stringa negativa.

## 9 `participium.services.notification_service.NotificationService.create_notification`

Suggested test file: `test_create_notification.py`

Prototype: `create_notification(user: User | None, notification_type: NotificationType, title: str, body: str, report: Report | None = None) -> Notification | None`

| TC-ID | user | notification_type | title | body | report | Expected | Fixture |
| :---- | :--- | :---------------- | :---- | :--- | :----- | :------- | :------ |
| CN-01 | User | NotificationType | Title | Body | Report | Notification Object | utente valido e report inserito |
| CN-02 | User | NotificationType | Title | Body | None | Notification Object | utente valido e report non inserito |
| CN-03 | None  | NotificationType | Title | Body | Report | None | nessun utente fornito e report inserito |
| CN-04 | None  | NotificationType | Title | Body | None | None | nessun utente fornito e nessun report inserito |
| CN-05 | User  | NotificationType | Title | Body | Report | No Exception Raised | utente valido e report inserito |

## Note
### Requirements
R1: se l'utente è fornito (non None), deve essere restituito un oggetto Notification. 
R2: se l'utente è None, deve essere restituito None.
R3: Nessuna eccezione di dominio è propagata dal metodo, indipendentemente dall'input.
R4: Gli errori di consegna dell'email, se presenti, sono internamente ignorati e non devono essere propagati.

### Criterion: `user`
#### Predicate
- user è un utente valido e persistente → viene restituito un oggetto Notification
- user è None → viene restituito None

### Criterion: `report`
#### Predicate
- report è un Report valido e persistente → viene creato un oggetto Notification associato al report
- report è None → viene creato un oggetto Notification senza associazione a report

### Equivalence Classes
#### Per `user`
- EC1: utente valido e persistente
- EC2: None

#### Per `report`
- EC3: report valido e persistente
- EC4: None

### NOTE AGGIUNTIVE: Boundary Cases
Non ci sono boundary significativi per questa funzione. Gli unici casi che potrebbero rientrare nel concetto di boundary sono il caso None/non-None per user e report, ma questi sono già interamenti coperti dalle equivalence classes.

### Combinations of Equivalence Classes
Dato che la funzione ha più input, è significativo considerare le combinazioni di equivalence classes per verificare il comportamento in scenari diversi.

- EC1 × EC3 → Notification associata al report
- EC1 × EC4 → Notification senza associazione a report
- EC2 × EC3 → None (l'utente è None, il report è irrilevante)
- EC2 × EC4 → None (l'utente è None, nessun report)

## 10 `participium.services.user_service.UserService.update_profile`

Suggested test file: `test_update_profile.py`

Prototype: `update_profile(user: User, username: str | None = None, first_name: str | None = None, last_name: str | None = None, email_notifications_enabled: bool | None = None, profile_picture: FileStorage | None = None) -> User`

| TC-ID | user | username | first_name | last_name | email_notifications_enabled | profile_picture | Expected | Fixture |
| :---- | :--- | :------- | :--------- | :-------- | :-------------------------- | :-------------- | :------- | :------ |
| UP-01 | User | None | None | None | None | None | utente senza modifiche | il profilo utente esiste ma nessun campo viene aggiornato |
| UP-02 | User | Nuovo username unico | None | None | None | None | utente aggiornato | il profilo utente esiste e lo username è unico (non ancora preso) |
| UP-03 | User | username già preso | None | None | None | None | ValidationError | il profilo utente esiste ma lo username è già preso |
| UP-04 | User | None | "Mario" | None | None | None | utente aggiornato | il profilo utente esiste e il nome viene aggiornato |
| UP-05 | User | None | None | "Rossi" | None | None | utente aggiornato | il profilo utente esiste e il cognome viene aggiornato |
| UP-06 | User | None | None | None | False | None | utente aggiornato | il profilo utente esiste e le notifiche email vengono disattivate |
| UP-07 | User | None | None | None | True | None | utente aggiornato | il profilo utente esiste e le notifiche email vengono attivate |
| UP-08 | User | None | None | None | None | Valid FileStorage | utente aggiornato | il profilo utente esiste e viene caricata una nuova immagine del profilo |
| UP-09 | User | New Unique Username | "Mario" | "Rossi" | True | Valid FileStorage | utente aggiornato | il profilo utente esiste e tutti i campi vengono aggiornati con valori validi |

## Note
### Requirements
- R1: Il metodo restituisce l'utente aggiornato con tutti i campi non None applicati.
- R2: I campi passati come None non sono modificati —> viene preservato il valore originale.
- R3: Solleva ValidationError se lo username è già utilizzato da un altro account.

### Criterion: username
#### Predicate
- username è None → campo non aggiornato, viene preservato lo username originale
- username è una stringa non utilizzata da alcun altro account → valido, campo aggiornato
- username è una stringa già utilizzata da un altro account → invalido, ValidationError

### Criterion: first_name
#### Predicate
- first_name è None → campo non aggiornato
- first_name è una stringa non vuota → valido, campo aggiornato

### Criterion: last_name
#### Predicate
- last_name è None → campo non aggiornato
- last_name è una stringa non vuota → valido, campo aggiornato

### Criterion: email_notifications_enabled
#### Predicate
- email_notifications_enabled è None → campo non aggiornato
- email_notifications_enabled è True → notifiche abilitate
- email_notifications_enabled è False → notifiche disabilitate

### Criterion: profile_picture
#### Predicate
- profile_picture è None → campo non aggiornato
- profile_picture è una valida FileStorage → valido, immagine aggiornata

### Equivalence Classes
#### Per username
- EC1: None
- EC2: nuovo username unico
- EC3: username già preso

#### Per first_name
- EC4: None
- EC5: stringa valida

#### Per last_name
- EC6: None
- EC7: stringa valida

#### Per email_notifications_enabled
- EC8: None
- EC9: True
- EC10: False

#### Per profile_picture
- EC11: None
- EC12: FileStorage valido

### NOTE AGGIUNTIVE: Boundary Cases
Non ci sono boundary significativi per questa funzione. Gli unici casi che potrebbero rientrare nel concetto di boundary sono il caso None/non-None per ogni campo, ma questi sono già interamente coperti dalle equivalence classes. Il booleano email_notifications_enabled invece ha solo due valori validi (True/False), entrambi coperti da EC9 e EC10.

### Combinations of Equivalence Classes
Copertura di tutte le combinazioni di equivalence classes per verificare il comportamento in scenari diversi.
- EC1 × EC4 × EC6 × EC8 × EC11 → utente invariato (R1, R2)
- EC2 × EC4 × EC6 × EC8 × EC11 → username aggiornato (R1, R2)
- EC3 × EC4 × EC6 × EC8 × EC11 → ValidationError (R3)
- EC1 × EC5 × EC6 × EC8 × EC11 → nome aggiornato (R1, R2)
- EC1 × EC4 × EC7 × EC8 × EC11 → cognome aggiornato (R1, R2)
- EC1 × EC4 × EC6 × EC9 × EC11 → notifiche abilitate (R1, R2)
- EC1 × EC4 × EC6 × EC10 × EC11 → notifiche disabilitate (R1, R2)
- EC1 × EC4 × EC6 × EC8 × EC12 → immagine del profilo aggiornata (R1, R2)
- EC2 × EC5 × EC7 × EC9 × EC12 → tutti i campi aggiornati (R1, R2)

