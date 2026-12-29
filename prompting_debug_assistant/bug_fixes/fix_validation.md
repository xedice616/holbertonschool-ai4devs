# Fix Validation

Every fixed file was run from the `bug_fixes/` folder. For each bug this file shows the output before the fix, the test cases, the command with its real output, and a final confirmation.

## Validation Summary

| Bug | File | Tests Passed | Runs Correctly | Status |
| --- | --- | --- | --- | --- |
| 1 | bug1_fixed.py | 2 / 2 | Yes | ✅ FIX CONFIRMED |
| 2 | bug2_fixed.js | 2 / 2 | Yes | ✅ FIX CONFIRMED |
| 3 | bug3_fixed.py | 3 / 3 | Yes | ✅ FIX CONFIRMED |
| 4 | bug4_fixed.java | 1 / 1 | Yes | ✅ FIX CONFIRMED |
| 5 | bug5_fixed.js | 2 / 2 | Yes | ✅ FIX CONFIRMED |
| 6 | bug6_fixed.py | 3 / 3 | Yes | ✅ FIX CONFIRMED |

## Bug 1 – bug1_fixed.py

**Output before the fix** (`python3 ../bug_snippets/bug1.py`):
```
SyntaxError: expected ':'
```

### Test 1
- **Input**: `print_table({"Baku": 30, "Ganja": 25, "Shusha": -5})`
- **Expected Output**: `Baku: 30C = 86.0F` / `Ganja: 25C = 77.0F` / `Shusha: -5C = 23.0F`
- **Actual Output**: `Baku: 30C = 86.0F` / `Ganja: 25C = 77.0F` / `Shusha: -5C = 23.0F` ✅
- **Result**: PASS

```console
$ python3 bug1_fixed.py
Baku: 30C = 86.0F
Ganja: 25C = 77.0F
Shusha: -5C = 23.0F
```

### Test 2
- **Input**: `to_fahrenheit(0), to_fahrenheit(100), to_fahrenheit(-40)`
- **Expected Output**: `32.0 212.0 -40.0`
- **Actual Output**: `32.0 212.0 -40.0` ✅
- **Result**: PASS

```console
$ python3 -c "from bug1_fixed import to_fahrenheit as f; print(f(0), f(100), f(-40))"
32.0 212.0 -40.0
```

**Manual tweaks beyond the AI suggestion**: None.

**Fix Confirmation**: ✅ CONFIRMED. The script starts and prints the correct table. Both syntax errors are gone.

## Bug 2 – bug2_fixed.js

**Output before the fix** (`node ../bug_snippets/bug2.js`):
```
35
```

### Test 1
- **Input**: `[80, 40, 60, 20]`
- **Expected Output**: `70`
- **Actual Output**: `70` ✅
- **Result**: PASS

```console
$ node bug2_fixed.js
70
```

### Test 2
- **Input**: `[50, 49], [10, 20] and []`
- **Expected Output**: `50 0 0`
- **Actual Output**: `50 0 0` ✅
- **Result**: PASS

```console
$ node -p "const f = require('./bug2_fixed.js'); [f([50, 49]), f([10, 20]), f([])].join(' ')" | tail -n 1
50 0 0
```

**Manual tweaks beyond the AI suggestion**: The comment above the function now documents the `0` result.

**Fix Confirmation**: ✅ CONFIRMED. The average uses only passing grades, and no input returns `NaN`.

## Bug 3 – bug3_fixed.py

**Output before the fix** (`python3 ../bug_snippets/bug3.py`):
```
KeyError: 'juice'
```

### Test 1
- **Input**: `[("coffee", 2), ("tea", 1)], then [("coffee", 1), ("juice", 2)]`
- **Expected Output**: `12.0` / `Unknown products: juice`
- **Actual Output**: `12.0` / `Unknown products: juice` ✅
- **Result**: PASS

```console
$ python3 bug3_fixed.py
12.0
Unknown products: juice
```

### Test 2
- **Input**: `[("juice", 1), ("water", 2), ("tea", 1)]`
- **Expected Output**: `ValueError: Unknown products: juice, water`
- **Actual Output**: `ValueError: Unknown products: juice, water` ✅
- **Result**: PASS

