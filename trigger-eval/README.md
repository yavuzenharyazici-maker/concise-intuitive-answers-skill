# Trigger eval

Measures how often Claude loads the skill by itself, with no PREFERENCES.md or CLAUDE.md.

Run: `python3 trigger-eval/run_trigger_eval.py <plugin-dir> <out.json> --reps 3 --jobs 8`

Each run uses a fresh config dir, an empty working folder, hooks disabled, and only the plugin loaded. A run counts as triggered when the model calls the Skill tool for this skill. Follow-up cases have two turns; "triggered" means the skill loaded in either turn. Negative cases (greetings, code and file tasks, creative writing) should stay at 0%.

## Results (Sonnet, 3 runs per prompt)

| Category | v2.7.4 description | Variant "every question" |
|---|---|---|
| concept | 12/12 | 12/12 |
| review | 12/12 | 12/12 |
| non-English | 18/18 | 18/18 |
| problem | 15/18 | 14/18 |
| fact | 13/18 | 12/18 |
| follow-up | 10/12 | 6/12 |
| short | 1/15 | 3/15 |
| negative (should be 0) | 0/18 | 0/18 |

Misses are the trivial questions (capital of Peru, 17 x 23, bones in a body). A stronger description did not help. For those, use the always-on route (PREFERENCES.md).
