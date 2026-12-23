# Contributing

Thanks for helping. The most useful thing you can send is a real request that went wrong: what you typed, what the agent did, and what you expected.

This page is a guide, not a gate. You can push a branch or open a pull request before every step is done, and finish the rest there.

## Changing a skill

Edit the skill. If you want a quick check, run:

```bash
python3 scripts/validate.py
```

It works offline and without an AdFlex account. It looks for tool, model and Workflow step names that don't exist, broken links, missing Arabic phrases and version numbers that don't match. After a change to the model guide, run `python3 scripts/sync_shared.py` first.

It also helps to try it for real. Install your copy with `./setup`, ask for something in Arabic and in English, and look at what the agent does before any credits are spent. `evals/` has requests to start from. Open a pull request with what you saw.

## Adding a skill

Add one only when a job has its own questions, its own checks and its own words. Otherwise, improve the closest skill. These steps are a suggested order, and none of them has to be finished before you push:

1. Make the folder `adflex-<name>` with a `SKILL.md`. Copy the top part and the connection step from the skill closest to yours.
2. Write the description the way people talk. It needs "Use when" with real phrases, some of them in Arabic, and "NOT for" with the skill to use instead. The limit is 1,024 characters.
3. Leave `allowed-tools` out. The user decides what an agent may run.
4. List it in `.claude-plugin/marketplace.json`, `README.md` (and its badge), `CLAUDE.md` and the bug report form. `setup` finds it alone. If it chooses models, add it to `scripts/sync_shared.py`.
5. In `evals/`, add at least three scenarios and two requests per language.

Don't write prices: AdFlex gives the agent the live price before anything is spent. Name a model only if the skill must choose one, and take it from `shared/best-models.md`.

## When AdFlex changes

If a tool gets a new name, limit or approval rule, update the skill that uses it, its reference file, `shared/catalog.json` and one scenario.

## Writing

Short sentences and everyday words. Say what to do, not what is possible. Never remove the steps that wait for the user's yes before spending credits or posting.
