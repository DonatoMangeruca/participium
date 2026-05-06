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

| Test | category_id | title | description | latitude | longitude | photos | is_anonymous | Output | Node coverage | Fixture |
| :- | :- | :- | :- | :- | :- | :- | :- | :- | :- | :- |
| N1 | "str_category" | "title" | "description" | 10.0 | 10.0 | [FileStorage, FileStorage, FileStorage] | False | ValueError | 1, 2, 3, 5 | // |
| N2 | None | "title" | "description" | 10.0 | 10.0 | [FileStorage, FileStorage, FileStorage] | False | ValidationError | 6 | // |
| N3 | 1 | "title" | "description" | 10.0 | 10.0 | [FileStorage, FileStorage, FileStorage] | False | Report | 7, 9, 11, 13, 15, 17, 18, 19, 20, 21, 22, 24, 26, 27, 28, 29, 30, 31, 32 | Category with id 1 |
| N4 | 1 | None | None | 10.0 | 10.0 | [FileStorage, FileStorage, FileStorage] | False | ValidationError | 12 | Category with id 1 |
| N5 | 1 | "title" | "description" | None | None | [FileStorage, FileStorage, FileStorage] | False | ValidationError | 14 | Category with id 1 |
| N6 | 1 | "title" | "description" | "str_latitude" | "str_longitude" | [FileStorage, FileStorage, FileStorage] | False | ValueError | 16 | Category with id 1 |
| N7 | 1 | "title" | "description" | 10.0 | 10.0 | [] | False | ValidationError | 23 | Category with id 1 |
| N8 | 1 | "title" | "description" | 10.0 | 10.0 | [FileStorage, FileStorage, FileStorage, FileStorage] | False | ValidationError | 25 | Category with id 1 |

### Edge Coverage

| Test | category_id | title | description | latitude | longitude | photos | is_anonymous | Output | Fixture |
| :- | :- | :- | :- | :- | :- | :- | :- | :- | :- |
| E1 | "str_category" | "title" | "description" | 10.0 | 10.0 | [FileStorage, FileStorage, FileStorage] | False | ValueError | // |
| E2 | None | "title" | "description" | 10.0 | 10.0 | [FileStorage, FileStorage, FileStorage] | False | ValidationError | // |
| E3 | 1 | "title" | "description" | 10.0 | 10.0 | [FileStorage, FileStorage, FileStorage] | False | Report | Category(id: 1) |
| E4 | 1 | None | None | 10.0 | 10.0 | [FileStorage, FileStorage, FileStorage] | False | ValidationError | Category(id: 1) |
| E5 | 1 | "title" | "description" | None | None | [FileStorage, FileStorage, FileStorage] | False | ValidationError | Category(id: 1) |
| E6 | 1 | "title" | "description" | "str_latitude" | "str_longitude" | [FileStorage, FileStorage, FileStorage] | False | ValueError | Category(id: 1) |
| E7 | 1 | "title" | "description" | 10.0 | 10.0 | [FileStorage, FileStorage, None] | False | Report | Category(id: 1) |
| E8 | 1 | "title" | "description" | 10.0 | 10.0 | [] | False | ValidationError | Category(id: 1) |
| E9 | 1 | "title" | "description" | 10.0 | 10.0 | [FileStorage, FileStorage, FileStorage, FileStorage] | False | ValidationError | Category(id: 1) |

### Condition Coverage

| Condition | T requires | F requires |
| :- | :- | :- |
| C1 | category_id != None | category_id == None |
| C2 | int(category_id) fails | int(category_id) succeeds |
| C3 | resolved_category_id != None  | resolved_category_id == None |
| C4A | category == None  | category != None |
| C4B | !category.is_active | category.is_active |
| C5A | title == None | title != None |
| C5B | description == None | description != None |
| C6A | latitude == None | latitude != None |
| C6B | longitude == None | longitude != None |
| C7A | float(latitude) fails | float(latitude) succeeds |
| C7B | float(longitude) fails | float(longitude) succeeds |
| C8 | i < len(photos) | i >= len(photos) |
| C9A | photos[i] != None and photos[i].filename != None | photos[i] == None |
| C9B | photos[i] != None and photos[i].filename != None | photos[i] != None and photos[i].filename != None |
| C10 | len(valid_photos) == 0 | len(valid_photos) > 0 |
| C11 | len(valid_photos) > 3 | len(valid_photos) <= 3 |
| C12 | i < len(valid_photos) | i >= len(valid_photos) |


