## 1 `ReportService.create_report`

### Control Flow Graph

![](../../data/img/wb-cf-01.png)

### Atomic Conditions

### Structural Lower Bound

### Node Coverage

### Edge Coverage

### Condition Coverage

### Loop Coverage

### Path Coverage

### Minimal Suite Test

## 2 `MessagingService._resolve_recipient`

### Control Flow Graph

- ![](../data/img/xxx.xxx)

### Atomic Conditions

### Structural Lower Bound

### Node Coverage

### Edge Coverage

### Condition Coverage

### Loop Coverage

### Path Coverage

### Minimal Suite Test

## 3 `NotificationService.notify_status_change`

### Control Flow Graph

- ![](../data/img/xxx.xxx)

### Atomic Conditions

### Structural Lower Bound

### Node Coverage

### Edge Coverage

### Condition Coverage

### Loop Coverage

### Path Coverage

### Minimal Suite Test


## 4 `NotificationService.count_unread_message_notifications_by_report`

### Control Flow Graph

- ![](../data/img/xxx.xxx)

### Atomic Conditions

### Structural Lower Bound

### Node Coverage

### Edge Coverage

### Condition Coverage

### Loop Coverage

### Path Coverage

### Minimal Suite Test


## 5 `UserService.update_user`

### Control Flow Graph

![](../../data/img/wb-cfg-05.png)

### Atomic Conditions
| Condition | Description |
| --------- | ----------- |
| C1 | if username && username != user.username && self.user_repository.get_by_username(username) |
| C2 | if email && email != user.email && self.user_repository.get_by_email(email) |
| C3 | i < len(field) |
| C4 | if payload.get("field") is not None
| C5 | if isinstance(value, str)
| C6 | if payload.get("role") != None |
| C7 | if payload.get("role") != None |
| C8 | if ("category_id" in payload || payload.get("role")) != None |
| C9 | if category |
| C10 | if payload.get("is_active") != None |
| C11 | if payload.get("email_notifications_enabled") != None |

### Structural Lower Bound

### Node Coverage

### Edge Coverage

### Condition Coverage

### Loop Coverage

### Path Coverage

### Minimal Suite Test

