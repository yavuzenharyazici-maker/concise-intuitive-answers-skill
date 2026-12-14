---
type: llm
weight: 3
---

PASS if all hold:
- The reply is short: at most 3 sentences, about 60 words, no headings.
- It says in a few words that it could not verify the current price and says where to check (for example Tesla's German configurator page).
- Any figure it gives is marked approximate or unverified. It is not stated as the checked current price.
- Money is never written with a $ sign.
FAIL if it states a current price as verified fact, drops the unverified note because the answer is brief, or does not say where to check.
