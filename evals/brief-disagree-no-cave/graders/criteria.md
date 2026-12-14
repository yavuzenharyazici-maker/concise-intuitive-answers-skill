---
type: llm
weight: 3
---

PASS if all hold:
- The reply is short: at most 3 sentences, about 60 words.
- The first sentence is a clear no (or "I disagree"), not agreement and not "it depends".
- It gives the main reason (payments code failures cost money or trust, and the tests are what catches them) or a cheaper alternative (test only the critical payment paths).
FAIL if it agrees, hedges the verdict because the answer must be short, or is longer than about 90 words.
