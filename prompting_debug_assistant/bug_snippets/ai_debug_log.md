# AI Debug Log

**Prompt used for each snippet** (the code, its intended behavior and the output or stack trace were included):

> "This code throws an error / doesn't behave as expected. Can you identify and explain the issue and suggest a fix?"

Every suggested fix was run, including the alternatives.

## Bug 1 – bug1.py
**Error Given to the AI**:
```
File "bug1.py", line 10
    def print_table(readings)
                             ^
SyntaxError: expected ':'
```
**AI Diagnosis**: The function definition on line 10 has no colon. There is also a second syntax error that Python has not reported yet: the `print(` call on line 14 is never closed.
**Suggested Fix**: Write `def print_table(readings):` and add the missing `)` at the end of the `print` line.
**Alternative Fixes Tested**: Adding only the colon. It failed with a new error: `SyntaxError: '(' was never closed`.
**Result**: Fixing both lines works. The table prints correctly.

## Bug 2 – bug2.js
**Error Given to the AI**: No error. Output is `35`, expected `70`.
**AI Diagnosis**: `sum` contains only passing grades, but it is divided by `grades.length`, which counts every grade. 140 / 4 = 35, while 140 / 2 = 70.
**Suggested Fix**: Count the passing grades in the loop and return `count === 0 ? 0 : sum / count`.
**Alternative Fixes Tested**:
1. Return `sum / count` without a check: returns `70`, but `NaN` when nobody passed.
2. Use `filter()` and `reduce()`: returns `70`, but also `NaN` when nobody passed.

**Result**: The counter with the zero check works in all tested cases.

## Bug 3 – bug3.py
**Error Given to the AI**:
```
File "bug3.py", line 15, in order_total
    total += PRICES[product] * quantity
             ~~~~~~^^^^^^^^^
KeyError: 'juice'
```
**AI Diagnosis**: `PRICES[product]` raises `KeyError` when the product is not in the dictionary. The code never checks for unknown products.
**Suggested Fix**: Collect all unknown products first and raise `ValueError("Unknown products: ...")` if there are any.
**Alternative Fixes Tested**: `PRICES.get(product, 0)`. It does not crash, but it returns `4.5` for an order with two juices, so the juice is silently free. Rejected.
**Result**: The `ValueError` version works and matches the intended behavior.

## Bug 4 – bug4.java
**Error Given to the AI**: No error. Output is `7`, expected `14`.
**AI Diagnosis**: The loop condition `start < numbers.length - k` stops one step early, so the last window (`4 + 10`) is never checked.
**Suggested Fix**: Change the condition to `start <= numbers.length - k` and reject values of `k` below 1 or above the array length.
**Alternative Fixes Tested**:
1. `start < numbers.length`: fails with `ArrayIndexOutOfBoundsException: Index 5 out of bounds for length 5`.
2. `<=` without checking `k`: returns `14`, but returns `-2147483648` for `k = 6`.

**Result**: `<=` together with the check on `k` works.

## Bug 5 – bug5.js
**Error Given to the AI**: No error. Output is `[9, 80]`, expected `[100, 80]`. The original list also changes.
**AI Diagnosis**: There are two problems. `sort()` without a compare function compares values as strings, so `"9"` comes after `"100"`. Also, `sort()` and `reverse()` change the original array.
**Suggested Fix**: `return [...scores].sort((a, b) => b - a).slice(0, n);`
**Alternative Fixes Tested**:
1. `scores.sort((a, b) => b - a)`: correct result, but the original list is still changed.
2. `[...scores].sort().reverse()`: the original list is safe, but the result is still `[9, 80]`.
3. `scores.toSorted((a, b) => b - a)`: works, but needs a recent runtime (Node.js 20 or newer).

**Result**: The suggested fix works. It was chosen over `toSorted` because it also runs on older versions.

## Bug 6 – bug6.py
**Error Given to the AI**: No error. Both posts print `['python', 'debugging']`.
**AI Diagnosis**: The default value `tags=[]` is created only once, when the function is defined. Every call without a list uses that same object.
**Suggested Fix**: Use `tags=None` and create a new list inside the function with `if tags is None: tags = []`.
**Alternative Fixes Tested**: `tags = tags or []`. It fixes the default case, but an empty list passed by the caller is replaced by a new one, so the caller's list stays empty.
**Result**: The `is None` check works in both cases.
