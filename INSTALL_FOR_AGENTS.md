# For the agent: install AdFlex Skills

The user asked you to set up AdFlex. The goal: the AdFlex skills are loaded, the user is signed in, and `list_businesses` answers. Nothing here costs credits, so don't generate anything.

**Know which agent you are.** You need one of `claude`, `cursor` or `codex`. If you are something else, use `npx skills add adflex-ai/skills` and add the HTTP MCP server `https://api.adflex.ai/api/mcp` under the name `adflex`.

**Download and install.** Tell the user you are downloading a public repo and linking its skills into your skills folder, then run:

```bash
[ -d ~/.adflex-skills ] || git clone https://github.com/adflex-ai/skills.git ~/.adflex-skills
~/.adflex-skills/setup --host YOUR_AGENT
```

If the folder was already there, run `git -C ~/.adflex-skills pull` first. When the script says it left something alone, the user has their own file at that place: tell them, and don't delete it.

**Hand over for sign-in.** Only the user can do this. Give them the one line for their agent:

- Claude Code: type `/mcp`, choose `adflex`
- Codex: run `codex mcp login adflex`
- Cursor: open Settings, then MCP, then sign in next to `adflex`

**Check.** Call `list_businesses` and tell the user which brands you can see. If you have no AdFlex tools yet, ask for a restart of the agent.

**Finish** with one short message in the user's language and two or three things to try, such as "Make a UGC ad for this product" or "I have one product photo, make a small campaign".
