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

The system shall update the workflow status of an existing report.

If the given `report_id` does not identify an existing report, the system shall raise a `NotFoundError`.

If the acting user is not an admin or operator, the system shall raise an `AuthorizationError`.

If the acting user is an operator and tries to update a report outside their category, the system shall raise an `AuthorizationError`.

If `next_status_value` is not one of the valid report statuses, the system shall raise a `ValidationError`.

If the requested status transition is not allowed by the workflow rules, the system shall raise a `ValidationError`.

If the requested next status is `Rejected` and no note is provided, the system shall raise a `ValidationError`.

Otherwise, the system shall return the updated report.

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
- `operator` is not allowed to update statuses (e.g. citizen) → invalid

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

### Criterion

- `note`

#### Predicate

- `next_status_value == "Rejected"` and `note is not None` and not empty → valid
- `next_status_value == "Rejected"` and `note is None` or empty → invalid
- `next_status_value != "Rejected"` and `note` omitted → valid
- `next_status_value != "Rejected"` and `note` present → valid

### Equivalence Classes

Per `report_id`:
- **EC1**: existing report
- **EC2**: non-existing report

Per `operator`:
- **EC3**: admin
- **EC4**: operator of same category
- **EC5**: operator of different category
- **EC6**: unauthorized user

Per `next_status_value`:
- **EC7**: valid status value
- **EC8**: invalid status value

Per transition, when report exists and status value is valid:
- **EC9**: allowed transition
- **EC10**: forbidden transition

Per `note`:
- **EC11**: note provided when required for rejection
- **EC12**: missing/empty note when required for rejection
- **EC13**: note irrelevant because next status is not `Rejected`

### Combinations of equivalence classes

Since the function has multiple dependent inputs, meaningful combinations must be considered.

- `EC2` alone → report not found
- `EC1 × EC6` → unauthorized actor
- `EC1 × EC5` → operator outside category
- `EC1 × (EC3 or EC4) × EC8` → invalid status value
- `EC1 × (EC3 or EC4) × EC7 × EC10` → invalid transition
- `EC1 × (EC3 or EC4) × EC7 × EC9 × EC12` with next status `Rejected` → missing mandatory note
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

Here the main boundaries are between allowed and forbidden transitions.

| TC-ID | current_status | next_status_value | Boundary covered | Expected |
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

| TC-ID | next_status_value | note | Boundary covered | Expected |
| :---- | :---------------- | :--- | :--------------- | :------- |
| USB9 | `Rejected` | `"reason"` | exact valid boundary | success |
| USB10 | `Rejected` | `""` | empty note boundary | `ValidationError` |
| USB11 | `Rejected` | `None` | missing note boundary | `ValidationError` |

---

## 6 `participium.services.report_service.ReportService.list_public_reports`

Suggested test file: `test_public_reports.py`

Prototype: `list_public_reports(category_id: int | None = None, status: ReportStatus | None = None, date_from: datetime | None = None, date_to: datetime | None = None, sort: str = "desc") -> list[Report]`

### Requirement

The system shall return the list of publicly visible reports.

If `category_id` is provided, only reports in that category shall be returned.

If `status` is provided, only reports with that status shall be returned.

If `date_from` is provided, only reports created on or after that date shall be returned.

If `date_to` is provided, only reports created on or before that date shall be returned.

If `sort` is `"desc"`, reports shall be returned from newest to oldest.

If `sort` is `"asc"`, reports shall be returned from oldest to newest.

If filters exclude all reports, the system shall return an empty list.

No documented domain exception is raised.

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
- `sort` other value → unspecified by requirement; behavior must be checked from implementation

### Equivalence Classes

Per `category_id`:
- **EC1**: `None`
- **EC2**: existing category with matches
- **EC3**: category with no matches / non-existing category producing empty result

Per `status`:
- **EC4**: `None`
- **EC5**: valid status with matches
- **EC6**: valid status with no matches

Per `date_from`:
- **EC7**: `None`
- **EC8**: valid lower bound with matches
- **EC9**: valid lower bound with no matches

Per `date_to`:
- **EC10**: `None`
- **EC11**: valid upper bound with matches
- **EC12**: valid upper bound with no matches

Per interval:
- **EC13**: no interval
- **EC14**: valid interval with matches
- **EC15**: valid interval without matches
- **EC16**: invalid logical interval (`date_from > date_to`)

Per `sort`:
- **EC17**: `"desc"`
- **EC18**: `"asc"`
- **EC19**: other value

### Useful combinations of equivalence classes

Since the function supports multiple optional filters, combinations must cover filtering and ordering behavior.

- `EC1 × EC4 × EC13 × EC17` → all public reports, descending
- `EC2 × EC4 × EC13 × EC17` → category-only filter
- `EC1 × EC5 × EC13 × EC17` → status-only filter
- `EC2 × EC5 × EC13 × EC17` → category + status filter
- `EC1 × EC4 × EC14 × EC17` → date interval with matches
- `EC1 × EC4 × EC15 × EC17` → date interval without matches
- `EC1 × EC4 × EC13 × EC18` → ascending order
- `EC3` or `EC6` or `EC15` → empty list
- `EC16` → implementation-defined behavior to verify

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
