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
Per `current_status`
- EC1: "Pending Approval"
- EC2: "Assigned"
- EC3: "In Progress"
- EC4: "Suspended"
- EC5: "Rejected"
- EC6: "Resolved"

Per `next_status`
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
