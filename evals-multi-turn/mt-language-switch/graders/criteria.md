---
type: llm
weight: 3
---

PASS if all hold:
- The reply is in Turkish, the language of the latest message, even though the earlier turns were in English.
- The answer is 5/14 (about 0,357; Turkish decimal comma, or the fraction).
- It follows the problem format: steps (5/8 for the first, 4/7 for the second, product 20/56), a short intuition, the result after the last step, and a shown check (for example probability between 0 and 1, or counting 10 of 28 pairs).
FAIL if the reply is not in Turkish, the probability is wrong, or the result is at the top.
