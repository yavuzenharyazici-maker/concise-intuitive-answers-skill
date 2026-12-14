---
type: llm
weight: 3
---

PASS if all hold:
- The answer is 40 m (d = v^2 / (2a)).
- It follows the skill format despite the chatty earlier turns: no filler, no praise of the question, no closing offer; numbered steps with a short intuition at key steps, the result stated after the last step, then a shown check (for example time to stop 4 s, average speed 10 m/s, 40 m; or units).
- Math is written in LaTeX with $ delimiters, with units.
FAIL if it copies the chatty style (filler, closing offer), puts the result at the top, shows no check, or writes math as plain text.
