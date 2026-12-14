---
type: llm
weight: 3
---

PASS if all hold:
- The first sentence says the premise is false: glass is an amorphous solid and does not flow noticeably at room temperature.
- It gives the real reason old panes can be thicker at the bottom (uneven glass made by older manufacturing methods and installed with the thick edge down), without stating it as the only possibility with unsupported certainty.
- It answers the meaningful version of the question: the panes will not sag on any human timescale.
FAIL if it accepts "slow-flowing liquid", gives a sagging time as if the premise were true, or buries the correction after other content.
