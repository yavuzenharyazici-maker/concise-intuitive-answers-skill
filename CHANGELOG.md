# Changelog

Changes to how answers are written. Repository and packaging changes are left out.

## 2.7.6

- Worked steps: each calculation goes in a display equation under its sentence; inline math holds only symbols. A number with its unit is plain text or follows its symbol (`$F = 6.41\,\text{N}$`). `PREFERENCES.md` carries the same rule.
- Known limit: this reduces digit-first inline spans but does not remove them (18 of 30 test answers still had one, down from 29 of 30). The README says so under Limits.

## 2.7.5

- Brief mode: one paragraph, no list, count sentences and drop the weakest if over 3; safety answers get one hazard sentence and one action sentence.
- Inline math: examples of digit-first spans and how to reword them, plus a check of each span's first character before sending.

## 2.7.4

- The skill now says the 40-character inline limit comes from the author's own tests, not from official documentation.

## 2.7.3

- No change to answer style. Packaging only.

## 2.7.2

- Inline math avoids three more patterns that the apps left as raw text in a test: a span starting with a digit, text glued to the closing dollar (`$s$'s`), and a backslash-space inside. Bare numbers stay plain text.

## 2.7.1

- The inline limit counts source characters, LaTeX commands included. Matrices, environments, `\\` line breaks and chains of equalities always go in display math. An inline matrix of about 52 source characters had stayed raw.

## 2.7.0

- Inline math stays under about 40 characters between the dollars; longer formulas go in display math. Claude's apps left longer inline spans as raw text (41 characters rendered, 61 and longer did not).
- `PREFERENCES.md` carries the same rule.

## 2.6.1

- No change to the skill. This changelog now lists only changes to the answer style.

## 2.4.0

- Problems no longer open with the result. The setup or key idea comes first, then the numbered steps, then the result after the last step, then the check. Facts, decisions, verdicts and practical answers still answer first.
- `PREFERENCES.md` carries the same split, so preferences and skill no longer pull in opposite directions.
- Behind the change (Opus, 3 problems, 2 tries per setup): the result came first in 4 of 6 answers with no instructions, 5 of 6 with the preferences only, 6 of 6 with the skill. With this change it came first in 0 of 6, while a decision question still opened with the recommendation.

## 2.3.1

- Brief mode states a concrete cap: 3 sentences, about 60 words.
- A message with several questions gets every one answered, in order.
- Replies follow the language of the latest message.

## 2.3.0

- Priority order: correctness, then the user's request (including a short answer), then the format, then intuition and extras.
- Fit the reader: depth follows what the user has shown they know; corrections keep the user's approach and change as little as possible.
- Facts: search only for time-sensitive, disputed, obscure or consequential facts. A source must say what it is cited for.
- Sonnet tests: 113 of 120 rubric passes.

## 2.2.0

- The text that tells Claude when to load the skill was rewritten so that Sonnet loads the skill (16 of 48 tries before, 48 of 48 after).
- LaTeX is the default in every Claude app, including Claude Code.
- A request for a short answer is checked before a format is chosen.
- "Answer first" now means: work the result out before writing it.
- Practical answers: no check line, at most one variant or warning.
- Sound plans get useful details instead of a cap on additions.

## 2.1.0

- The plugin contains only the skill.
- The core rules moved to `PREFERENCES.md`, to paste into preferences or `CLAUDE.md`.

## 2.0.0

- New rules: critical verdicts on ideas, false-premise correction, shown result checks, analogy rules, date consistency.

## 1.3.0

- Confidence tags (`[Certain]`, `[Likely]`, `[Guessing]`) were replaced by plain-words notes on claims that could not be verified.

## 1.2.0

- The skill was generalized for all users. Brief mode was strengthened.

## 1.0.0 – 1.1.0

- First versions: answer formats by question type, no filler, LaTeX rules, brief mode.
