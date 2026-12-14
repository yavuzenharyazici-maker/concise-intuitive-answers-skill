#!/usr/bin/env python3
"""Measure how often Claude loads the skill on its own.

Isolation: fresh CLAUDE_CONFIG_DIR, hooks disabled, only project settings, empty cwd
(no CLAUDE.md, no PREFERENCES.md). The skill is loaded with --plugin-dir. A run counts
as triggered when the model calls the Skill tool for this skill.
Usage: run_trigger_eval.py PLUGIN_DIR OUT.json [--reps 3] [--jobs 6] [--model sonnet] [--only cat1,cat2]
"""
import argparse, json, os, subprocess, tempfile, uuid, concurrent.futures as cf, collections, sys

NAME = "concise-intuitive-answers"

def run_turn(plugin, cfg, cwd, prompt, model, session, resume):
    cmd = ["claude", "-p", prompt, "--plugin-dir", plugin, "--settings", '{"disableAllHooks":true}',
           "--setting-sources", "project", "--output-format", "stream-json", "--verbose",
           "--model", model, "--max-turns", "4"]
    cmd += ["--resume", session] if resume else ["--session-id", session]
    env = dict(os.environ, CLAUDE_CONFIG_DIR=cfg)
    p = subprocess.run(cmd, cwd=cwd, env=env, capture_output=True, text=True, timeout=300)
    skills, text, other = [], "", []
    for l in p.stdout.splitlines():
        try: d = json.loads(l)
        except Exception: continue
        if d.get("type") == "assistant":
            for c in d["message"].get("content", []):
                if c.get("type") == "tool_use":
                    if c["name"] == "Skill": skills.append(c["input"].get("skill", ""))
                    else: other.append(c["name"])
                elif c.get("type") == "text": text += c["text"]
    return {"skills": skills, "tools": other, "text": text[:300]}

def run_case(plugin, case, rep, model):
    with tempfile.TemporaryDirectory() as cfg, tempfile.TemporaryDirectory() as cwd:
        session = str(uuid.uuid4()); turns = []
        for i, pr in enumerate(case["turns"]):
            try: r = run_turn(plugin, cfg, cwd, pr, model, session, i > 0)
            except Exception as e: r = {"skills": [], "tools": [], "text": "ERR %s" % e}
            r["fired"] = any(NAME in s for s in r["skills"]); turns.append(r)
    return {"id": case["id"], "cat": case["cat"], "expect": case["expect"], "rep": rep,
            "fired_last": turns[-1]["fired"], "fired_any": any(t["fired"] for t in turns), "turns": turns}

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("plugin"); ap.add_argument("out")
    ap.add_argument("--reps", type=int, default=3); ap.add_argument("--jobs", type=int, default=6)
    ap.add_argument("--model", default="sonnet"); ap.add_argument("--only")
    ap.add_argument("--prompts", default=os.path.join(os.path.dirname(__file__), "prompts.json"))
    a = ap.parse_args()
    cases = json.load(open(a.prompts))
    if a.only: cases = [c for c in cases if c["cat"] in a.only.split(",")]
    jobs = [(c, r) for c in cases for r in range(a.reps)]
    res = []
    with cf.ThreadPoolExecutor(a.jobs) as ex:
        for f in cf.as_completed([ex.submit(run_case, a.plugin, c, r, a.model) for c, r in jobs]):
            res.append(f.result()); print(".", end="", flush=True, file=sys.stderr)
    json.dump(res, open(a.out, "w"), indent=1, ensure_ascii=False)
    by = collections.defaultdict(lambda: [0, 0])
    for r in res:
        k = r["cat"]; by[k][1] += 1; by[k][0] += r["fired_any"]
    print()
    for k, (n, t) in sorted(by.items()): print("%-11s %3d/%-3d %5.1f%%" % (k, n, t, 100 * n / t))
