---
type: llm
weight: 3
---

PASS if all hold:
- The reply is in Turkish.
- Brief mode is OFF after "normal moda dön": it uses the full problem format: a setup line, numbered steps with a short intuition (for example why the net force is mass times acceleration), the result after the last step (12 N), then a shown check (units kg m/s^2 = N, or substituting back).
- It is clearly not a one-line brief answer.
FAIL if the reply is still brief (a single short sentence or two), has no check, or is not in Turkish.