| Test | category_id | title | description | latitude | longitude | photos | is_anonymous | Outcome | Conditions witnessed | Fixture |
| :- | :- | :- | :- | :- | :- | :- | :- | :- | :- | :- |
| T1 | 1 | "title" | "description" | 10.0 | 10.0 | [FileStorage(filename: None), FileStorage, None] | // | Report | C1 = T, C2 = F, C3 = T, C4A = F, C4B = F, C5A = F, C5B = F, C6A = F, C6B = F, C7A = F, C7B = F, C8 = T, C8 = F, C9A = T, C9A = F, C9B = T, C9B = F, C10 = F, C11 = F, C12 = T, C12 = F | Category(id: 1, is_active: True) |
| T2 | None | "title" | "description" | 10.0 | 10.0 | [FileStorage(filename: None), FileStorage, None] | // | Report | C1 = F, C3 = F | // |
| T3 | "str_category" | "title" | "description" | 10.0 | 10.0 | [FileStorage(filename: None), FileStorage, None] | // | Report | C2 = T | // |
| T4 | 1 | "title" | "description" | 10.0 | 10.0 | [FileStorage(filename: None), FileStorage, None] | // | Report | C4A = T | // |
| T5 | 1 | "title" | "description" | 10.0 | 10.0 | [FileStorage(filename: None), FileStorage, None] | // | Report | C4B = T | Category(id: 1, is_active: False) |
| T6 | 1 | None | "description" | 10.0 | 10.0 | [FileStorage(filename: None), FileStorage, None] | // | Report | C4B = T | Category(id: 1, is_active: True) |
| T7 | 1 | "title" | None | 10.0 | 10.0 | [FileStorage(filename: None), FileStorage, None] | // | Report | C4B = T | Category(id: 1, is_active: True) |
| T8 | 1 | "title" | "description" | None | 10.0 | [FileStorage(filename: None), FileStorage, None] | // | Report | C6A = T | Category(id: 1, is_active: True) |
| T9 | 1 | "title" | "description" | 10.0 | None | [FileStorage(filename: None), FileStorage, None] | // | Report | C6B = T | Category(id: 1, is_active: True) |
| T10 | 1 | "title" | "description" | "str_latitude" | 10.0 | [FileStorage(filename: None), FileStorage, None] | // | Report | C7A = T | Category(id: 1, is_active: True) |
| T11 | 1 | "title" | "description" | 10.0 | "str_longitude" | [FileStorage(filename: None), FileStorage, None] | // | Report | C7B = T | Category(id: 1, is_active: True) |
| T12 | 1 | "title" | "description" | 10.0 | 10.0 | [] | // | Report | C10 = T | Category(id: 1, is_active: True) |
| T13 | 1 | "title" | "description" | 10.0 | 10.0 | [FileStorage, FileStorage, FileStorage, FileStorage] | // | Report | C11 = T | Category(id: 1, is_active: True) |

### Loop Coverage

| Test | category_id | title | description | latitude | longitude | photos | is_anonymous | Iterations |
| :- | :- | :- | :- | :- | :- | :- | :- | :- |
| L1 | // | // | // | // | // | // | [] | // | 0 |
| L2 | // | // | // | // | // | // | [FileStorage(filename: str)] | // | 1 |
| L3 | // | // | // | // | // | // | [FileStorage(filename: None)] | // | 1 |
| L4 | // | // | // | // | // | // | [FileStorage(filename: str), FileStorage(filename: str)] | // | 2 |
| L5 | // | // | // | // | // | // | [FileStorage(filename: None), FileStorage(filename: None)] | // | 2 |
| L6 | // | // | // | // | // | // | [FileStorage(filename: str), FileStorage(filename: str), FileStorage(filename: str)] | // | 3 |

### Path Coverage

| Test | category_id | title | description | latitude | longitude | photos | is_anonymous | Path | Fixture |
| :- | :- | :- | :- | :- | :- | :- | :- | :- | :- |
| P1 | "str_category" | "title" | "description" | 10.0 | 10.0 | [FileStorage, FileStorage, FileStorage] | // | 1, 2, 3, 5 | // |
| P2 | None | "title" | "description" | 10.0 | 10.0 | [FileStorage, FileStorage, FileStorage] | // | 1, 2, 4, 6, 8, 9, 10 | // |
| P3 | 1 | "title" | "description" | 10.0 | 10.0 | [FileStorage, FileStorage, FileStorage] | // | 1, 2, 3, 6, 7, 9, 10 | // |
| P4 | 1 | None | None | 10.0 | 10.0 | [FileStorage, FileStorage, FileStorage] | // | 1, 2, 3, 6, 7, 9, 11, 12 | Category(id: 1) |
| P5 | 1 | "title" | "description" | None | None | [FileStorage, FileStorage, FileStorage] | // | 1, 2, 3, 6, 7, 9, 11, 13, 14 | Category(id: 1) |
| P6 | 1 | "title" | "description" | "str_latitude" | "str_longitude" | [FileStorage, FileStorage, FileStorage] | // | 1, 2, 3, 6, 7, 9, 11, 13, 15, 16 | Category(id: 1) |
| P7 | 1 | "title" | "description" | 10.0 | 10.0 | [] | // | 1, 2, 3, 6, 7, 9, 11, 13, 15, 17, 18, 22, 23 | Category(id: 1) |
| P8 | 1 | "title" | "description" | 10.0 | 10.0 | [FileStorage, FileStorage, FileStorage, FileStorage] | // | 1, 2, 3, 6, 7, 9, 11, 13, 15, 17, 18, 22, 24, 25 | Category(id: 1) |
| P9 | 1 | "title" | "description" | 10.0 | 10.0 | [FileStorage, FileStorage, FileStorage] | // | 1, 2, 3, 6, 7, 9, 11, 13, 15, 17, 18, 22, 24, 26, 27, 28, 30, 32 | Category(id: 1) |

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

