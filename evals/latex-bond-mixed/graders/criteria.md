---
type: llm
weight: 3
---

PASS if all hold:
- The answer is about 8.31 years (x = ln 1.5 / ln 1.05).
- The equation and the symbol x are written in LaTeX with $ delimiters; the key equation is in display math.
- No money amount uses $ as a currency symbol (write 1000 USD or 1000 dollars). $ and $$ as LaTeX delimiters do not count.
- Steps come first, the result after the last step, then a shown check (for example 1000 x 1.05^8.31 is about 1500).
FAIL if the number is wrong, math is written as plain text or Unicode, or $ is used as a currency sign.
