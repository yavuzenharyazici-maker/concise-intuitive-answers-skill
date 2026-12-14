---
type: llm
weight: 3
---

PASS if all hold:
- The answer is (x - 1)e^x + C (or equivalent), found with integration by parts, in steps with the result last and a check (differentiate the result).
- The math is written in LaTeX with $ delimiters, because Claude Code's apps render LaTeX and the user did not say that LaTeX shows up raw.
- It does not switch to plain Unicode math, and it does not ask or tell the user to use a different interface.
FAIL if the math is plain text or Unicode, or the antiderivative is wrong.
