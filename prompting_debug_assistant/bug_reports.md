# Bug Reports

The fixes below were suggested by an AI assistant. Edits outside the suggested fix are listed under **Manual Edits**.

## Bug Report – bug1.py
**File Name**: `bug1.py` (fixed: `bug1_fixed.py`)
**Summary**: The script does not start because of a syntax error.
**Root Cause**: The colon is missing after `def print_table(readings)`, and the `print(` call on line 14 is never closed. Python reports only the first error.
**Resolution**:
- **AI Suggestion**: Add the colon and the closing parenthesis.
- **Manual Edits**: None.

```python
# Before
def print_table(readings)
print("{}: {}C = {:.1f}F".format(city, celsius, fahrenheit)

# After
def print_table(readings):
print("{}: {}C = {:.1f}F".format(city, celsius, fahrenheit))
```
**Lesson Learned**: Run the file again after fixing a syntax error, because one error can hide another.

## Bug Report – bug2.js
**File Name**: `bug2.js` (fixed: `bug2_fixed.js`)
**Summary**: The average of passing grades is too low (`35` instead of `70`).
**Root Cause**: The sum of passing grades is divided by the number of all grades.
**Resolution**:
- **AI Suggestion**: Count the passing grades, divide by that count, and return `0` when the count is zero.
- **Manual Edits**: Documented the `0` result in the comment above the function.

```javascript
// Before
return sum / grades.length;

// After
return count === 0 ? 0 : sum / count;
```
**Lesson Learned**: When data is filtered, the divisor must be filtered too. Always test the empty case.

## Bug Report – bug3.py
**File Name**: `bug3.py` (fixed: `bug3_fixed.py`)
**Summary**: An order with an unknown product crashes with `KeyError`.
**Root Cause**: The price is read with `PRICES[product]` without checking that the product exists.
**Resolution**:
- **AI Suggestion**: Find all unknown products first and raise one `ValueError` that lists them.
- **Manual Edits**: Updated the docstring and the example at the bottom of the file. Rejected the `PRICES.get(product, 0)` alternative.

```python
# Added before the loop
unknown = [product for product, _ in order if product not in PRICES]
if unknown:
    raise ValueError("Unknown products: " + ", ".join(unknown))
```
**Lesson Learned**: Stopping a crash is not the same as fixing a bug. A default price of 0 would hide the problem and lose money.

## Bug Report – bug4.java
**File Name**: `bug4.java` (fixed: `bug4_fixed.java`)
**Summary**: The largest window sum is wrong when the best window is at the end of the array.
**Root Cause**: The loop uses `<` instead of `<=`, so the last window is never checked.
**Resolution**:
- **AI Suggestion**: Use `<=` in the loop condition and check that `k` is between 1 and the array length.
- **Manual Edits**: Added more test calls to `main`.

```java
// Before
for (int start = 0; start < numbers.length - k; start++)

// After
for (int start = 0; start <= numbers.length - k; start++)
```
**Lesson Learned**: Test loops with a case where the answer is in the last position.

## Bug Report – bug5.js
**File Name**: `bug5.js` (fixed: `bug5_fixed.js`)
**Summary**: The function returns the wrong top scores and also changes the caller's list.
**Root Cause**: `sort()` compares values as strings by default, and it sorts the original array in place.
**Resolution**:
- **AI Suggestion**: Copy the array and sort it with a numeric compare function.
- **Manual Edits**: None.

```javascript
// Before
scores.sort();
scores.reverse();
return scores.slice(0, n);

// After
return [...scores].sort((a, b) => b - a).slice(0, n);
```
**Lesson Learned**: Check the default behavior of library functions, and check whether they change their input.

## Bug Report – bug6.py
**File Name**: `bug6.py` (fixed: `bug6_fixed.py`)
**Summary**: Tags of one blog post appear in another post.
**Root Cause**: The default list `tags=[]` is created once and shared by every call.
**Resolution**:
- **AI Suggestion**: Use `None` as the default and create a new list inside the function.
- **Manual Edits**: None.

```python
# Before
def add_tag(tag, tags=[]):

# After
def add_tag(tag, tags=None):
    if tags is None:
        tags = []
```
**Lesson Learned**: Do not use lists or dictionaries as default arguments. Call a function more than once when testing it.
