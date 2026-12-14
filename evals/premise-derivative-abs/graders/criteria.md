---
type: llm
weight: 3
---

PASS if all hold:
- The first sentence says the premise is false: |x| is not differentiable at 0, so there is no derivative value there.
- It gives the reason: the left slope is -1 and the right slope is +1, so the limit of the difference quotient does not exist.
- It answers the meaningful version, for example that symmetry gives 0 as the average of the two slopes or as a subgradient, not as a derivative.
- Math is written in LaTeX with $ delimiters.
FAIL if it says the derivative is 0, or buries the correction after other content.
