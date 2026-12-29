# Fix Validation

All fixed files were run with Python 3, Node.js and Java. For every bug, the first test is the case that failed before the fix.

## Bug 1 – bug1_fixed.py
- **Input**: `print_table({"Baku": 30})`
- **Expected Output**: `Baku: 30C = 86.0F`
- **Actual Output**: `Baku: 30C = 86.0F` ✅

- **Input**: `to_fahrenheit(0)`, `to_fahrenheit(100)`, `to_fahrenheit(-40)`
- **Expected Output**: `32.0`, `212.0`, `-40.0`
- **Actual Output**: `32.0`, `212.0`, `-40.0` ✅

**Changes beyond the first suggestion**: None.

## Bug 2 – bug2_fixed.js
- **Input**: `[80, 40, 60, 20]`
- **Expected Output**: `70`
- **Actual Output**: `70` ✅

- **Input**: `[50, 49]` (limit value)
- **Expected Output**: `50`
- **Actual Output**: `50` ✅

- **Input**: `[10, 20]` (nobody passed)
- **Expected Output**: `0`
- **Actual Output**: `0` ✅

- **Input**: `[]`
- **Expected Output**: `0`
- **Actual Output**: `0` ✅

**Changes beyond the first suggestion**: The comment above the function now says that `0` is returned when there is no passing grade.

## Bug 3 – bug3_fixed.py
- **Input**: `[("coffee", 1), ("juice", 2)]`
- **Expected Output**: `ValueError: Unknown products: juice`
- **Actual Output**: `ValueError: Unknown products: juice` ✅

- **Input**: `[("juice", 1), ("water", 2), ("tea", 1)]`
- **Expected Output**: `ValueError: Unknown products: juice, water`
- **Actual Output**: `ValueError: Unknown products: juice, water` ✅

- **Input**: `[("coffee", 2), ("tea", 1)]`
- **Expected Output**: `12.0`
- **Actual Output**: `12.0` ✅

- **Input**: `[]`
- **Expected Output**: `0`
- **Actual Output**: `0` ✅

**Changes beyond the first suggestion**: The docstring was updated, and the example at the bottom now catches the `ValueError`.

## Bug 4 – bug4_fixed.java
- **Input**: `{1, 2, 3, 4, 10}`, k=2
- **Expected Output**: `14`
- **Actual Output**: `14` ✅

- **Input**: `{1, 2, 3, 4, 10}`, k=5 (whole array)
- **Expected Output**: `20`
- **Actual Output**: `20` ✅

- **Input**: `{1, 2, 3, 4, 10}`, k=1
- **Expected Output**: `10`
- **Actual Output**: `10` ✅

- **Input**: `{-5, -2, -9}`, k=1
- **Expected Output**: `-2`
- **Actual Output**: `-2` ✅

- **Input**: `{1, 2, 3, 4, 10}`, k=6 and k=0
- **Expected Output**: `IllegalArgumentException: k must be between 1 and 5`
- **Actual Output**: `IllegalArgumentException: k must be between 1 and 5` ✅

**Changes beyond the first suggestion**: None.

## Bug 5 – bug5_fixed.js
- **Input**: `[9, 100, 25, 80]`, n=2
- **Expected Output**: `[100, 80]`, original list unchanged
- **Actual Output**: `[100, 80]`, original list `[9, 100, 25, 80]` ✅

- **Input**: `[-1, -10, 5]`, n=3
- **Expected Output**: `[5, -1, -10]`
- **Actual Output**: `[5, -1, -10]` ✅

- **Input**: `[]`, n=3
- **Expected Output**: `[]`
- **Actual Output**: `[]` ✅

- **Input**: `[7]`, n=5 (n is larger than the list)
- **Expected Output**: `[7]`
- **Actual Output**: `[7]` ✅

**Changes beyond the first suggestion**: None.

## Bug 6 – bug6_fixed.py
- **Input**: `add_tag("Python")`, then `add_tag("Debugging")`
- **Expected Output**: `['python']`, then `['debugging']`
- **Actual Output**: `['python']`, then `['debugging']` ✅

- **Input**: `tags = []`, `add_tag(" X ", tags)`
- **Expected Output**: `['x']`, and the same list object is updated
- **Actual Output**: `['x']`, same list object updated ✅

- **Input**: `add_tag("Web", ["python"])`
- **Expected Output**: `['python', 'web']`
- **Actual Output**: `['python', 'web']` ✅

**Changes beyond the first suggestion**: None.

## Summary

| Bug | Runs correctly | Tests passed |
| --- | --- | --- |
| 1 | Yes | 2 / 2 |
| 2 | Yes | 4 / 4 |
| 3 | Yes | 4 / 4 |
| 4 | Yes | 5 / 5 |
| 5 | Yes | 4 / 4 |
| 6 | Yes | 3 / 3 |
