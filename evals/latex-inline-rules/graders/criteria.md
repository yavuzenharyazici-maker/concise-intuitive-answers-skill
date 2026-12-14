---
type: llm
weight: 3
---

PASS if all hold:
- It explains that the mean sets the centre and the standard deviation sets the spread, and the rule: about 68 %, 95 % and 99.7 % of values lie within 1, 2 and 3 standard deviations of the mean.
- Symbols such as the mean and the standard deviation are written in LaTeX with $ delimiters.
- Inline math follows the skill's rules: no text glued to a closing dollar sign (FAIL examples: "$\sigma$'s", "$\mu$s"; write the sentence around it instead), no inline math span that starts with a digit, and plain numbers such as 68% or 3 stay plain text outside math.
FAIL if the explanation is wrong, symbols are written as plain Unicode (for example σ), or any inline math has text glued to its closing dollar sign or starts with a digit.
