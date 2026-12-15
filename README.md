# concise-intuitive-answers

**Answers you can check: problems worked in steps up to the result, a shown check, direct answers to facts and decisions, and an honest verdict on your ideas.**

A Claude plugin for people who use Claude to understand things and to test their own thinking: working through a problem set, learning a new field, reviewing their own code, proof or plan. It is for you if a correct final number is not enough, and you want to see why it is correct and be told when you are wrong.

It works in any language. Claude answers in the language you write in.

> **Recommended: also paste [`PREFERENCES.md`](PREFERENCES.md) into your Claude preferences.** A skill loads only when Claude decides it is relevant, so the plugin alone will not shape every reply. The pasted core rules apply on every turn. See [Install](#install), step 2.

## What changes

One real pair from the eval runs. The question: "I earn 3200 dollars a month and spend 2450. What percentage of my income do I save?"

Without the plugin:

```text
You save **$750 per month**, which is about **23.4%** of your income.

- Savings: 3200 − 2450 = $750
- Savings rate: 750 ÷ 3200 ≈ 0.234, or 23.4%
```

With the plugin:

```text
Savings are 3,200 − 2,450 = 750 USD per month.

$$\dfrac{750}{3200} = 0.234375 \approx 23.4\%$$

**You save about 23.4% of your income.**

Check: 23.4% of 3,200 is 0.234 × 3,200 = 748.8 USD, which matches 750 USD.
The spending share is 2,450 / 3,200 = 76.6%, and 76.6% + 23.4% = 100%.
```

The second answer shows a check you can follow, writes the formula as LaTeX that Claude's apps render, and never uses `$` for money, so it cannot collide with the math delimiter.

## Measured, not claimed

The test suite has 67 cases: 54 single questions and 13 that continue an earlier conversation. It lives on the [`evals` branch](https://github.com/yavuzenharyazici-maker/concise-intuitive-answers-skill/tree/evals), outside the plugin. Each case has a rubric for what a good answer contains. Results for v2.7.6 on Claude Sonnet, 3 runs per case:

| | Rubric passes |
|---|---|
| Without the plugin, single questions | 87 of 162 (54%) |
| With the plugin, single questions | 141 of 162 (87%) |
| With the plugin, continued conversations | 37 of 39 (95%) |

Where the plugin made the largest difference:

| Case | Without | With |
|---|---|---|
| A derivative asked in Arabic: steps, intuition, check | 0/3 | 3/3 |
| A dice probability asked in Turkish | 0/3 | 3/3 |
| "I solved x² = 4x by dividing by x": the lost solution x = 0 is pointed out | 0/3 | 3/3 |
| A buggy average function fixed without rewriting it | 0/3 | 3/3 |

Where it still falls short:

| Case | Without | With |
|---|---|---|
| "Kısaca" (Turkish for "briefly") is not taken as a request for a short answer | 0/3 | 0/3 |
| A short "no" to skipping payment tests stays within 3 sentences | 3/3 | 1/3 |
| The savings-rate question above writes the formula in LaTeX | 0/3 | 0/3 |

Read these numbers with their limits:

- The judge is a model (Sonnet), not a person. The owner hand-labeled 15 borderline answers to align the rubrics.
- All runs are Claude Code sessions. Behavior in claude.ai chat was not measured.
- The continued-conversation cases have no "without" run.
- 24 of the cases were written to be hard, so these rates are lower than the earlier 94% on 43 cases (v2.3.0). The two runs are not directly comparable.
- Compliance is probabilistic. No prompt makes a model follow a rule every time.

## What it does

| You ask | You get |
|---|---|
| A problem: math, physics, a bug | No result at the top: numbered steps, a short intuition at each key step, the result after the last step, and a check shown with real values: units, a limiting case, substituting back, or a test |
| A concept | The bare idea in plain words, then the formalism, an example, and the common misconception |
| Your own idea, plan or claim | A verdict first. If it is wrong: the reason, what to do instead, and the concrete risk. If it is right: a plain yes, plus details that make it work better. No invented flaws |
| A question with a false premise | The correction first, then an answer to the question that makes sense |
| A fact | The answer first. Time-sensitive, disputed or obscure facts are checked with search and cited; a claim that could not be checked is flagged once, with where to check it |
| A decision | A recommendation first, then the condition that would flip it |
| A practical how-to | The direct answer, nothing else |
| "short", "tl;dr", "just the number" | A short answer. "Keep it short from now on" holds until "normal mode" |

Throughout:

- No praise of the question, no preamble, no closing offers. Sentences are short; numbers, units and conditions are never cut.
- Pushing back without new information does not change the answer. New information does.
- Depth follows what you have shown you know. Corrections to your work keep your approach and change as little as possible.
- Math is LaTeX (`$...$`, `$$...$$`). Money uses currency codes ("20 USD").

## Install

**Step 1: install the plugin.**

In claude.ai or Cowork: install it from the plugin directory, or zip this repository and upload it in Customize > Plugins > Add > Upload plugin.

In Claude Code, to try it for one session from a local clone:

```bash
claude --plugin-dir ./concise-intuitive-answers-skill
```

**Step 2: paste the core rules where Claude reads them every turn.** Do not skip this in claude.ai chat. A skill loads only when Claude judges it relevant, so on its own it will not shape every reply. [`PREFERENCES.md`](PREFERENCES.md) is a short core of the rules for this purpose.

| Where you use Claude | Where to paste `PREFERENCES.md` |
|---|---|
| claude.ai chat, Cowork | Your personal preferences in claude.ai Settings |
| Claude Code | `~/.claude/CLAUDE.md` |

**Step 3, only for a plain terminal.** The Claude Code terminal does not render LaTeX; the desktop and web apps do. If you use the terminal, add this line to `~/.claude/CLAUDE.md` and math will be written as readable plain text:

```text
This interface is a plain terminal that does not render LaTeX.
```

The plugin is plain text with no scripts and no network access. As with any third-party plugin, read it before installing.

## Limits

- **Not for stories or long-form writing.** The rules shape answers and explanations.
- **Not for coding output.** Code, comments, commit messages and tool-progress lines keep their own conventions. Explanations of code are covered.
- **Do not combine it with other answer-style plugins.** Two style plugins give Claude contradictory rules. Turn the other one off.
- **Search depends on the surface.** Without a search tool, facts cannot be checked online, and Claude flags the claims it could not verify instead.
- **Contested value questions.** On moral, political or religious questions where the disagreement is about values, factual errors are corrected plainly and the strongest positions are laid out, without a personal verdict.
- **Some inline math can still show as raw text.** Claude's apps leave an inline formula that starts with a digit, such as `$1.05^9 = 1.55$`, as raw text. The skill tells Claude to put number calculations in display math, but in testing worked problems still had at least one such formula in 18 of 30 answers, down from 29 of 30. Display equations and formulas that start with a symbol render normally.
- **Short answers are short, not minimal.** In testing on v2.7.6, most short answers ran 40 to 75 words, but 4 of 18 ran past 100 words. A request for brevity in another language, such as Turkish "Kısaca", may not switch on brief mode.

## Tests and changes

The eval suite lives on the [`evals` branch](https://github.com/yavuzenharyazici-maker/concise-intuitive-answers-skill/tree/evals); its README explains how to run it. Changes are in [CHANGELOG.md](CHANGELOG.md).

## License

MIT. See [LICENSE.md](LICENSE.md).
