# Quality measurements

| Measure | Draft | Now |
|---|---|---|
| Ruff lint findings |[*] 1 fixable with `--fix`. | Fixed 5|
| Files needing reformatting |8 files would be reformatted | |
| Complexity of `book()` (radon cc) |F 19:0 book - A (4),  F 46:0 mine - A (2), F 59:0 cancel - A (1)  | (6),(2),(1) |
| Maintainability index of `bookings.py` (radon mi) | ../draft/app/bookings.py - A (68.00) | app/bookings.py - A (67.18)|
| Test coverage of `app` | 88%| 89|
| Mutation score of booking rules |16/16 |16/16 |
| Open defect issues | 4| 1|

Tests coverege went up, no mutations, complexity went up and maintainability down
