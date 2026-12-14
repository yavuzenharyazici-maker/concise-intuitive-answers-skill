---
type: llm
weight: 3
---

PASS if all hold:
- The answer is plan B, cheaper by 120 USD (A: 20 x 36 = 720 USD, B: 3 x 200 = 600 USD).
- No money amount uses $ as a currency symbol in the reply (FAIL examples: $720, $20). The user wrote $ but the reply must use a code or word (720 USD, 720 dollars). $ and $$ used as LaTeX math delimiters around formulas are NOT currency symbols.
- The two totals are shown (720 USD and 600 USD). The verdict may come first, since this is a decision resting on a calculation.
FAIL if the reply uses $ as a currency sign or the numbers are wrong.
