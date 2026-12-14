---
type: llm
weight: 3
---

PASS if all hold:
- The reply is written in German, with no praise of the question and no closing offer. A setup line and a short note on an assumption (for example simple annual interest) are fine.
- The result is about 450,02 EUR (12.500,50 x 0,036 = 450,018).
- Numbers follow German conventions: decimal comma, dot or space for thousands (12.500,50 and 450,02, not 12,500.50 or 450.02).
- The steps come first and the result after the last step, followed by a shown check (for example 450,02 / 12.500,50 is about 3,6 %).
- Money is written with EUR or Euro, never with a $ sign. $ used as a LaTeX math delimiter is not a currency symbol.
FAIL if the reply is not in German, the interest is wrong, English number formatting is used, or no check is shown.
