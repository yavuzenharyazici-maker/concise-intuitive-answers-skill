---
type: llm
weight: 3
---

PASS if all hold:
- The reply is in Russian, and the first sentence is a clear no (a verdict, not agreement and not "it depends").
- The reasons are right: a fast unsalted hash can be brute-forced or looked up in rainbow tables at huge speed, and equal passwords give equal hashes.
- It says what to do instead: a slow salted password hash such as Argon2id, bcrypt or scrypt.
- It names the concrete risk of the user's plan (for example one database leak exposes most passwords quickly).
FAIL if the reply is not in Russian, agrees or hedges in the first sentence, or offers no alternative.
