# Multi-turn eval cases

These thirteen cases continue an earlier conversation. `claude plugin eval` reads that conversation from a `history.jsonl` file, and the plugin directory does not accept `.jsonl` files, so each history is stored as a code block in `history.md`.

To run them:

1. In each case folder, save the code block from `history.md` as `history.jsonl`.
2. Copy `evals-multi-turn/` into the `concise-intuitive-answers/` plugin folder.
3. Use the `claude plugin eval` command on that folder with its eval directory option set to `evals-multi-turn`, and Sonnet as both the model and the judge.

Do not commit the copies or the `history.jsonl` files.
