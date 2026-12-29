# Reflection on AI-Assisted Debugging

## Introduction
In this project, six small buggy programs in Python, JavaScript and Java were debugged with an AI assistant. Each snippet was given to the AI with its intended behavior and its output or stack trace. Every suggested fix, including the alternatives, was then run and tested. The goal was to see where AI really helps and where its answers need checking.

## AI Strengths
The easiest bugs were the ones with a clear signal. For `bug1.py`, the stack trace pointed to the missing colon, and the AI also noticed an unclosed parenthesis that Python had not reported yet. That saved one extra run.

The AI was also strong on well-known language traps. It explained that JavaScript's `sort()` compares numbers as strings (`bug5.js`), and that a default list in Python is "created only once, when the function is defined" (`bug6.py`). These bugs show no error message, so a beginner could spend a long time on them.

## AI Weaknesses
The hardest bugs were not hard to find, but hard to fix completely. Several alternatives looked correct and passed the first test, but failed on another input:

- `bug2.js`: `sum / count` returned `70`, but `NaN` when nobody passed.
- `bug4.java`: changing `<` to `<=` returned `14`, but gave `-2147483648` when `k` was too large.
- `bug3.py`: `PRICES.get(product, 0)` stopped the crash, but made unknown products free.

The last example is the most dangerous one, because the program looks healthy while the result is wrong.

## Human Role
The code alone does not say what should happen in unusual cases. Should an unknown product stop the order? Should the average be `0` when nobody passed? These are decisions about the product, not about syntax, and a person who knows the goal has to make them. Human judgment is also needed to choose useful test cases, such as empty lists, limit values and repeated calls.

For this reason, my trust in AI suggestions is medium to high for explanations and lower for fixes. An explanation can be checked by reading the code. A fix should be accepted only after it passes tests.

## Conclusion
Overall, AI made the debugging faster, mainly because it explained the root cause quickly. Testing the alternatives took extra time, but it was worth it, since it revealed problems that the first test did not show.

The main insight is that AI works best as a fast partner, not as the final authority. In real projects, good context in the prompt, tests for edge cases and a clear idea of the expected behavior matter as much as the AI itself. The developer is still responsible for the code that is delivered.
