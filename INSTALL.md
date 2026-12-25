# Installing AdFlex Skills

An agent needs two things: the **skills** (how to do the work) and the **AdFlex connection** (permission to do it on your account). Some ways of installing give you both.

| You use | Easiest way | Includes the connection? |
|---|---|---|
| Claude Code | the plugin | yes |
| Cursor or Codex | `./setup` | yes |
| Another agent | `npx skills` | no, add it after |

## Claude Code plugin

```
/plugin marketplace add adflex-ai/skills
/plugin install adflex@adflex
```

Type `/mcp`, choose `adflex` and sign in.

## The setup script

```bash
git clone https://github.com/adflex-ai/skills.git adflex-skills
./adflex-skills/setup
```

Keep the downloaded folder: your agent reads the skills from there. `./setup --help` lists the options, such as choosing the agent or leaving the connection out.

## npx or the GitHub CLI

```bash
npx skills add adflex-ai/skills
gh skill install adflex-ai/skills adflex-ugc-ad   # only one skill; needs a recent gh
```

Every skill works alone, so installing a few is fine.

## Adding the connection

The address is the same everywhere: `https://api.adflex.ai/api/mcp`

- **Claude Code:** `claude mcp add --transport http --scope user adflex https://api.adflex.ai/api/mcp`, then `/mcp`
- **Codex:** `codex mcp add adflex --url https://api.adflex.ai/api/mcp`, then `codex mcp login adflex`
- **Cursor:** add `"adflex": { "url": "https://api.adflex.ai/api/mcp" }` under `mcpServers` in `~/.cursor/mcp.json`, then sign in from Settings, MCP
- **Claude in the browser:** add a custom connector with that address
- **ChatGPT in the browser:** open [chatgpt.com/plugins](https://chatgpt.com/plugins), choose Add, then "Add custom MCP server". Name it AdFlex, paste the address, tick "I understand and want to continue" and press "Create as a plugin". If Add has no "Add custom MCP server", your ChatGPT plan or workspace doesn't offer it

## Did it work?

Ask: "List my AdFlex businesses." You should see your brands.

- The agent says it has no AdFlex tools: restart it, then check the connection step.
- It says you are not signed in: sign in again.

## Getting updates

The model guide is reviewed every month, so update about that often: `npx skills update`, or `git pull` inside the folder you downloaded. In Claude Code, update it from `/plugin`.