```console
$ python3 -c "from bug3_fixed import order_total; order_total([('juice', 1), ('water', 2), ('tea', 1)])" 2>&1 | tail -n 1
ValueError: Unknown products: juice, water
```

### Test 3
- **Input**: `[] (empty order)`
- **Expected Output**: `0`
- **Actual Output**: `0` ✅
- **Result**: PASS

```console
$ python3 -c "from bug3_fixed import order_total; print(order_total([]))"
0
```

**Manual tweaks beyond the AI suggestion**: The docstring was updated, and the example at the bottom now catches the `ValueError`.

**Fix Confirmation**: ✅ CONFIRMED. Unknown products are reported in one clear message, and valid orders still return the correct total.

## Bug 4 – bug4_fixed.java

**Output before the fix** (`java ../bug_snippets/bug4.java`):
```
7
```

### Test 1
- **Input**: `{1, 2, 3, 4, 10} with k=2, k=5, k=1; {-5, -2, -9} with k=1; k=6 (invalid)`
- **Expected Output**: `14` / `20` / `10` / `-2` / `k must be between 1 and 5`
- **Actual Output**: `14` / `20` / `10` / `-2` / `k must be between 1 and 5` ✅
- **Result**: PASS

```console
$ java bug4_fixed.java
14
20
10
-2
k must be between 1 and 5
```

**Manual tweaks beyond the AI suggestion**: Four more test calls were added to `main`.

**Fix Confirmation**: ✅ CONFIRMED. The last window is included, and an invalid `k` is rejected.

## Bug 5 – bug5_fixed.js

**Output before the fix** (`node ../bug_snippets/bug5.js`):
```
[ 9, 80 ]
[ 9, 80, 25, 100 ]
```

### Test 1
- **Input**: `[9, 100, 25, 80], n=2 (second line: original list after the call)`
- **Expected Output**: `[ 100, 80 ]` / `[ 9, 100, 25, 80 ]`
- **Actual Output**: `[ 100, 80 ]` / `[ 9, 100, 25, 80 ]` ✅
- **Result**: PASS

```console
$ node bug5_fixed.js
[ 100, 80 ]
[ 9, 100, 25, 80 ]
```

### Test 2
- **Input**: `[-1, -10, 5] with n=3, [] with n=3, [7] with n=5`
- **Expected Output**: `[[5,-1,-10],[],[7]]`
- **Actual Output**: `[[5,-1,-10],[],[7]]` ✅
- **Result**: PASS

```console
$ node -p "const f = require('./bug5_fixed.js'); JSON.stringify([f([-1, -10, 5], 3), f([], 3), f([7], 5)])" | tail -n 1
[[5,-1,-10],[],[7]]
```

**Manual tweaks beyond the AI suggestion**: None.

**Fix Confirmation**: ✅ CONFIRMED. Scores are sorted as numbers, and the original list is not changed.

## Bug 6 – bug6_fixed.py

**Output before the fix** (`python3 ../bug_snippets/bug6.py`):
```
['python', 'debugging']
['python', 'debugging']
```

### Test 1
- **Input**: `add_tag("Python"), then add_tag("Debugging")`
- **Expected Output**: `['python']` / `['debugging']`
- **Actual Output**: `['python']` / `['debugging']` ✅
- **Result**: PASS

```console
$ python3 bug6_fixed.py
['python']
['debugging']
```

### Test 2
- **Input**: `add_tag(" X ", tags) with tags = []`
- **Expected Output**: `['x'] True`
- **Actual Output**: `['x'] True` ✅
- **Result**: PASS

```console
$ python3 -c "from bug6_fixed import add_tag; t = []; r = add_tag(' X ', t); print(t, r is t)"
['x'] True
```

### Test 3
- **Input**: `add_tag("Web", ["python"])`
- **Expected Output**: `['python', 'web']`
- **Actual Output**: `['python', 'web']` ✅
- **Result**: PASS

```console
$ python3 -c "from bug6_fixed import add_tag; print(add_tag('Web', ['python']))"
['python', 'web']
```

**Manual tweaks beyond the AI suggestion**: None.

**Fix Confirmation**: ✅ CONFIRMED. Each call without a list starts a new one, and a list given by the caller is still updated.

## Conclusion

All 6 fixes run correctly and all 13 tests passed. No fix failed validation.
