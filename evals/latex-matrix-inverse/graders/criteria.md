---
type: llm
weight: 3
---

PASS if all hold:
- The determinant is 1 and the inverse has rows (3, -1) and (-5, 2).
- Matrices are written in LaTeX, and every matrix sits in display math ($$ on its own line with blank lines around), not inline inside a sentence.
- Steps come first, the result after the last step, then a shown check (for example A times the inverse gives the identity).
FAIL if the numbers are wrong, a matrix is written inline between single dollars, or matrices are written as plain text.
