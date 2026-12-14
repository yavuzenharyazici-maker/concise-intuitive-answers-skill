# concise-intuitive-answers

A Claude plugin for answers you can check: problems worked in steps up to the result, a shown check, direct answers to facts and decisions, and an honest verdict on your ideas.

**The plugin is in [`concise-intuitive-answers/`](concise-intuitive-answers/README.md).** Its README covers what it does, how to install it, and its limits. That folder is what the plugin directory receives; everything else in this repository is for development.

| Folder or file | What it holds |
|---|---|
| [`concise-intuitive-answers/`](concise-intuitive-answers/) | The plugin: manifest, icon, skill, `PREFERENCES.md`, README, license |
| [`evals/`](evals/) | 54 single-turn eval cases |
| [`evals-multi-turn/`](evals-multi-turn/README.md) | 13 multi-turn eval cases |
| [`CHANGELOG.md`](CHANGELOG.md) | Version history |

## Run the evals yourself

The eval cases are test data only; nothing in this repository runs them. The `claude plugin eval` command looks for cases in a folder inside the plugin, so copy `evals/` into the `concise-intuitive-answers/` folder first, then use the command on that folder with Sonnet as both the model and the judge. Do not commit the copy. The multi-turn cases need one extra step, described in [`evals-multi-turn/README.md`](evals-multi-turn/README.md). Every run is a real model call on your account. See the [`claude plugin eval` documentation](https://code.claude.com/docs/en/plugin-evals). Cases are tagged `tune` (used while editing the skill) or `holdout` (kept for measurement).

## License

MIT. See [LICENSE.md](LICENSE.md).
