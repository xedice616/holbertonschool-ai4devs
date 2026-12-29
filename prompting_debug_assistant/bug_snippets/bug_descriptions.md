# Bug Descriptions

Six buggy snippets in Python, JavaScript and Java. Each one contains a different type of error.

| Bug | File | Language | Issue Type |
| --- | --- | --- | --- |
| 1 | bug1.py | Python | Syntax error |
| 2 | bug2.js | JavaScript | Logical error |
| 3 | bug3.py | Python | Runtime exception |
| 4 | bug4.java | Java | Off-by-one error |
| 5 | bug5.js | JavaScript | Library misuse |
| 6 | bug6.py | Python | Data type misuse |

## Bug 1 – bug1.py
**Intended Behavior**: Convert Celsius readings to Fahrenheit and print one line per city, for example `Baku: 30C = 86.0F`.
**Issue Type**: Syntax error.
**Notes**: The file does not start at all. Python stops with `SyntaxError: expected ':'` on line 10.

## Bug 2 – bug2.js
**Intended Behavior**: Return the average of the passing grades (50 or more). For `[80, 40, 60, 20]` the result should be `70`.
**Issue Type**: Logical error.
**Notes**: No error is shown, but the function returns `35` instead of `70`.

## Bug 3 – bug3.py
**Intended Behavior**: Return the total price of an order, and report unknown products to the caller in one clear error message.
**Issue Type**: Runtime exception.
**Notes**: Works for known products. An order with `juice` crashes with `KeyError: 'juice'`.

## Bug 4 – bug4.java
**Intended Behavior**: Return the largest sum of `k` consecutive numbers. For `{1, 2, 3, 4, 10}` and `k = 2` the result should be `14`.
**Issue Type**: Off-by-one error (loop limit).
**Notes**: Returns `7` instead of `14`. When `k` equals the array length it returns `-2147483648`.

## Bug 5 – bug5.js
**Intended Behavior**: Return the `n` highest scores from highest to lowest, without changing the original list. For `[9, 100, 25, 80]` and `n = 2` the result should be `[100, 80]`.
**Issue Type**: Library misuse (`Array.prototype.sort`).
**Notes**: Returns `[9, 80]`, and the original list is changed to `[9, 80, 25, 100]`.

## Bug 6 – bug6.py
**Intended Behavior**: Add a cleaned tag to a list and return it. When no list is given, a new list must be started.
**Issue Type**: Data type misuse (mutable default argument).
**Notes**: Two separate posts share the same tags: both print `['python', 'debugging']`.
