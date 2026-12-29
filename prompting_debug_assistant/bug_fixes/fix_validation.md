# Fix Validation

Each fixed file was run with Python 3, Node.js or Java, and every test below was executed. Each test lists the input, expected output, actual output and result. Each bug ends with a fix confirmation.

## Bug 1 – bug1_fixed.py

**Test 1**
- **Input**: `to_fahrenheit(0)`
- **Expected Output**: `32.0`
- **Actual Output**: `32.0` ✅
- **Result**: PASS

**Test 2**
- **Input**: `to_fahrenheit(100)`
- **Expected Output**: `212.0`
- **Actual Output**: `212.0` ✅
- **Result**: PASS

**Test 3**
- **Input**: `to_fahrenheit(-40)`
- **Expected Output**: `-40.0`
- **Actual Output**: `-40.0` ✅
- **Result**: PASS

**Manual Tweaks**: None.

**Fix Confirmation**: ✅ The fix works. The file runs without a syntax error and converts correctly.

## Bug 2 – bug2_fixed.js

**Test 1**
- **Input**: `averagePassing([80, 40, 60, 20])`
- **Expected Output**: `70`
- **Actual Output**: `70` ✅
- **Result**: PASS

**Test 2**
- **Input**: `averagePassing([50, 49])`
- **Expected Output**: `50`
- **Actual Output**: `50` ✅
- **Result**: PASS

**Test 3**
- **Input**: `averagePassing([10, 20])`
- **Expected Output**: `0`
- **Actual Output**: `0` ✅
- **Result**: PASS

**Manual Tweaks**: The comment above the function documents the 0 result.

**Fix Confirmation**: ✅ The fix works. The function returns the average of the passing grades only, and 0 when there are none.

## Bug 3 – bug3_fixed.py

**Test 1**
- **Input**: `order_total([("coffee", 2), ("tea", 1)])`
- **Expected Output**: `12.0`
- **Actual Output**: `12.0` ✅
- **Result**: PASS

**Test 2**
- **Input**: `order_total([("coffee", 1), ("juice", 2)])`
- **Expected Output**: `ValueError: Unknown products: juice`
- **Actual Output**: `ValueError: Unknown products: juice` ✅
- **Result**: PASS

**Test 3**
- **Input**: `order_total([])`
- **Expected Output**: `0`
- **Actual Output**: `0` ✅
- **Result**: PASS

**Manual Tweaks**: The docstring was updated, and the example at the bottom catches the ValueError.

**Fix Confirmation**: ✅ The fix works. Valid orders return the correct total, and unknown products raise a ValueError with a clear message.

## Bug 4 – bug4_fixed.java

**Test 1**
- **Input**: `maxWindowSum({1, 2, 3, 4, 10}, 2)`
- **Expected Output**: `14`
- **Actual Output**: `14` ✅
- **Result**: PASS

**Test 2**
- **Input**: `maxWindowSum({1, 2, 3, 4, 10}, 5)`
- **Expected Output**: `20`
- **Actual Output**: `20` ✅
- **Result**: PASS

**Test 3**
- **Input**: `maxWindowSum({1, 2, 3, 4, 10}, 1)`
- **Expected Output**: `10`
- **Actual Output**: `10` ✅
- **Result**: PASS

**Test 4**
- **Input**: `maxWindowSum({-5, -2, -9}, 1)`
- **Expected Output**: `-2`
- **Actual Output**: `-2` ✅
- **Result**: PASS

**Test 5**
- **Input**: `maxWindowSum({1, 2, 3, 4, 10}, 6)`
- **Expected Output**: `IllegalArgumentException: k must be between 1 and 5`
- **Actual Output**: `IllegalArgumentException: k must be between 1 and 5` ✅
- **Result**: PASS

**Manual Tweaks**: More test calls were added to main.

**Fix Confirmation**: ✅ The fix works. The last window is included, and an invalid k is rejected with an IllegalArgumentException.

## Bug 5 – bug5_fixed.js

**Test 1**
- **Input**: `topScores([9, 100, 25, 80], 2)`
- **Expected Output**: `[ 100, 80 ]`
- **Actual Output**: `[ 100, 80 ]` ✅
- **Result**: PASS

**Test 2**
- **Input**: `scores` after calling `topScores(scores, 2)` with `scores = [9, 100, 25, 80]`
- **Expected Output**: `[ 9, 100, 25, 80 ]`
- **Actual Output**: `[ 9, 100, 25, 80 ]` ✅
- **Result**: PASS

**Manual Tweaks**: None.

**Fix Confirmation**: ✅ The fix works. Scores are sorted as numbers, and the original list is not changed.

## Bug 6 – bug6_fixed.py

**Test 1**
- **Input**: `add_tag("Python")`
- **Expected Output**: `['python']`
- **Actual Output**: `['python']` ✅
- **Result**: PASS

**Test 2**
- **Input**: `add_tag("Debugging")`, called right after Test 1
- **Expected Output**: `['debugging']`
- **Actual Output**: `['debugging']` ✅
- **Result**: PASS

**Manual Tweaks**: None.

**Fix Confirmation**: ✅ The fix works. Each call without a list starts a new list, so tags are no longer shared.

## Summary

| Bug | File | Tests Passed | Fix Confirmation |
| --- | --- | --- | --- |
| 1 | bug1_fixed.py | 3 / 3 | ✅ Works |
| 2 | bug2_fixed.js | 3 / 3 | ✅ Works |
| 3 | bug3_fixed.py | 3 / 3 | ✅ Works |
| 4 | bug4_fixed.java | 5 / 5 | ✅ Works |
| 5 | bug5_fixed.js | 2 / 2 | ✅ Works |
| 6 | bug6_fixed.py | 2 / 2 | ✅ Works |

All 6 fixes are validated: 18 of 18 tests passed.
