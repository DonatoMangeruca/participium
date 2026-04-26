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

