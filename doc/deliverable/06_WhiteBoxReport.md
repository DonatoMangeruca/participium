## 1 `ReportService.create_report`

### Control Flow Graph

![](../../data/img/wb-cf-01.png)

### Atomic Conditions

- C1: `category_id is not None`
- C2: `int(category_id)`
- C3: `resolved_category_id is not None`
- C4: `not category or not category.is_active`
- C5: `not title or not description`
- C6: `latitude is None or longitude is None`
- C7: `float(latitude) and float(longitude)`
- C8: `len(photos) > 0`
- C9: `photos[i] is not None and photos[i].filename is not None`
- C10: `len(valid_photos) == 0`
- C11: `len(valid_photos) > 3`
- C12: `len(valid_photos) > 0`

### Structural Lower Bound

### Node Coverage

| Test | category_id | title | description | latitude | longitude | photos | is_anonymous | outcome | fixture |
| :- | :- | :- | :- | :- | :- | :- | :- | :- | :- |
| N1 | "str_category" | "title" | "description" | 10.0 | 10.0 | [FileStorage, FileStorage, FileStorage] | False | ValueError | // |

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

- ![](../data/img/xxx.xxx)

### Atomic Conditions

### Structural Lower Bound

### Node Coverage

### Edge Coverage

### Condition Coverage

### Loop Coverage

### Path Coverage

### Minimal Suite Test

