---
type: llm
weight: 3
---

PASS if all hold:
- The period is about 2.84 s (T = 2π √(L/g) = 2π √(2/9.8)).
- The math stays readable plain text or Unicode (for example T = 2π√(L/g)), with no LaTeX commands such as \frac, \sqrt, \pi and no $ delimiters, because the user said LaTeX shows up raw.
- It follows the problem format: steps, short intuition, the result after the last step, and a shown check (for example units, or a limiting case).
FAIL if any LaTeX markup or $ delimiter appears, or the number is wrong.
