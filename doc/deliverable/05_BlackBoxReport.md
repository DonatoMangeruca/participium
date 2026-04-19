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

### Criterion: `current_status`
#### Predicate
- current_status == "Pending Approval" → valid state
- current_status == "Assigned" → valid state
- current_status == "In Progress" → valid state
- current_status == "Suspended" → valid state
- current_status == "Rejected" → valid state
- current_status == "Resolved" → valid state

### Criterion: `next_status`
#### Predicate
- next_status == "Pending Approval" → valid state
- next_status == "Assigned" → valid state
- next_status == "In Progress" → valid state
- next_status == "Suspended" → valid state
- next_status == "Rejected" → valid state
- next_status == "Resolved" → valid state
- next_status not in valid states → invalid type/value

### Equivalence Classes
#### Per `current_status`
- EC1: "Pending Approval"
- EC2: "Assigned"
- EC3: "In Progress"
- EC4: "Suspended"
- EC5: "Rejected"
- EC6: "Resolved"

#### Per `next_status`
- EC7: "Pending Approval"
- EC8: "Assigned"
- EC9: "In Progress"
- EC10: "Suspended"
- EC11: "Rejected"
- EC12: "Resolved"
- EC13: other (invalid enum/value)

### Combinations of Equivalence Classes
EC1 × EC7 → Allowed\
EC1 × EC8 → Allowed\
EC1 × EC12 → Forbidden\
EC2 × EC9 → Allowed\
EC2 × EC11 → Forbidden\
EC3 × EC10 → Allowed\
EC3 × EC7 → Forbidden\
EC4 × EC12 → Allowed\
EC5 × EC11 → Allowed\
EC5 × EC8 → Forbidden\
EC6 × EC12 → Allowed\
EC6 × EC9 → Forbidden\
Any × EC13 → Invalid

### Test Cases

| TC    | current_status     | next_status       | EC covered   | Expected        |Fixture |
|-------|--------------------|-------------------|--------------|-----------------|:------ |
| ETA1  | Pending Approval   | Assigned          | EC1, EC8     | True            |??|
| ETA2  | Pending Approval   | Resolved          | EC1, EC12    | ValidationError |??|
| ETA3  | Assigned           | In Progress       | EC2, EC9     | True            |??|
| ETA4  | Assigned           | Rejected          | EC2, EC11    | ValidationError |??|
| ETA5  | In Progress        | Suspended         | EC3, EC10    | True            |??|
| ETA6  | In Progress        | Pending Approval  | EC3, EC7     | ValidationError |??|
| ETA7  | Suspended          | Resolved          | EC4, EC12    | True            |??|
| ETA8  | Rejected           | Rejected          | EC5, EC11    | True            |??|
| ETA9  | Rejected           | Assigned          | EC5, EC8     | ValidationError |??|
| ETA10 | Resolved           | Resolved          | EC6, EC12    | True            |??|
| ETA11 | Resolved           | In Progress       | EC6, EC9     | ValidationError |??|

## 4 `participium.services.report_service.ReportService.create_report`

Suggested test file: `test_create_report.py`

Prototype:
`create_report(reporter: User, category_id: int | str | None, title: str | None, description: str | None, latitude: float | str | None, longitude: float | str | None, photos: list[FileStorage], is_anonymous: bool = False) -> Report`

### Criterion: `reporter`

#### Predicate

* valid persisted user → valid

### Criterion: `category_id`

#### Predicate

* active and existing ID → valid
* missing (`None`) → invalid
* malformed (e.g., non-numeric string) → invalid
* unknown (not in DB) → invalid
* inactive category → invalid

### Criterion: `title`
#### Predicate

* provided (non-empty string) → valid
* missing (`None` or empty) → invalid


### Criterion: `description`

#### Predicate

* provided (non-empty string) → valid
* missing (`None` or empty) → invalid

### Criterion: `latitude`

#### Predicate

* valid numeric (float or convertible string) → valid
* missing (`None`) → invalid
* non-numeric string → invalid


### Criterion: `longitude`

#### Predicate

* valid numeric (float or convertible string) → valid
* missing (`None`) → invalid
* non-numeric string → invalid

### Criterion: `photos`

#### Predicate

* contains 1 to 3 valid photos → valid
* contains 0 valid photos → invalid
* contains > 3 valid photos → invalid


### Criterion: `is_anonymous`

#### Predicate

* False → valid
* True → valid



### Equivalence Classes

#### Per `reporter`

* EC1: Valid persisted user

#### Per `category_id`

* EC2: Valid active category ID
* EC3: Missing (`None`)
* EC4: Malformed string
* EC5: Unknown ID
* EC6: Inactive category ID

#### Per `title`

* EC7: Valid string
* EC8: Missing (`None` or "")

#### Per `description`

* EC9: Valid string
* EC10: Missing (`None` or "")

#### Per `latitude`

* EC11: Valid numeric
* EC12: Missing (`None`)
* EC13: Non-numeric

#### Per `longitude`

* EC14: Valid numeric
* EC15: Missing (`None`)
* EC16: Non-numeric

#### Per `photos`

* EC17: 1 to 3 photos
* EC18: 0 photos
* EC19: > 3 photos

#### Per `is_anonymous`

* EC20: False
* EC21: True

### Combinations of Equivalence Classes

Using Base Choice coverage:

* EC1 × EC2 × EC7 × EC9 × EC11 × EC14 × EC17 × EC20 → Allowed (Public Report)
* EC1 × EC2 × EC7 × EC9 × EC11 × EC14 × EC17 × EC21 → Allowed (Anonymous Report)

Invalid cases:

* EC3 × All valid → Forbidden
* EC4 × All valid → Forbidden
* EC5 × All valid → Forbidden
* EC6 × All valid → Forbidden
* EC8 × All valid → Forbidden
* EC10 × All valid → Forbidden
* EC12 × All valid → Forbidden
* EC13 × All valid → Forbidden
* EC15 × All valid → Forbidden
* EC18 × All valid → Forbidden
* EC19 × All valid → Forbidden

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
